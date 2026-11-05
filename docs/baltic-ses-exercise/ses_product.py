"""Write the Baltic production exercise outputs as a GeoPackage and STAC/ODD records."""

from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

import geopandas as gpd
import numpy as np
import pandas as pd
from shapely.geometry import MultiPoint, mapping


INPUTS = [
    ("ICES sprat assessment summary, 2025", "ices_sprat_spr.27.22-32_2025_summary.csv", "Columns Year, SSB, Catches, Recruitment and assessment ranges; Year selects the annual sequence, SSB and Catches are divided by 1,000,000 to Mt for the stock equation and growth fit."),
    ("ICES sprat reference points, 2025", "ices_sprat_spr.27.22-32_2025_refpoints.csv", "Columns StockKeyLabel, AssessmentKey, AssessmentYear, Blim, Bpa, MSYBtrigger, FMSY and Fpa; biomass reference points are converted from tonnes to Mt and feed the ICES harvest rule."),
    ("Economic inputs", "economic_inputs.csv", "Columns parameter, value, unit, status, source; parameter/value supply fish price and costs, wind auction price, discount rate, and SES benefit parameters. Status distinguishes DATA from ASSUMPTION; source records provenance."),
    ("Polish offshore wind pipeline (common-windfarm-designated-area)", "polish_offshore_wind_pipeline_windfarm_areas.geojson", "GeoJSON FeatureCollection in the common-windfarm-designated-area block, produced by the crowdsourced-designated-area-pl transform from polish_offshore_wind_pipeline.csv (gramwzielone.pl, 26 Aug 2026); properties name, power_mw and year define the contracted investment path and capacity weights, same_as links each project to its EMODnet records. Baltic West is excluded from that path."),
    ("Farm and turbine assignment", "farm_turbine_assignment.csv", "Columns project, wind_site, share_of_project, turbine_model, unit_mw, hub_m, layout, status, note; assigns sites to projects and sets turbine/hub-height inputs."),
    ("Turbine specifications", "turbine_specs.csv", "Columns model, manufacturer, rated_kw, rotor_d_m, swept_area_m2, cut_in_ms, rated_speed_ms, cut_out_ms, power_curve, status, source; defines turbine power/thrust curve bounds and rotor geometry."),
    ("OpenStreetMap wind turbines (common-windfarm-turbine)", "osm_polish_offshore_wind_turbines.geojson", "GeoJSON FeatureCollection in the common-windfarm-turbine block, produced by the windfarm-openstreetmap to-windfarm-turbine transform from the OSM API map response of 27 Oct 2026; properties ref, model, rotor_diameter_m, hub_height_m and windfarm assign turbines to wind sites and drive the wake calculation. ODbL 1.0."),
    ("OpenStreetMap wind farm areas (common-windfarm-designated-area)", "osm_polish_offshore_wind_windfarm_areas.geojson", "GeoJSON FeatureCollection in the common-windfarm-designated-area block, produced by the windfarm-openstreetmap to-windfarm-designated-area transform from the same OSM response; farm outlines shown on the layout map. ODbL 1.0."),
    ("EMODnet wind farm points (common-windfarm-designated-area)", "emodnet_windfarms_PL_windfarm_areas.geojson", "GeoJSON FeatureCollection in the common-windfarm-designated-area block, produced by the windfarm-designated-area-emodnet transform from the EMODnet WFS emodnet:windfarms response of 30 Oct 2026; compared with the national projects through their same_as links and shown on the layout map."),
    ("EMODnet wind farm zones (common-windfarm-designated-area)", "emodnet_windfarmspoly_PL_windfarm_areas.geojson", "GeoJSON FeatureCollection in the common-windfarm-designated-area block, produced by the windfarm-designated-area-emodnet transform from the EMODnet WFS emodnet:windfarmspoly response of 30 Oct 2026; planning zones shown on the layout map."),
    ("Wind-speed histograms by height", "wind_speed_hist_by_height_2023-2025.csv", "Columns site, lon, lat, source, height_m, n_hours, mean_ms, counts_0_to_30ms; each count is hours in a 1 m/s speed bin, by source (ICON-EU, DMI HARMONIE-AROME, ERA5), height and site. Drives gross production."),
    ("ICON-EU hub-height wind roses", "wind_rose_hubheight_icon_eu_2023-2025.csv", "Columns site, source, height_m, sector_deg, counts_0_to_30ms; binned hours by wind direction and speed at hub height, used for directional Jensen wake losses."),
    ("IEA 15 MW reference power curve", "iea15mw_reference_power_curve.csv", "Columns wind_speed_ms, power_kw, cp, thrust_kn, ct; supplies reference curve shape for commercial turbine curve reconstructions."),
]


