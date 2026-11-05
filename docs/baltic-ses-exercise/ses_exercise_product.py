"""Write the outputs of the main Baltic SES exercise (baltic_ses_exercise.ipynb) as a stored, linked product.

The same pattern as ``ses_product.write_product`` for the production extension, following the SeaDOTs
catalog model (``_sources/catalog-data``, ``_sources/catalog-execution``):

* ``outputs/exercise/stac-item.json``: the output record (catalog-data, role ``output``), with an ODD
  description, ``derivedFrom`` its input records and ``wasGeneratedBy`` the run;
* ``outputs/exercise/inputs/*.json``: one input record (catalog-data, role ``input``) per source snapshot;
* ``outputs/exercise/execution.json``: the run (catalog-execution, a prov:Activity);
* ``outputs/exercise/baltic-ses-exercise.gpkg``: the harmonised wind-farm records and their candidate links;
* result tables as CSV with a JSON-LD alternate each (``<name>.jsonld``), whose columns are the
  ses:OutputVariable and ses:Indicator terms defined in ``data/model_inputs.jsonld``
  (``exercise-results.context.jsonld``);
* the run's control parameters appended to ``data/model_run_provenance.jsonld`` (PROV).
"""
from __future__ import annotations

import json
import re
from datetime import datetime, timezone
from pathlib import Path

import geopandas as gpd
import numpy as np
import pandas as pd
from shapely.geometry import Point, box, mapping

from ses_model import present_values, sustainable_fishery_returns, wind_steady_state_returns
from ses_product import CATALOG_EXTENSIONS, _graph, _input_record, _media_type, _plain, record_run, result_context

NOTEBOOK = "baltic_ses_exercise.ipynb"
RUN_LABEL = f"{NOTEBOOK} run"
RESULT_CONTEXT = "exercise-results.context.jsonld"
GPKG = "baltic-ses-exercise.gpkg"
BALTIC_STOCK_BBOX = (9.4, 53.0, 30.3, 65.9)   # approximate extent of ICES subdivisions 22-32 (the sprat stock area)
P_ = "urn:baltic-ses:parameter:"
R_ = "urn:baltic-ses:reference-point:"

INPUTS = [
    ("ICES sprat assessment summary, 2025", "ices_sprat_spr.27.22-32_2025_summary.csv",
     "ICES SAG SummaryTable, spr.27.22-32, assessment key 20915. Year, SSB and Catches (tonnes, divided by 10^6 to Mt) give x and q; F is compared with FMSY. Used to fit α and β and to start the stock (x₀ = SSB 2025)."),
    ("ICES sprat reference points, 2025", "ices_sprat_spr.27.22-32_2025_refpoints.csv",
     "ICES SAG FishStockReferencePoints: Blim, Bpa, MSY Btrigger, FMSY. MSY Btrigger sets the ICES-style harvest rule; all four are thresholds of the stock indicators."),
    ("ICES sprat assessment summary, 2026", "ices_sprat_spr.27.22-32_2026_summary.csv",
     "ICES SAG SummaryTable, assessment key 22378 (the newer edition). Used only in the freshness check of part 6, to refit the model and compare scenario S1."),
    ("Economic inputs", "economic_inputs.csv",
     "parameter, value, unit, status, source: sprat price, wind auction price, Baltica 2 investment and capacity, capacity factor, O&M, lifetime, fishing-cost share and discount rate. status separates DATA from ASSUMPTION."),
    ("Polish offshore wind pipeline (national reporting)", "polish_offshore_wind_pipeline.csv",
     "gramwzielone.pl, 26 Aug 2026: farm, capacity_mw, status_aug2026, first_power_or_completion_year, developer. Gives the investment path I_w(t) (contracted: without Baltic West; full: with it)."),
    ("EMODnet wind farms, Poland", "emodnet_windfarms_poland_2026-10-26.csv",
     "EMODnet Human Activities WFS emodnet:windfarms, Poland (snapshot of 26 Oct 2026; the notebook reads the live WFS when LIVE=True). Points with name, status, power_mw, year; harmonised with the national list and linked by name."),
]


# ------------------------------------------------------------------ indicators
def _bmsy(P, w):
    return (P["alpha"] - P["eps1"] * w) / (2 * P["beta"])