def write_product(*, data_dir, output_dir, turbines, assignment, summary, gross,
                  wakes, projects, scenario_results, cf_grid, pv_grid,
                  contracted_cf, availability, electrical, wake_k, started_at=None, model_parameters=None):
    """Persist computed data and write the run's catalog records with provenance.

    Following the SeaDOTs catalog model (``_sources/catalog-data``, ``_sources/catalog-execution``):
    ``stac-item.json`` is the output record (catalog-data, role ``output``, with the ODD description,
    ``derivedFrom`` its input records and ``wasGeneratedBy`` the run), ``inputs/*.json`` are the input
    records (catalog-data, role ``input``) and ``execution.json`` is the run (catalog-execution,
    a prov:Activity that used the inputs and generated the output). ``started_at`` (a datetime) adds
    the start time of the run.

    Each result CSV also gets a JSON-LD alternate (``<name>.jsonld``): the same rows, with the column
    terms of ``production-results.context.jsonld`` (generated from the ses:OutputVariable definitions in
    ``data/model_inputs.jsonld``), and back references to the STAC item (dct:isPartOf), the run
    (prov:wasGeneratedBy) and the CSV (prov:alternateOf). The run's control parameters (the SES model's
    ``model_parameters`` and the production extension's availability, losses, wake constant, capacity
    factor and p_e) are appended to ``data/model_run_provenance.jsonld`` as PROV entities."""
    data_dir, output_dir = Path(data_dir), Path(output_dir)
    missing = [filename for _, filename, _ in INPUTS if not (data_dir / filename).is_file()]
    if missing:
        raise FileNotFoundError(f"Model input snapshots not found under {data_dir}: {', '.join(missing)}")
    output_dir.mkdir(parents=True, exist_ok=True)
    gpkg = output_dir / "baltic-production.gpkg"
    for path in (gpkg, output_dir / "odd-model-description.json"):
        if path.exists():
            path.unlink()

    # Attach farm-level model estimates and the gross CF estimate to each turbine.
    turbine_results = turbines.copy()
    site_to_project = assignment.set_index("wind_site")["project"]
    turbine_results["project"] = turbine_results["wind_site"].map(site_to_project)
    turbine_results["wake_efficiency"] = turbine_results.wind_site.map(wakes["in the cluster"])
    turbine_results["gross_capacity_factor"] = turbine_results.wind_site.map(gross["turbine curve, ICON hub"])
    turbine_results["net_capacity_factor"] = turbine_results["project"].map(projects["net_cf"])
    turbine_results["project_capacity_mw"] = turbine_results["project"].map(projects["MW"])
    turbine_results["availability_assumption"] = availability
    turbine_results["electrical_efficiency_assumption"] = electrical
    turbine_results["wake_decay_assumption"] = wake_k
    turbine_results.to_file(gpkg, layer="turbines", driver="GPKG", index=False)

    # A MultiPoint geometry makes the farm-level summary spatial while retaining its project metrics.
    farm_rows = []
    for project, result in projects.iterrows():
        site_names = assignment.loc[assignment.project == project, "wind_site"]
        points = turbine_results.loc[turbine_results.wind_site.isin(site_names), "geometry"]
        farm_rows.append({"project": project, **result.to_dict(),
                          "geometry": MultiPoint(list(points)) if len(points) else None})
    farms = gpd.GeoDataFrame(farm_rows, geometry="geometry", crs=turbines.crs)
    farms.to_file(gpkg, layer="farm_model_results", driver="GPKG", index=False)

    # Preserve detailed, non-spatial scenario and sensitivity tables as machine-readable CSV assets.
    scenarios_path = output_dir / "scenario_present_values.csv"
    scenario_results.to_csv(scenarios_path, index_label="scenario")
    cf_path = output_dir / "capacity_factor_sensitivity.csv"
    cf_grid.to_csv(cf_path, index_label="wind data / curve")
    pv_path = output_dir / "wind_present_value_sensitivity.csv"
    pv_grid.to_csv(pv_path, index_label="wind data / curve")
    gross_path = output_dir / "gross_capacity_factors.csv"
    gross.to_csv(gross_path, index_label="wind site")
    summary_path = output_dir / "layout_summary.csv"
    summary.to_csv(summary_path, index_label="wind site")

    odd = {
        "id": "urn:baltic-ses:odd:baltic-production-extension-v1",
        "type": "Feature",
        "geometry": None,
        "time": {"date": datetime.now(timezone.utc).date().isoformat()},
        "properties": {
            "type": "SoftwareSourceCode",
            "title": "Baltic SES production extension — ODD model description",
            "description": "ODD Protocol record for the Baltic offshore-wind production extension and its coupling to the fishery–wind–public SES model.",
            "language": {"code": "en"},
            "license": "https://creativecommons.org/licenses/by/4.0/",
            "keywords": ["Baltic Sea", "offshore wind", "surplus production", "ODD", "STAC", "GeoPackage"],
            "odd": {
                "purpose": "Estimate turbine- and farm-level offshore wind energy production for the Polish Baltic project pipeline, account for wake losses, and pass the capacity-weighted capacity factor into the coupled fishery–wind–public model to compare present values.",
                "patterns": [
                    {"name": "ICES sprat stock history", "description": "ICES SSB, catches and recruitment time series used to fit the logistic surplus-production curve.", "reference": "https://www.ices.dk/data/data-portals/Pages/Stock-Assessment-Graphs.aspx"},
                    {"name": "Mapped wind turbine layouts", "description": "OSM locations and turbine tags for mapped projects; layout geometry determines directional Jensen wake losses.", "reference": "https://www.openstreetmap.org/copyright"}
                ],
                "entities": [
                    {"name": "Offshore wind turbine", "entityType": "agent", "stateVariables": [
                        {"name": "location", "type": "Point", "unit": "WGS 84", "description": "OpenStreetMap turbine foundation location."},
                        {"name": "ratedPower", "type": "real", "unit": "MW", "description": "Turbine rated electrical power."},
                        {"name": "grossCapacityFactor", "type": "real", "unit": "1", "range": "[0,1]", "description": "Energy yield before wakes, availability and electrical losses."},
                        {"name": "wakeEfficiency", "type": "real", "unit": "1", "range": "[0,1]", "description": "Energy remaining after modeled wake losses."},
                        {"name": "netCapacityFactor", "type": "real", "unit": "1", "range": "[0,1]", "description": "Capacity factor after wake, availability and electrical losses."}
                    ], "scales": {"spatial": "individual turbine points and farm clusters in the Polish Baltic Sea", "temporal": "annual model inputs and 2025–2050 SES horizon"}},
                    {"name": "Sprat stock and fishery", "entityType": "resource", "stateVariables": [
                        {"name": "SSB", "type": "real", "unit": "Mt", "description": "Spawning-stock biomass, converted from ICES tonnes."},
                        {"name": "catch", "type": "real", "unit": "Mt yr-1", "description": "Annual catch, converted from ICES tonnes."}
                    ], "scales": {"spatial": "ICES spr.27.22-32 stock area", "temporal": "annual; calibrated on 1974 onward data"}}
                ],
                "processOverview": {"scheduling": "Deterministic annual SES simulation; wind-resource and wake calculations are deterministic aggregations over supplied histograms and turbine layouts.", "processes": [
                    {"name": "Reconstruct turbine layouts", "executedBy": "production extension", "description": "Select generator nodes from OSM and assign them to wind sites with explicit reference/relation/model rules."},
                    {"name": "Estimate wind production", "executedBy": "production extension", "description": "Apply reconstructed power curves to wind-speed histograms at turbine hub height to estimate gross capacity factors."},
                    {"name": "Estimate wakes and net output", "executedBy": "production extension", "description": "Use directional wind roses and Jensen/Park wake geometry, then multiply by availability and electrical efficiency."},
                    {"name": "Run coupled SES model", "executedBy": "SES model", "description": "Feed contracted-pipeline capacity-weighted capacity factor and investment path into the fishery, wind-benefit and passive-use model; calculate discounted present values."}
                ]},
                "designConcepts": {
                    "basicPrinciples": "Logistic surplus production for fish stock; wind power curves applied to hourly-frequency histograms; Jensen/Park engineering wake model; capacity-factor weighted energy and discounted SES benefits.",
                    "emergence": "Farm output and cluster losses emerge from turbine locations, turbine specifications, wind distributions and directional interactions.",
                    "adaptation": "None. Turbines, fisheries rule and investment pathway do not adapt during a run.",
                    "objectives": "Compare discounted wind, fishery and passive-use benefits under the contracted wind pipeline and harvest rule.",
                    "learning": "None.",
                    "prediction": "No forecasting by agents; supplied wind histograms represent 2020–2025 weather-model periods and are used as production climatologies.",
                    "sensing": "No agents sense the environment.",
                    "interaction": "Turbines interact through directional wakes; wind investment affects fish growth and fishing costs in the coupled SES equations.",
                    "stochasticity": "None within a run. Uncertainty is explored through alternative wind datasets and power-curve reconstructions.",
                    "collectives": "Turbines are grouped by wind site and national project; mapped sites form a cluster for wake analysis.",
                    "observation": "GeoPackage turbine and farm layers; layout, gross/net capacity-factor tables; scenario present values; capacity-factor and present-value sensitivity tables."
                },
                "initialization": {"description": "The fish stock starts from the 2025 ICES assessment state; investment follows the contracted Polish offshore pipeline, excluding Baltic West. Turbine positions and specifications come from the bundled OSM snapshot, assignment table and turbine-specification table.", "links": [{"href": "../../data/ices_sprat_spr.27.22-32_2025_summary.csv", "title": "ICES 2025 sprat summary", "type": "text/csv"}]},
                "inputData": [
                    {"name": name, "description": description, "source": f"../../data/{filename}", "format": "application/geo+json" if filename.endswith(".geojson") else "text/csv"}
                    for name, filename, description in INPUTS
                ],
                "outputData": [
                    {"name": "Baltic production GeoPackage", "description": "Turbine point layer with modeled wake and capacity-factor attributes, and farm MultiPoint layer with model output.", "source": "baltic-production.gpkg", "format": "application/geopackage+sqlite3"},
                    {"name": "Scenario and sensitivity tables", "description": "Present-value comparisons, gross capacity factors, and capacity-factor/PV sensitivity grids.", "source": "scenario_present_values.csv", "format": "text/csv"}
                ],
                "submodels": [
                    {"name": "Wind production and wakes", "equations": "CF_gross = sum_bin(hours_bin × power(speed_bin)) / (sum_bin(hours_bin) × rated_power); wake deficit follows Jensen/Park geometry; CF_net = CF_gross × wake_efficiency × availability × electrical_efficiency.", "parameterization": f"Power curves are bounded reconstructions anchored to the IEA 15 MW reference curve and commercial turbine specifications. Jensen wake decay k={wake_k}; availability={availability}; electrical efficiency={electrical}. Wind distributions are bundled ICON-EU/DMI HARMONIE-AROME/ERA5 histograms and ICON-EU direction roses. Baltic West receives a proxy average modeled wake efficiency because no turbine layout is assigned. This run's capacity-weighted CF for the contracted pipeline is {contracted_cf:.4f}.", "links": [{"href": "../../ses_production.py", "rel": "describedby", "title": "Wind production and wake calculation source"}]},
                    {"name": "Coupled fishery–wind–public SES", "equations": "G(x,w)=(alpha-epsilon_1*w)*x-beta*x^2; x_(t+1)=x_t+G(x_t,w_t)-q_t; w_(t+1)=w_t+I_(w,t)-delta*w_t; PV=sum_t (b_f+b_w+b_p)_t/(1+r)^(t+1).", "parameterization": "Fish growth is fitted to ICES 2025 sprat SSB and catch data. Harvest follows ICES reference points. Investment follows the national contracted pipeline excluding Baltic West. Economic values and their status/source are in economic_inputs.csv. The extension capacity factor is capacity weighted over the contracted projects; compare the notebook scenario table for present values.", "links": [{"href": "../../ses_model.py", "rel": "describedby", "title": "Coupled SES equations and simulation source"}]}
                ]
            }
        },
        "links": [{"rel": "describedby", "href": "bblocks://ogc.hosted.seadots.odd-protocol", "type": "application/schema+json", "title": "ODD Protocol record schema"}]
    }
    odd_sections = odd["properties"]["odd"]
    odd_description = [
        "ODD Protocol model description — Overview, Design concepts and Details.",
        "PURPOSE: " + odd_sections["purpose"],
        "PATTERNS: " + " ".join(f"{p['name']}: {p['description']} Reference: {p['reference']}" for p in odd_sections["patterns"]),
        "ENTITIES: " + " ".join(
            f"{entity['name']} ({entity['entityType']}): " + "; ".join(
                f"{v['name']} [{v.get('unit', 'unit not specified')}]: {v['description']}" for v in entity["stateVariables"]
            ) + f" Scales: {entity['scales']['spatial']}; {entity['scales']['temporal']}."
            for entity in odd_sections["entities"]
        ),
        "PROCESS OVERVIEW: " + odd_sections["processOverview"]["scheduling"] + " " + " ".join(
            f"{p['name']}: {p['description']}" for p in odd_sections["processOverview"]["processes"]
        ),
        "DESIGN CONCEPTS: " + " ".join(f"{key}: {value}" for key, value in odd_sections["designConcepts"].items()),
        "INITIALIZATION: " + odd_sections["initialization"]["description"],
        "INPUT DATA: " + " ".join(
            f"{item['name']} ({item['source']}): {item['description']}" for item in odd_sections["inputData"]
        ),
        "OUTPUT DATA: " + " ".join(
            f"{item['name']} ({item['source']}): {item['description']}" for item in odd_sections["outputData"]
        ),
        "SUBMODELS: " + " ".join(
            f"{item['name']}. Equation: {item['equations']} Parameterization: {item['parameterization']} References: " +
            ", ".join(link["href"] for link in item.get("links", []))
            for item in odd_sections["submodels"]
        ),
    ]

    # ---- catalog records with provenance (SeaDOTs catalog-data + catalog-execution building blocks)
    # Inputs and the output are catalog-data STAC Items (role input/output); the run is a catalog-execution
    # record (prov:Activity) that used the inputs and generated the output. The output carries the same
    # chain itself: properties.derivedFrom (prov:wasDerivedFrom), wasGeneratedBy (item-prov) and the
    # derived_from / via links.
    finished = datetime.now(timezone.utc)
    run_id = "baltic-ses-production-" + finished.strftime("%Y%m%dT%H%M%SZ")
    execution_id = f"urn:baltic-ses:execution:{run_id}"
    inputs_dir = output_dir / "inputs"
    inputs_dir.mkdir(exist_ok=True)
    for old in inputs_dir.glob("*.json"):
        old.unlink()
    input_records = []
    for name, filename, description in INPUTS:
        record = _input_record(data_dir / filename, name, description)
        path = inputs_dir / f"{record['id']}.json"
        path.write_text(json.dumps(record, indent=2, ensure_ascii=False) + "\n")
        input_records.append(f"inputs/{path.name}")
    notebook_agent = {"provType": "SoftwareAgent", "id": "../../baltic_ses_production_extension.ipynb",
                      "name": "Baltic SES production extension notebook (ses_production.py, ses_model.py)"}
    activity = {"provType": "Activity", "id": execution_id, "endedAtTime": finished.isoformat(timespec="seconds"),
                "wasAssociatedWith": notebook_agent, "used": input_records, "generated": ["stac-item.json"]}
    if started_at is not None:
        activity["startedAtTime"] = started_at.astimezone(timezone.utc).isoformat(timespec="seconds")
    execution = {
        "id": execution_id, "type": "Feature", "itemType": "record",
        "conformsTo": ["https://docs.ogc.org/is/20-004/20-004.html", "http://www.w3.org/TR/prov-o/"],
        "geometry": None,
        "properties": {
            "type": "Execution", "title": f"Baltic SES production extension run {run_id}",
            "workflow": "../../baltic_ses_production_extension.ipynb",
            **({"startTime": activity["startedAtTime"]} if "startedAtTime" in activity else {}),
            "endTime": activity["endedAtTime"], "status": "completed",
            "parameters": {"availability": availability, "electrical_efficiency": electrical, "wake_decay_k": wake_k,
                           "contracted_capacity_factor": round(float(contracted_cf), 6)},
            "inputRecords": input_records, "outputRecords": ["stac-item.json"]
        },
        "links": [{"rel": "describedby", "href": "bblocks://ogc.hosted.seadots.catalog-execution", "type": "application/schema+json"},
                  {"rel": "related", "href": "../../baltic_ses_production_extension.ipynb", "type": "application/x-ipynb+json", "title": "Workflow (notebook)"}]
                 + [{"rel": "related", "href": h, "type": "application/geo+json"} for h in input_records + ["stac-item.json"]]
    }
    execution_path = output_dir / "execution.json"
    execution_path.write_text(json.dumps(execution, indent=2, ensure_ascii=False) + "\n")

    bounds = turbines.total_bounds
    geometry = mapping(turbines.unary_union.convex_hull)
    stac = {
        "type": "Feature", "itemType": "record", "stac_version": "1.0.0", "stac_extensions": CATALOG_EXTENSIONS,
        "id": run_id,
        "geometry": geometry, "bbox": [float(v) for v in bounds],
        "properties": {
            "title": "Baltic SES offshore-wind production model output",
            "description": "\n\n".join(odd_description + ["PROVENANCE AND LICENSING: Source licenses vary by dataset; OpenStreetMap-derived geometry is ODbL 1.0. The linked assets contain every input snapshot, spatial model output, scenario result and sensitivity table for this run."]),
            "datetime": finished.isoformat(timespec="seconds"),
            "start_datetime": "2020-01-01T00:00:00Z", "end_datetime": "2050-12-31T23:59:59Z",
            "license": "various",
            "role": "output",
            "derivedFrom": input_records
        },
        "wasGeneratedBy": activity,
        "assets": {
            "data": {"href": "baltic-production.gpkg", "type": "application/geopackage+sqlite3", "title": "Spatial turbine and farm model outputs", "roles": ["data", "result"]},
            "scenario_results": {"href": scenarios_path.name, "type": "text/csv", "title": "Scenario present-value comparison", "roles": ["data", "result"]},
            "capacity_factor_sensitivity": {"href": cf_path.name, "type": "text/csv", "title": "Capacity-factor sensitivity grid", "roles": ["data", "result"]},
            "wind_pv_sensitivity": {"href": pv_path.name, "type": "text/csv", "title": "Wind present-value sensitivity grid", "roles": ["data", "result"]},
            "gross_capacity_factors": {"href": gross_path.name, "type": "text/csv", "title": "Gross capacity factors by site and curve/wind dataset", "roles": ["data", "result"]},
            "layout_summary": {"href": summary_path.name, "type": "text/csv", "title": "Turbine layout and reported capacity comparison", "roles": ["data", "result"]}
        },
        "links": [
            {"rel": "related", "href": "../../baltic_ses_production_extension.ipynb", "type": "application/x-ipynb+json", "title": "Workflow (notebook) run by the execution"},
            {"rel": "related", "href": "../../ses_production.py", "type": "text/x-python", "title": "Wind production and wake model source"},
            {"rel": "related", "href": "../../ses_model.py", "type": "text/x-python", "title": "Coupled SES model source"},
            {"rel": "describedby", "href": "bblocks://ogc.hosted.seadots.odd-protocol", "type": "application/schema+json", "title": "ODD Protocol record profile; description is embedded in this STAC Item"},
            {"rel": "describedby", "href": "bblocks://ogc.hosted.seadots.catalog-data", "type": "application/schema+json", "title": "SeaDOTs Catalog Data bblock"},
            {"rel": "via", "href": execution_path.name, "type": "application/geo+json", "title": "Execution record (catalog-execution, prov:Activity)"}
        ] + [{"rel": "derived_from", "href": h, "type": "application/geo+json"} for h in input_records]
    }
    for _, filename, description in INPUTS:
        stac["assets"]["input_" + filename.rsplit(".", 1)[0].replace("-", "_").replace(".", "_")] = {
            "href": f"../../data/{filename}", "type": _media_type(filename),
            "title": filename, "description": description, "roles": ["input", "metadata"]
        }
    stac_path = output_dir / "stac-item.json"

    # ---- JSON-LD alternates of the result tables: same rows, columns defined in data/model_inputs.jsonld
    inputs_ld = data_dir / "model_inputs.jsonld"
    context_path = output_dir / RESULT_CONTEXT
    context_path.write_text(json.dumps(result_context(inputs_ld), indent=2, ensure_ascii=False) + "\n")
    stac["assets"]["result_context"] = {"href": context_path.name, "type": "application/ld+json",
                                        "title": "JSON-LD context of the result tables", "roles": ["metadata"]}
    jsonld_paths = {}
    for name, (csv_path, title, rows) in _result_tables(scenarios_path, cf_path, pv_path, gross_path, summary_path,
                                                        scenario_results, cf_grid, pv_grid, gross, summary).items():
        path = output_dir / f"{name}.jsonld"
        path.write_text(json.dumps({
            "@context": RESULT_CONTEXT,
            "@id": f"urn:baltic-ses:result:{run_id}:{name}", "@type": "ResultTable", "title": title,
            "isPartOf": stac_path.name, "generatedBy": execution_id, "alternateOf": csv_path.name,
            "definedBy": f"../../data/{inputs_ld.name}", "rows": rows}, indent=2, ensure_ascii=False) + "\n")
        jsonld_paths[name] = path
        stac["assets"][f"{name}_jsonld"] = {"href": path.name, "type": "application/ld+json",
                                            "title": f"{title} (JSON-LD, columns defined in model_inputs.jsonld)",
                                            "roles": ["data", "result", "metadata"]}

    # ---- every control parameter of this run, appended to data/model_run_provenance.jsonld
    extension_pe = scenario_results.filter(like="This extension", axis=0)
    values = {**{k: v for k, v in (model_parameters or {}).items() if np.isscalar(v)},
              "availability": availability, "electrical_efficiency": electrical, "wake_decay_k": wake_k,
              "capacity_factor": float(contracted_cf)}
    if len(extension_pe) and "p_e (EUR m per GW-yr)" in extension_pe:
        values["pe"] = float(extension_pe["p_e (EUR m per GW-yr)"].iloc[0])
    run_path = record_run(data_dir, execution_id, "baltic_ses_production_extension.ipynb run", values,
                          generated=[f"../{output_dir.parent.name}/{output_dir.name}/{stac_path.name}"
                                     if output_dir.parent.parent == data_dir.parent else str(stac_path)],
                          note=f"AVAILABILITY={availability}, ELECTRICAL={electrical}, WAKE_K={wake_k}; "
                               "p_e from the production extension's capacity factor")
    stac["links"].append({"rel": "related", "href": f"../../data/{run_path.name}", "type": "application/ld+json",
                          "title": "Control parameters of this run (PROV, model_run_provenance.jsonld)"})
    stac["links"].append({"rel": "related", "href": f"../../data/{inputs_ld.name}", "type": "application/ld+json",
                          "title": "Parameter, unit and output-variable definitions (model_inputs.jsonld)"})

    stac_path.write_text(json.dumps(stac, indent=2, ensure_ascii=False) + "\n")
    return {"gpkg": gpkg, "stac": stac_path, "execution": execution_path, "inputs": inputs_dir,
            "scenario_results": scenarios_path, "cf_sensitivity": cf_path, "pv_sensitivity": pv_path,
            "jsonld": jsonld_paths, "context": context_path, "run_parameters": run_path}