def _hmsy(P, w):
    return (P["alpha"] - P["eps1"] * w) / 2


KOBE_TOLERANCE = 0.01      # within 1 % of B_MSY / h_MSY counts as at the reference: the ICES-style rule approaches B_MSY from below
COLLAPSED = 1e-6           # Mt; below this the stock is treated as collapsed


def _zone(x, b, h, tol=KOBE_TOLERANCE):
    if x < COLLAPSED:
        return "collapsed"
    if b >= 1 - tol and h <= 1 + tol:
        return "green"
    if b < 1 - tol and h > 1 + tol:
        return "red"
    return "yellow"


def trajectory_indicators(run, P, ref):
    """Per-year indicators of one scenario run (``simulate`` output) with its parameter set ``P``."""
    d = run.copy()
    alive = d.x >= COLLAPSED
    d["harvest_rate"] = (d.q / d.x).where(alive)          # undefined once the stock has collapsed
    d["biomass_ratio"] = d.x / _bmsy(P, d.w)
    d["harvest_ratio"] = d.harvest_rate / _hmsy(P, d.w)
    d["btrigger_ratio"] = d.x / (ref["MSYBtrigger"] / 1e6)
    d["kobe_zone"] = [_zone(x, b, h) for x, b, h in zip(d.x, d.biomass_ratio, d.harvest_ratio)]
    return d


def scenario_summary(key, label, run, P, ref):
    """One row of headline indicators for a scenario."""
    d = trajectory_indicators(run, P, ref)
    pv = present_values(run, P, terminal=True)
    return {"scenario": key, "scenario_label": label,
            "pv_fishery": float(pv.bf), "pv_wind": float(pv.bw), "pv_public": float(pv.bp), "pv_total": float(pv.B),
            "cumulative_catch": float(d.q.sum()),
            "biomass_ratio_2050": float(d.biomass_ratio.iloc[-1]), "min_biomass_ratio": float(d.biomass_ratio.min()),
            "years_below_btrigger": int((d.x < ref["MSYBtrigger"] / 1e6).sum()),
            "years_below_blim": int((d.x < ref["Blim"] / 1e6).sum()),
            "years_in_green": int((d.kobe_zone == "green").sum()),
            "wind_capacity_2050": float(d.w.iloc[-1])}


# ------------------------------------------------------------------ tables
TRAJ_COLUMNS = {"year": "year", "x": "biomass", "w": "wind_capacity", "q": "catch", "Iw": "investment",
                "bf": "fishery_benefit", "bw": "wind_benefit", "bp": "passive_use_benefit", "B": "total_benefit",
                "disc": "discount_factor", "harvest_rate": "harvest_rate", "biomass_ratio": "biomass_ratio",
                "harvest_ratio": "harvest_ratio", "btrigger_ratio": "btrigger_ratio", "kobe_zone": "kobe_zone"}


def _value(v):
    return [_plain(x) for x in v] if isinstance(v, (list, tuple, np.ndarray)) else _plain(v)


def _records(df):
    return [{k: _value(v) for k, v in row.items() if _value(v) is not None} for row in df.to_dict("records")]