# ---------------------------------------------------------------- result tables as JSON-LD
RESULT_CONTEXT = "production-results.context.jsonld"
SCENARIO_COLUMNS = {"CF (contracted, capacity-weighted)": "capacity_factor", "p_e (EUR m per GW-yr)": "wind_revenue_per_gw",
                    "PV wind": "pv_wind", "PV fishery": "pv_fishery", "PV public": "pv_public", "PV total": "pv_total"}
LAYOUT_COLUMNS = {"turbines": "turbine_count", "model": "turbine_model", "rotor_m": "rotor_diameter",
                  "hub_m_osm": "hub_height_osm", "project": "project", "unit_mw": "unit_power", "hub_m": "hub_height",
                  "MW_from_turbines": "power_from_turbines", "MW_national": "power_national"}
GROSS_COLUMNS = {"project": "project", "turbine": "turbine_model", "hub_m": "hub_height", "band at hub (ICON)": "gross_cf_band"}


def _graph(path):
    raw = json.loads(Path(path).read_text(encoding="utf-8"))
    return raw.get("@context", {}), raw.get("@graph", [])


def result_context(model_inputs):
    """JSON-LD context of the result tables, generated from the ses:OutputVariable nodes of model_inputs.jsonld:
    each column term maps to its variable IRI (numbers typed xsd:double when the variable has a unit)."""
    _, graph = _graph(model_inputs)
    ctx = {"@version": 1.1, "ses": "urn:baltic-ses:vocab:", "dct": "http://purl.org/dc/terms/",
           "prov": "http://www.w3.org/ns/prov#", "rdfs": "http://www.w3.org/2000/01/rdf-schema#",
           "xsd": "http://www.w3.org/2001/XMLSchema#",
           "ResultTable": "ses:ResultTable", "title": "dct:title",
           "isPartOf": {"@id": "dct:isPartOf", "@type": "@id"},
           "generatedBy": {"@id": "prov:wasGeneratedBy", "@type": "@id"},
           "alternateOf": {"@id": "prov:alternateOf", "@type": "@id"},
           "definedBy": {"@id": "rdfs:isDefinedBy", "@type": "@id"},
           "rows": {"@id": "ses:row", "@container": "@set"},
           "estimates": {"@id": "ses:estimate", "@container": "@set"}}
    for n in graph:
        if n.get("@type") in ("ses:OutputVariable", "ses:Indicator") and n.get("term"):
            if n.get("valueType"):
                ctx[n["term"]] = {"@id": n["@id"], "@type": n["valueType"]}
            elif n.get("modelUnit"):
                ctx[n["term"]] = {"@id": n["@id"], "@type": "xsd:double"}
            else:
                ctx[n["term"]] = n["@id"]
    return {"@context": ctx}


def _plain(v):
    if v is None or (isinstance(v, float) and np.isnan(v)) or (not isinstance(v, str) and pd.isna(v)):
        return None
    return v.item() if hasattr(v, "item") else v


def _rows(df, columns, index_term):
    out = []
    for idx, row in df.iterrows():
        r = {index_term: _plain(idx)}
        r.update({term: _plain(row[col]) for col, term in columns.items() if col in row and _plain(row[col]) is not None})
        out.append(r)
    return out


def _grid_rows(grid, value_term):
    return [{"wind_dataset": str(w), "power_curve": str(c), value_term: _plain(v)}
            for w, row in grid.iterrows() for c, v in row.items() if _plain(v) is not None]


def _result_tables(scenarios_path, cf_path, pv_path, gross_path, summary_path,
                   scenario_results, cf_grid, pv_grid, gross, summary):
    estimates = [c for c in gross.columns if c not in GROSS_COLUMNS]
    gross_rows = []
    for site, row in gross.iterrows():
        r = {"wind_site": site, **{t: _plain(row[c]) for c, t in GROSS_COLUMNS.items() if c in row and _plain(row[c]) is not None}}
        r["estimates"] = [{"configuration": c, "gross_capacity_factor": _plain(row[c])} for c in estimates if _plain(row[c]) is not None]
        gross_rows.append(r)
    return {
        "scenario_present_values": (scenarios_path, "Scenario present values", _rows(scenario_results, SCENARIO_COLUMNS, "scenario")),
        "capacity_factor_sensitivity": (cf_path, "Net capacity factor of the contracted pipeline by wind dataset and power curve",
                                        _grid_rows(cf_grid, "net_capacity_factor")),
        "wind_present_value_sensitivity": (pv_path, "Present value of wind by wind dataset and power curve", _grid_rows(pv_grid, "pv_wind")),
        "gross_capacity_factors": (gross_path, "Gross capacity factors by wind site", gross_rows),
        "layout_summary": (summary_path, "Turbine layout and reported capacity by wind site", _rows(summary, LAYOUT_COLUMNS, "wind_site")),
    }