def build_tables(*, scenarios, runs, ices, ref, growth_fit, P, strong_P, iw_contracted, iw_full, years,
                 harvest_rates, harvest_pv, assessment_comparison=None, new_edition=None, parameter_checks=None):
    """The result tables, each a DataFrame whose columns are the JSON terms of model_inputs.jsonld."""
    t = {}
    traj = []
    for key, (label, Pk, _, _) in scenarios.items():
        d = trajectory_indicators(runs[key], Pk, ref).rename(columns=TRAJ_COLUMNS)[list(TRAJ_COLUMNS.values())]
        d.insert(0, "scenario", key)
        traj.append(d)
    t["scenario_trajectories"] = pd.concat(traj, ignore_index=True)
    t["scenario_indicators"] = pd.DataFrame([scenario_summary(k, s[0], runs[k], s[1], ref) for k, s in scenarios.items()])

    h, fit = growth_fit["history"], growth_fit["fit"]
    hist = pd.DataFrame({"year": h.Year.astype(int), "biomass": h.x, "catch": h.q, "surplus_observed": h.S,
                         "surplus_fitted": growth_fit["alpha"] * h.x - growth_fit["beta"] * h.x ** 2,
                         "used_in_fit": h.Year.isin(fit.Year)})
    F = ices.set_index("Year")["F"] if "F" in ices else pd.Series(dtype=float)
    hist["fishing_mortality"] = hist.year.map(F)
    hist["f_ratio"] = hist.fishing_mortality / ref["FMSY"]
    hist["btrigger_ratio"] = hist.biomass / (ref["MSYBtrigger"] / 1e6)
    t["calibration_history"] = hist

    pv_gw = (P["pe"] - P["cofe1"]) / (P["roi"] + P["dl"])
    summary = [(P_ + "alpha", growth_fit["alpha"]), (P_ + "beta", growth_fit["beta"]), ("ses:rSquared", growth_fit["R2"]),
               ("ses:carryingCapacity", growth_fit["K"]), ("ses:bmsy", growth_fit["Bmsy"]), ("ses:msy", growth_fit["MSY"]),
               (R_ + "Blim", ref["Blim"] / 1e6), (R_ + "Bpa", ref["Bpa"] / 1e6), (R_ + "MSYBtrigger", ref["MSYBtrigger"] / 1e6),
               (R_ + "FMSY", ref["FMSY"]), ("ses:pvNetRevenuePerGW", pv_gw), (P_ + "Iwp", P["Iwp"])]
    best = harvest_rates[int(np.argmax(harvest_pv))]
    summary.append(("ses:bestHarvestRate", best))
    t["calibration_summary"] = pd.DataFrame(summary, columns=["indicator", "value"])

    t["investment_paths"] = pd.DataFrame({"year": [int(y) for y in years], "investment_contracted": iw_contracted,
                                          "investment_full": iw_full})
    t["harvest_rate_search"] = pd.DataFrame({"harvest_rate": harvest_rates, "pv_total": harvest_pv,
                                             "is_best": [bool(v == best) for v in harvest_rates]})

    xs = np.linspace(0.15, growth_fit["K"], 60)
    rows = []
    for wv in (0.0, round(sum(iw_contracted), 1), round(sum(iw_full), 1)):
        q, bf = sustainable_fishery_returns(strong_P, xs, wv)
        rows += [{"wind_capacity": wv, "biomass": float(x), "sustainable_catch": float(a), "sustainable_fishery_benefit": float(b)}
                 for x, a, b in zip(xs, q, bf)]
    t["sustainable_fishery_returns"] = pd.DataFrame(rows)
    ws = np.linspace(0, 20, 41)
    rev, cost, net = wind_steady_state_returns(P, ws)
    t["wind_steady_state_returns"] = pd.DataFrame({"wind_capacity": ws, "wind_revenue": rev, "wind_cost": cost, "wind_net_benefit": net})

    if assessment_comparison is not None:
        t["assessment_comparison"] = _comparison_rows(assessment_comparison, new_edition)
    if parameter_checks is not None:
        t["parameter_checks"] = parameter_checks
    return t


COMPARISON_TERMS = {"x0": P_ + "x0", "alpha": P_ + "alpha", "beta": P_ + "beta", "cof1": P_ + "cof1", "pu1": P_ + "pu1",
                    "B_MSY": "ses:bmsy", "SSB in 2026": "ses:biomass", "S1 PV fishery": "ses:pvFishery", "S1 PV total": "ses:pvTotal"}


def _comparison_rows(cmp, new_edition):
    rows = []
    for label, row in cmp.iterrows():
        iri = next((v for k, v in COMPARISON_TERMS.items() if str(label).startswith(k)), None)
        for col, value in row.items():
            if _plain(value) is None or iri is None:
                continue
            edition = re.search(r"(\d{4})", str(col)).group(1) if re.search(r"(\d{4})", str(col)) else str(col)
            rows.append({"indicator": iri, "edition": edition, "value": float(value),
                         **({"scenario": "S1"} if "S1" in str(label) else {})})
    return pd.DataFrame(rows)