# ---------------------------------------------------------------- run parameters as PROV
def record_run(data_dir, run_id, label, values, generated=(), note=None):
    """Append one run's control parameters to data/model_run_provenance.jsonld, in the vocabulary of
    data/model_inputs.jsonld: a prov:Activity that used the source datasets, and one prov:Entity per
    parameter value (derived from the parameter definition, with its value, unit and evidence status).

    Runs of other notebooks in the file are kept; an earlier run with the same ``label`` is replaced."""
    data_dir = Path(data_dir)
    context, graph = _graph(data_dir / "model_inputs.jsonld")
    node = {n["@id"]: n for n in graph}
    params = {n["key"]: n for n in graph if n.get("@type") in ("ses:ModelParameter", "ses:ProductionParameter") and n.get("key")}

    def datasets(i, seen):
        if i in seen:
            return set()
        seen.add(i)
        n = node.get(i, {})
        if n.get("@type") == "dcat:Dataset":
            return {i}
        nxt = [x for k in ("derivedFrom", "generatedBy", "used") for x in (n.get(k) if isinstance(n.get(k), list) else [n.get(k)]) if x]
        return set().union(set(), *[datasets(j, seen) for j in nxt])

    used = sorted(set().union(set(), *[datasets(params[k]["@id"], set()) for k in values if k in params]))
    run = [{"@id": run_id, "@type": "prov:Activity", "label": label, "used": used,
            **({"generated": list(generated)} if generated else {}), **({"note": note} if note else {})}]
    for key, value in values.items():
        p = params.get(key)
        if p is None:
            continue
        run.append({"@id": f"{run_id}:{key}", "@type": "prov:Entity", "generatedBy": run_id, "derivedFrom": [p["@id"]],
                    "label": f"{key} = {value:.6g}", "value": float(value), "status": p.get("status"),
                    **({"unit": p["modelUnit"]} if p.get("modelUnit") else {})})
    path = data_dir / "model_run_provenance.jsonld"
    kept = []
    if path.is_file():
        _, old = _graph(path)
        replaced = {n["@id"] for n in old if n.get("@type") == "prov:Activity" and n.get("label") == label}
        kept = [n for n in old if n["@id"] not in replaced and n.get("generatedBy") not in replaced]
    path.write_text(json.dumps({"@context": context, "@graph": kept + run}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return path


CATALOG_EXTENSIONS = ["https://stac-extensions.github.io/cf/v0.2.0/schema.json",
                      "https://stac-extensions.github.io/prov/v1.0.0/schema.json"]


def _media_type(filename):
    return "application/geo+json" if filename.endswith((".geojson", ".json")) else "text/csv"


def _input_record(path, title, description):
    """A catalog-data STAC Item with role ``input`` for one input file of the run.

    For inputs in the common wind-farm model the record carries the extent of the features and, from their
    provenance properties, the source dataset (``derivedFrom``) and snapshot date."""
    stem = path.name.rsplit(".", 1)[0].replace(".", "_")
    geometry, bbox, when, derived = None, None, None, []
    if path.suffix == ".geojson":
        fc = gpd.read_file(path)
        located = fc[fc.geometry.notna() & ~fc.geometry.is_empty]
        if len(located):
            geometry = mapping(located.unary_union.convex_hull)
            bbox = [float(v) for v in located.total_bounds]
        raw = json.loads(path.read_text(encoding="utf-8"))
        props = [f.get("properties") or {} for f in raw.get("features", [])]
        dates = sorted({p["source_snapshot_date"] for p in props if p.get("source_snapshot_date")})
        when = dates[-1] if dates else None
        derived = sorted({p["source_reference"] for p in props if p.get("source_reference")})
    if when is None:
        when = datetime.fromtimestamp(path.stat().st_mtime, timezone.utc).isoformat(timespec="seconds")
    elif len(when) == 10:
        when += "T00:00:00Z"
    record = {
        "id": stem, "type": "Feature", "itemType": "record", "stac_version": "1.0.0",
        "stac_extensions": CATALOG_EXTENSIONS, "geometry": geometry,
        "properties": {"title": title, "description": description, "datetime": when, "role": "input",
                       **({"derivedFrom": derived} if derived else {})},
        "assets": {"data": {"href": f"../../../data/{path.name}", "type": _media_type(path.name), "title": path.name,
                            "roles": ["data", "input"]}},
        "links": [{"rel": "describedby", "href": "bblocks://ogc.hosted.seadots.catalog-data", "type": "application/schema+json",
                   "title": "SeaDOTs Catalog Data bblock"}]
                 + [{"rel": "derived_from", "href": d} for d in derived]
    }
    if bbox:
        record["bbox"] = bbox
    return record