def parameter_checks_from(lineage, model_inputs):
    """The notebook's lineage table (part 6) with parameter, status and source datasets as IRIs."""
    _, graph = _graph(model_inputs)
    node = {n["@id"]: n for n in graph}
    by_key = {n["key"]: n for n in graph if n.get("@type") == "ses:ModelParameter"}

    def datasets(i, seen):
        if i in seen:
            return set()
        seen.add(i)
        n = node.get(i, {})
        if n.get("@type") == "dcat:Dataset":
            return {i}
        nxt = [x for k in ("derivedFrom", "generatedBy", "used") for x in (n.get(k) if isinstance(n.get(k), list) else [n.get(k)]) if x]
        return set().union(set(), *[datasets(j, seen) for j in nxt])

    rows = []
    for label, r in lineage.iterrows():
        m = re.search(r"\((\w+)\)\s*$", str(label))
        p = by_key.get(m.group(1)) if m else None
        if p is None:
            continue
        v = r.get("value in P")
        rows.append({"parameter": p["@id"], "evidence_status": p.get("status"),
                     "value_in_model": float(v) if isinstance(v, (int, float, np.number)) else None,
                     "source_datasets": sorted(datasets(p["@id"], set())), "unit_check": r.get("unit check") or None})
    return pd.DataFrame(rows)


# ------------------------------------------------------------------ GeoPackage
def _features_gdf(fc, extra=None):
    rows, geoms = [], []
    for f in fc["features"]:
        p = {k: v for k, v in f["properties"].items()}
        p["record"] = f["id"]
        if extra:
            p.update(extra(f))
        rows.append(p)
        g = f.get("geometry")
        geoms.append(Point(g["coordinates"]) if g and g.get("type") == "Point" else None)
    return gpd.GeoDataFrame(rows, geometry=geoms, crs="EPSG:4326")


def write_geopackage(path, national_ld, emodnet_ld, candidates, contracted_exclude=("Baltic West",), investment_years=None):
    """Three layers: EMODnet farm points, national projects (located through their best name-match candidate,
    else without geometry) and the candidate links (at the EMODnet point)."""
    if path.exists():
        path.unlink()
    best_for_emod, best_for_nat = {}, {}
    for c in candidates:                                        # candidates come sorted by rank score
        best_for_emod.setdefault(c["emodnet_id"], c)
        best_for_nat.setdefault(c["national_id"], c)
    emod = _features_gdf(emodnet_ld, lambda f: {
        "has_candidate": f["id"] in best_for_emod,
        "best_national_record": best_for_emod.get(f["id"], {}).get("national_id"),
        "best_national_name": best_for_emod.get(f["id"], {}).get("national_name"),
        "best_rank_score": best_for_emod.get(f["id"], {}).get("candidate_rank_score")})
    emod.to_file(path, layer="emodnet_windfarms", driver="GPKG", index=False)
    where = {f["id"]: f.get("geometry") for f in emodnet_ld["features"]}
    nat = _features_gdf(national_ld, lambda f: {
        "in_contracted_path": f["properties"]["name"] not in contracted_exclude,
        "located_via": best_for_nat.get(f["id"], {}).get("emodnet_id"),
        "best_rank_score": best_for_nat.get(f["id"], {}).get("candidate_rank_score")})
    nat["geometry"] = [Point(where[v]["coordinates"]) if isinstance(v, str) and where.get(v) else None for v in nat.located_via]
    nat = gpd.GeoDataFrame(nat, geometry="geometry", crs="EPSG:4326")
    nat.to_file(path, layer="national_projects", driver="GPKG", index=False)
    links = pd.DataFrame(candidates)
    if len(links):
        links["geometry"] = [Point(where[e]["coordinates"]) if where.get(e) else None for e in links.emodnet_id]
        links = gpd.GeoDataFrame(links, geometry="geometry", crs="EPSG:4326")
        for col in links.columns:                               # booleans with nulls do not survive OGR
            if links[col].dtype == object and col != "geometry":
                links[col] = links[col].map(lambda v: None if v is None else (str(v) if isinstance(v, bool) else v))
        links.to_file(path, layer="match_candidates", driver="GPKG", index=False)
    return path


# ------------------------------------------------------------------ the product
TITLES = {
    "scenario_trajectories": "Scenario trajectories 2025–2050 with yearly indicators",
    "scenario_indicators": "Headline indicators per scenario",
    "calibration_history": "ICES history, surplus production and the growth fit",
    "calibration_summary": "Calibration results, reference points and single-value indicators",
    "investment_paths": "Wind investment paths from the national pipeline",
    "harvest_rate_search": "Total present value of constant harvest rates",
    "sustainable_fishery_returns": "Sustainable catch and fishery benefit by biomass and wind capacity",
    "wind_steady_state_returns": "Wind revenue, cost and net benefit in steady state",
    "assessment_comparison": "2025 vs newer ICES assessment: parameters and scenario S1",
    "parameter_checks": "Parameter lineage and unit checks from the annotations",
}


def write_exercise_product(*, data_dir, output_dir, scenarios, runs, ices, ref, growth_fit, P, strong_P,
                           iw_contracted, iw_full, years, harvest_rates, harvest_pv, national_ld, emodnet_ld, candidates,
                           assessment_comparison=None, new_edition=None, lineage=None, settings=None, started_at=None):
    """Persist the exercise's results and write the run's catalog records with provenance.

    ``scenarios`` is the notebook's SCEN mapping (key -> (label, P, harvest rule, investment path)) and ``runs``
    its simulate() results; ``strong_P`` the S2 interaction parameters used for the equilibrium curves;
    ``harvest_rates``/``harvest_pv`` the policy search of part 5; ``assessment_comparison`` the table of part 6
    (cmp) and ``lineage`` its parameter table. ``settings`` (LIVE, FIT_FROM, assumptions…) go into the execution
    record."""
    data_dir, output_dir = Path(data_dir), Path(output_dir)
    missing = [f for _, f, _ in INPUTS if not (data_dir / f).is_file()]
    if missing:
        raise FileNotFoundError(f"Input snapshots not found under {data_dir}: {', '.join(missing)}")
    output_dir.mkdir(parents=True, exist_ok=True)
    inputs_ld = data_dir / "model_inputs.jsonld"

    checks = parameter_checks_from(lineage, inputs_ld) if lineage is not None else None
    tables = build_tables(scenarios=scenarios, runs=runs, ices=ices, ref=ref, growth_fit=growth_fit, P=P, strong_P=strong_P,
                          iw_contracted=iw_contracted, iw_full=iw_full, years=years, harvest_rates=harvest_rates,
                          harvest_pv=harvest_pv, assessment_comparison=assessment_comparison, new_edition=new_edition,
                          parameter_checks=checks)
    gpkg = write_geopackage(output_dir / GPKG, national_ld, emodnet_ld, candidates)

    finished = datetime.now(timezone.utc)
    run_id = "baltic-ses-exercise-" + finished.strftime("%Y%m%dT%H%M%SZ")
    execution_id = f"urn:baltic-ses:execution:{run_id}"

    # ---- input records
    inputs_dir = output_dir / "inputs"
    inputs_dir.mkdir(exist_ok=True)
    for old in inputs_dir.glob("*.json"):
        old.unlink()
    input_records = []
    for name, filename, description in INPUTS:
        record = _input_record(data_dir / filename, name, description)
        p = inputs_dir / f"{record['id']}.json"
        p.write_text(json.dumps(record, indent=2, ensure_ascii=False) + "\n")
        input_records.append(f"inputs/{p.name}")

    # ---- execution
    agent = {"provType": "SoftwareAgent", "id": f"../../{NOTEBOOK}", "name": "Baltic SES exercise notebook (ses_model.py)"}
    activity = {"provType": "Activity", "id": execution_id, "endedAtTime": finished.isoformat(timespec="seconds"),
                "wasAssociatedWith": agent, "used": input_records, "generated": ["stac-item.json"]}
    if started_at is not None:
        activity["startedAtTime"] = started_at.astimezone(timezone.utc).isoformat(timespec="seconds")
    scen_params = {k: {"label": s[0], "wind_path_gw": round(float(sum(s[3])), 3),
                       "eps1": float(s[1]["eps1"]), "eps2": float(s[1]["eps2"])} for k, s in scenarios.items()}
    execution = {
        "id": execution_id, "type": "Feature", "itemType": "record",
        "conformsTo": ["https://docs.ogc.org/is/20-004/20-004.html", "http://www.w3.org/TR/prov-o/"], "geometry": None,
        "properties": {"type": "Execution", "title": f"Baltic SES exercise run {run_id}", "workflow": f"../../{NOTEBOOK}",
                       **({"startTime": activity["startedAtTime"]} if "startedAtTime" in activity else {}),
                       "endTime": activity["endedAtTime"], "status": "completed",
                       "parameters": {**{k: _plain(v) for k, v in (settings or {}).items()}, "scenarios": scen_params},
                       "inputRecords": input_records, "outputRecords": ["stac-item.json"]},
        "links": [{"rel": "describedby", "href": "bblocks://ogc.hosted.seadots.catalog-execution", "type": "application/schema+json"},
                  {"rel": "related", "href": f"../../{NOTEBOOK}", "type": "application/x-ipynb+json", "title": "Workflow (notebook)"}]
                 + [{"rel": "related", "href": h, "type": "application/geo+json"} for h in input_records + ["stac-item.json"]]}
    execution_path = output_dir / "execution.json"
    execution_path.write_text(json.dumps(execution, indent=2, ensure_ascii=False) + "\n")

    # ---- result tables: CSV + JSON-LD alternate
    stac_path = output_dir / "stac-item.json"
    context_path = output_dir / RESULT_CONTEXT
    context_path.write_text(json.dumps(result_context(inputs_ld), indent=2, ensure_ascii=False) + "\n")
    assets = {"data": {"href": gpkg.name, "type": "application/geopackage+sqlite3",
                       "title": "Harmonised wind-farm records (EMODnet points, national projects) and their candidate links",
                       "roles": ["data", "result"]},
              "result_context": {"href": context_path.name, "type": "application/ld+json",
                                 "title": "JSON-LD context of the result tables", "roles": ["metadata"]}}
    paths = {}
    for name, df in tables.items():
        csv = output_dir / f"{name}.csv"
        flat = df.copy()
        for col in flat.columns:
            if flat[col].map(lambda v: isinstance(v, list)).any():
                flat[col] = flat[col].map(lambda v: " ".join(v) if isinstance(v, list) else v)
        flat.to_csv(csv, index=False)
        ld = output_dir / f"{name}.jsonld"
        ld.write_text(json.dumps({
            "@context": RESULT_CONTEXT, "@id": f"urn:baltic-ses:result:{run_id}:{name}", "@type": "ResultTable",
            "title": TITLES[name], "isPartOf": stac_path.name, "generatedBy": execution_id, "alternateOf": csv.name,
            "definedBy": f"../../data/{inputs_ld.name}", "rows": _records(df)}, indent=2, ensure_ascii=False) + "\n")
        paths[name] = ld
        assets[name] = {"href": csv.name, "type": "text/csv", "title": TITLES[name], "roles": ["data", "result"]}
        assets[f"{name}_jsonld"] = {"href": ld.name, "type": "application/ld+json",
                                    "title": f"{TITLES[name]} (JSON-LD, columns defined in model_inputs.jsonld)",
                                    "roles": ["data", "result", "metadata"]}
    for name, filename, description in INPUTS:
        assets["input_" + re.sub(r"[^A-Za-z0-9]+", "_", filename.rsplit(".", 1)[0])] = {
            "href": f"../../data/{filename}", "type": _media_type(filename), "title": filename, "description": description,
            "roles": ["input", "metadata"]}
    for f, title in [("polish_wind_pipeline.geojsonld", "National pipeline harmonised to the EMODnet vocabulary (GeoJSON-LD, part 2b)"),
                     ("emodnet_windfarms.geojsonld", "EMODnet wind farms harmonised (GeoJSON-LD, part 2b)"),
                     ("windfarm_match_candidates.jsonld", "Candidate links between national and EMODnet records (JSON-LD, part 2b)")]:
        if (data_dir / f).is_file():
            assets["intermediate_" + f.split(".")[0]] = {"href": f"../../data/{f}", "type": "application/ld+json", "title": title,
                                                         "roles": ["data", "intermediate"]}

    # ---- run parameters (PROV)
    values = {k: v for k, v in P.items() if np.isscalar(v)}
    run_path = record_run(data_dir, execution_id, RUN_LABEL, values,
                          generated=[f"../{output_dir.parent.name}/{output_dir.name}/{stac_path.name}"
                                     if output_dir.parent.parent == data_dir.parent else str(stac_path)],
                          note=", ".join(f"{k}={v}" for k, v in (settings or {}).items() if np.isscalar(v)) or None)

    s = tables["scenario_indicators"].set_index("scenario")
    cal = dict(zip(tables["calibration_summary"].indicator, tables["calibration_summary"].value))
    description = "\n\n".join([
        "ODD Protocol model description — Overview, Design concepts and Details.",
        "PURPOSE: Compare fishery, offshore-wind and passive-use benefits of four scenarios for Baltic sprat and the Polish offshore wind pipeline, 2025–2050, with the two-stock social–ecological model of Case-example II.",
        "ENTITIES AND STATE VARIABLES: fish biomass x (Mt, calibrated on ICES SSB of spr.27.22-32), wind capacity w (GW), catch q (Mt/yr) and investment I_w (GW/yr).",
        "PROCESS OVERVIEW: annual steps; logistic growth G(x,w) = (α − ε₁w)x − βx²; x_{t+1} = x_t + G − q_t; w_{t+1} = w_t + I_w − δw_t; benefits b_f, b_w, b_p discounted at r; terminal value of the fleet added to wind.",
        f"CALIBRATION: α = {cal[P_ + 'alpha']:.3f}/yr, β = {cal[P_ + 'beta']:.3f} per Mt·yr from a surplus-production fit (R² = {cal['ses:rSquared']:.2f}); B_MSY = {cal['ses:bmsy']:.2f} Mt, MSY = {cal['ses:msy']:.3f} Mt/yr.",
        "SCENARIOS: " + "; ".join(f"{k} {r.scenario_label}: PV total {r.pv_total:,.0f} EUR m, {r.years_in_green} years in the green Kobe zone, {r.years_below_blim} years below Blim" for k, r in s.iterrows()) + ".",
        "INDICATORS: every column of the result tables is a ses:OutputVariable or ses:Indicator of data/model_inputs.jsonld, with its definition, formula, interpretation and thresholds.",
        "PROVENANCE AND LICENSING: ICES data under the ICES data policy; EMODnet and national reporting as cited in the input records. The linked assets contain every input snapshot and result table of this run.",
    ])
    stac = {
        "type": "Feature", "itemType": "record", "stac_version": "1.0.0", "stac_extensions": CATALOG_EXTENSIONS, "id": run_id,
        "geometry": mapping(box(*BALTIC_STOCK_BBOX)), "bbox": list(BALTIC_STOCK_BBOX),
        "properties": {"title": "Baltic SES digital twin: scenario indicators for sprat and offshore wind",
                       "description": description, "datetime": finished.isoformat(timespec="seconds"),
                       "start_datetime": "2025-01-01T00:00:00Z", "end_datetime": "2050-12-31T23:59:59Z",
                       "license": "various", "role": "output", "derivedFrom": input_records},
        "wasGeneratedBy": activity,
        "assets": assets,
        "links": [{"rel": "related", "href": f"../../{NOTEBOOK}", "type": "application/x-ipynb+json", "title": "Workflow (notebook) run by the execution"},
                  {"rel": "related", "href": "../../ses_model.py", "type": "text/x-python", "title": "SES model source"},
                  {"rel": "describedby", "href": "bblocks://ogc.hosted.seadots.catalog-data", "type": "application/schema+json", "title": "SeaDOTs Catalog Data bblock"},
                  {"rel": "via", "href": execution_path.name, "type": "application/geo+json", "title": "Execution record (catalog-execution, prov:Activity)"},
                  {"rel": "related", "href": f"../../data/{run_path.name}", "type": "application/ld+json", "title": "Control parameters of this run (PROV, model_run_provenance.jsonld)"},
                  {"rel": "related", "href": f"../../data/{inputs_ld.name}", "type": "application/ld+json", "title": "Parameter, unit, indicator and output-variable definitions (model_inputs.jsonld)"}]
                 + [{"rel": "derived_from", "href": h, "type": "application/geo+json"} for h in input_records],
    }
    stac_path.write_text(json.dumps(stac, indent=2, ensure_ascii=False) + "\n")
    return {"stac": stac_path, "execution": execution_path, "gpkg": gpkg, "inputs": inputs_dir, "jsonld": paths,
            "context": context_path, "run_parameters": run_path, "tables": tables}
