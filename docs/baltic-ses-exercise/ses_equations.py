"""Equations of the Baltic SES pipeline as SeaDOTs ``equation-property-relationship`` records.

Each formula that derives one quantity (a parameter, a model variable, an output variable or an indicator of
``data/model_inputs.jsonld``) becomes one EquationPropertyRelationship record
(``_sources/equation-property-relationship``):

* ``toProperty`` is the derived quantity and ``targetDefinition`` carries its ``mathExpression`` (byte-identical to
  ``equation``) and ``wasDerivedFrom`` (every symbol's ``fromProperty``);
* ``symbols[]`` is the complete symbol table: the LaTeX symbol as it occurs in ``equation``, the abstract property
  it stands for, its kind, QUDT quantity kind, role and operator, and the concrete ``bindings`` (source dataset
  columns, the parameter definition, or the result-table column) that realise it;
* terms iterated over years, bins, turbines or projects are ``indexed`` and the target declares the
  ``aggregation``;
* ``model`` is the Python module, ``implementedBy`` the function (file#function) and ``evidence`` the pipeline
  step (the ``ses:Equation`` node of model_inputs.jsonld) the formula belongs to.

The pipeline steps of model_inputs.jsonld often combine several formulas on one line; here each formula that has its
own target is a separate record, as the block requires one ``toProperty`` per record.

``build()`` writes ``data/equations/<key>.json`` (one record each, plain JSON as in the block's examples) and
``data/equations/equations.jsonld`` (all records with the block's JSON-LD context), and checks the records against the
block's schema rules and the SHACL rules of ``_sources/ontology/rules.shacl`` (``check()``).
"""
from __future__ import annotations

import json
from pathlib import Path

EXERCISE = Path(__file__).resolve().parent
REPO = EXERCISE.parents[1]
DATA = EXERCISE / "data"
BLOCK = REPO / "_sources" / "equation-property-relationship"
SHACL = REPO / "_sources" / "ontology" / "rules.shacl"
OUT = DATA / "equations"

SES = "urn:baltic-ses:vocab:"
PAR = "urn:baltic-ses:parameter:"
VAR = "urn:baltic-ses:variable:"
MV = "urn:baltic-ses:model-variable:"
REF = "urn:baltic-ses:reference-point:"
DS = "urn:baltic-ses:dataset:"
EQ = "urn:baltic-ses:equation:"
REC = "urn:baltic-ses:equation-relationship:"
QK = "quantitykind:"
YEAR = SES + "SimulationYear"               # index classes of aggregated terms
ICES_YEAR = SES + "AssessmentYear"
BIN = SES + "WindSpeedBin"
SECTOR_BIN = SES + "DirectionSpeedBin"
TURBINE = SES + "Turbine"
PROJECT = SES + "NationalProject"
CODE = "https://github.com/ogcincubator/bblocks-seadots/blob/master/docs/baltic-ses-exercise/"
MODELS = {
    "ses": {"id": "baltic-ses-model", "name": "Baltic SES model (Case-example II): sprat, offshore wind and passive use",
            "uri": CODE + "ses_model.py"},
    "production": {"id": "baltic-ses-production-extension", "name": "Baltic SES production extension: turbines, wakes and capacity factor",
                   "uri": CODE + "ses_production.py"},
    "product": {"id": "baltic-ses-exercise-indicators", "name": "Baltic SES exercise indicators (stored run)",
                "uri": CODE + "ses_exercise_product.py"},
}


# ------------------------------------------------------------------ symbol registry
def b(variable, role="primary", scope=None, evidence=None, index_value=None):
    """One binding: the concrete IRI that realises an abstract symbol."""
    out = {"variable": variable, "bindingRole": role}
    if index_value:
        out["indexValue"] = index_value
    if scope:
        out["validityScope"] = scope
    if evidence:
        out["evidence"] = evidence
    return out


def col(dataset, column):
    """IRI of a column of an input dataset."""
    return f"{dataset}#{column}"


ECON = DS + "economic-inputs"
SYM = {}


def sym(key, symbol, prop, kind, dim=None, unit=None, bindings=None, aliases=(), explanation=None):
    SYM[key] = {"symbol": symbol, "fromProperty": prop, "variableKind": kind, "dimensionKind": dim and QK + dim,
                "unit": unit, "bindings": bindings or [b(prop)], "symbolAliases": list(aliases), "explanation": explanation}


# fish stock and fishery
sym("x", "x_t", MV + "x", "extensiveQuantity", "Mass", "ses:MegaTONNE",
    [b(SES + "biomass", scope="column biomass of outputs/*/scenario_trajectories.jsonld"),
     b(VAR + "sprat-ssb", "alternate", "x_0 and calibration: ICES SSB (tonnes / 10^6)", DS + "ices-sag-20915")],
    ["x"], "Fish biomass in the model, calibrated on ICES spawning-stock biomass.")
sym("ssb", "x_t", VAR + "sprat-ssb", "extensiveQuantity", "Mass", "ses:MegaTONNE",
    [b(col(DS + "ices-sag-20915", "SSB"), scope="ICES SAG SummaryTable, spr.27.22-32, assessment 2025; tonnes / 10^6", evidence=DS + "ices-sag-20915"),
     b(col(DS + "ices-sag-22378", "SSB"), "alternate", "assessment 2026 (freshness check, part 6)", DS + "ices-sag-22378")],
    ["SSB_t"], "ICES spawning-stock biomass in year t.")
sym("catch_obs", "q_t", VAR + "sprat-catch", "extensiveQuantity", "Mass", "ses:MegaTONNE",
    [b(col(DS + "ices-sag-20915", "Catches"), scope="ICES SAG SummaryTable; tonnes / 10^6", evidence=DS + "ices-sag-20915")],
    ["Catches_t"], "ICES total catch in year t.")
sym("q", "q_t", MV + "q", "extensiveQuantity", "Mass", "ses:MegaTONNE",
    [b(SES + "catch", scope="column catch of outputs/*/scenario_trajectories.jsonld")], ["q"], "Catch in the model, per year.")
sym("w", "w_t", SES + "windCapacity", "extensiveQuantity", "Power", "unit:GigaW",
    [b(SES + "windCapacity", scope="column wind_capacity of outputs/*/scenario_trajectories.jsonld")], ["w"], "Installed wind capacity.")
sym("Iw", "I_{w,t}", PAR + "Iw_contracted", "extensiveQuantity", "Power", "unit:GigaW",
    [b(SES + "investmentContracted", scope="scenarios S1, S3 (contracted pipeline)"),
     b(SES + "investmentFull", "alternate", "scenario S2 (full pipeline incl. Baltic West)")], ["I_w(t)", "Iw"], "New capacity in year t, from the national pipeline.")
sym("G", "G_t", MV + "G", "extensiveQuantity", "Mass", "ses:MegaTONNE", None, ["G(x_t, w_t)"], "Surplus production (growth) of the model stock in year t.")
sym("S", "S_t", SES + "surplusObserved", "extensiveQuantity", "Mass", "ses:MegaTONNE", None, ["S"], "Observed surplus production in assessment year t.")
sym("Shat", "\\hat S_t", SES + "surplusFitted", "extensiveQuantity", "Mass", "ses:MegaTONNE", None, ["S_hat"], "Fitted surplus production.")
sym("F", "F_y", SES + "fishingMortality", "rateCoefficient", "Frequency", "unit:PER-YR",
    [b(col(DS + "ices-sag-20915", "F"), scope="ICES fishing mortality, ages 3-5", evidence=DS + "ices-sag-20915")], ["F"], "ICES fishing mortality in year y.")
for k, s, lab in [("alpha", "\\alpha", "Intrinsic growth rate"), ("beta", "\\beta", "Density dependence")]:
    sym(k, s, PAR + k, "rateCoefficient", "Frequency" if k == "alpha" else None, "unit:PER-YR" if k == "alpha" else "ses:PER-MegaTONNE-YR",
        [b(PAR + k, scope="FIT: surplus-production regression on ICES 2025", evidence=DS + "ices-sag-20915")], [k], lab + ".")
sym("eps1", "\\varepsilon_1", PAR + "eps1", "adjustmentFactor", None, None, [b(PAR + "eps1", scope="ASSUMPTION; 0 in base, 5 % of α at full build-out in S2")], ["eps1"], "Wind effect on fish growth, per GW.")
sym("eps2", "\\varepsilon_2", PAR + "eps2", "adjustmentFactor", None, None, [b(PAR + "eps2", scope="ASSUMPTION; 1 % of c_1 per GW in base, 5 % in S2")], ["eps2"], "Wind effect on fishing cost, per GW.")
sym("p", "p", PAR + "p", "intensiveQuantity", None, "ses:MegaEUR-PER-MegaTONNE",
    [b(PAR + "p", evidence=DS + "eumofa-sprat-price")], [], "Fish price (first-sale price of sprat).")
sym("c1", "c_1", PAR + "cof1", "adjustmentFactor", None, None, None, ["cof1"], "Fishing cost scale.")
sym("c2", "c_2", PAR + "cof2", "adjustmentFactor", "Dimensionless", "unit:UNITLESS", None, ["cof2"], "Catch-cost exponent.")
sym("pe", "p_e", PAR + "pe", "intensiveQuantity", None, "ses:MegaEUR-PER-GigaW-YR",
    [b(PAR + "pe", scope="main notebook: auction price × assumed CF 0.45", evidence=DS + "windeurope-pl-auction-2025"),
     b(SES + "windRevenuePerGW", "alternate", "production extension: modelled capacity factor")], ["pe"], "Wind revenue per GW and year.")
sym("ce1", "c_{e1}", PAR + "cofe1", "intensiveQuantity", None, "ses:MegaEUR-PER-GigaW-YR", None, ["cofe1"], "Wind operating cost per GW and year.")
sym("ce2", "c_{e2}", PAR + "cofe2", "adjustmentFactor", "Dimensionless", "unit:UNITLESS", None, ["cofe2"], "Wind cost exponent.")
sym("pI", "p_I", PAR + "Iwp", "intensiveQuantity", None, "ses:MegaEUR-PER-GigaW", [b(PAR + "Iwp", evidence=DS + "baltica2-investment")], ["Iwp"], "Investment cost per GW.")
sym("delta", "\\delta", PAR + "dl", "rateCoefficient", "Frequency", "unit:PER-YR", None, ["dl"], "Depreciation rate.")
sym("r", "r", PAR + "roi", "rateCoefficient", "Frequency", "unit:PER-YR", [b(PAR + "roi", evidence=ECON)], ["roi"], "Discount rate.")
sym("u1", "u_1", PAR + "pu1", "adjustmentFactor", None, "ses:MegaEUR", None, ["pu1"], "Passive-use scale.")
sym("u2", "u_2", PAR + "pu2", "adjustmentFactor", "Dimensionless", "unit:UNITLESS", None, ["pu2"], "Passive-use exponent for fish.")
sym("u3", "u_3", PAR + "pu3", "adjustmentFactor", "Dimensionless", "unit:UNITLESS", None, ["pu3"], "Passive-use exponent for wind.")
sym("bf", "b_{f,t}", SES + "fisheryBenefit", "extensiveQuantity", None, "ses:MegaEUR", None, ["b_f"], "Fishery net benefit in year t.")
sym("bw", "b_{w,t}", SES + "windBenefit", "extensiveQuantity", None, "ses:MegaEUR", None, ["b_w"], "Wind net benefit in year t.")
sym("bp", "b_{p,t}", SES + "passiveUseBenefit", "extensiveQuantity", None, "ses:MegaEUR", None, ["b_p"], "Passive-use benefit in year t.")
sym("PVf", "PV_f", SES + "pvFishery", "extensiveQuantity", None, "ses:MegaEUR", None, [], "Present value of the fishery benefit.")
sym("PVw", "PV_w", SES + "pvWind", "extensiveQuantity", None, "ses:MegaEUR", None, [], "Present value of the wind benefit.")
sym("PVp", "PV_p", SES + "pvPublic", "extensiveQuantity", None, "ses:MegaEUR", None, [], "Present value of the passive-use benefit.")
sym("PV", "PV", SES + "pvTotal", "extensiveQuantity", None, "ses:MegaEUR", None, [], "Total present value.")
sym("h", "h", SES + "harvestRate", "rateCoefficient", "Dimensionless", "unit:UNITLESS", None, ["h_t"], "Harvest rate q/x.")
sym("Bmsy", "B_{MSY}", SES + "bmsy", "extensiveQuantity", "Mass", "ses:MegaTONNE", None, ["Bmsy"], "Biomass at maximum sustainable yield.")
sym("RB", "R_{B,t}", SES + "biomassRatio", "adjustmentFactor", "Dimensionless", "unit:UNITLESS", None, ["x/B_MSY"], "Biomass relative to B_MSY.")
sym("Rh", "R_{h,t}", SES + "harvestRatio", "adjustmentFactor", "Dimensionless", "unit:UNITLESS", None, ["h/h_MSY"], "Harvest rate relative to h_MSY.")
for key, s, unit, dim, lab in [("Blim", "B_{lim}", "ses:MegaTONNE", "Mass", "Limit biomass Blim"), ("MSYBtrigger", "B_{trig}", "ses:MegaTONNE", "Mass", "MSY Btrigger"),
                               ("FMSY", "F_{MSY}", "unit:PER-YR", "Frequency", "FMSY")]:
    sym(key, s, REF + key, "intensiveQuantity" if key == "FMSY" else "extensiveQuantity", dim, unit,
        [b(col(DS + "ices-sag-20915", key), scope="ICES FishStockReferencePoints, assessment 2025" + ("; tonnes / 10^6" if unit != "unit:PER-YR" else ""),
           evidence=DS + "ices-sag-20915")], [key], lab + " (ICES reference point).")
# economic inputs (econ: rows of economic_inputs.csv)
for key, s, row, lab, ds in [
        ("pkg", "p_{kg}", "sprat_first_sale_price_PL_2024", "First-sale price of sprat, EUR/kg", DS + "eumofa-sprat-price"),
        ("pauc", "p_{auc}", "offshore_wind_auction_price_2025", "Offshore wind auction price, EUR/MWh", DS + "windeurope-pl-auction-2025"),
        ("CFa", "CF", "capacity_factor", "Capacity factor (assumed 0.45 in the main notebook)", ECON),
        ("scost", "s_{cost}", "fishing_cost_share", "Fishing cost as a share of revenue at the 2024 state", ECON),
        ("capex", "C_{B2}", "baltica2_investment", "Baltica 2 investment, EUR million", DS + "baltica2-investment"),
        ("cap", "K_{B2}", "baltica2_capacity", "Baltica 2 capacity, MW", DS + "national"),
        ("life", "L", "turbine_lifetime", "Turbine lifetime, years", ECON)]:
    sym(key, s, VAR + "sprat-first-sale-price" if key == "pkg" else VAR + row.replace("_", "-"), "intensiveQuantity" if key in ("pkg", "pauc", "capex") else "adjustmentFactor", None, None,
        [b(col(ECON, row), scope="row of economic_inputs.csv", evidence=ds)], [row], lab + ".")
SYM["CFa"]["bindings"].append(b(PAR + "capacity_factor", "alternate", "production extension: capacity-weighted net CF of the contracted pipeline"))
sym("seps", "s_{\\varepsilon}", VAR + "eps2-share", "adjustmentFactor", "Dimensionless", "unit:UNITLESS",
    [b(VAR + "eps2-share", scope="ASSUMPTION eps2_share in PARAMETER_ASSUMPTIONS (0.01)")], ["eps2_share"], "Wind effect on fishing cost as a share of c_1.")
sym("MWj", "MW_j", "https://w3id.org/ogc/hosted/seadots/windfarm#powerMW", "extensiveQuantity", "Power", "unit:MegaW",
    [b(col(DS + "national-windfarm-areas", "power_mw"), "expansion", "projects of polish_offshore_wind_pipeline_windfarm_areas.geojson (common-windfarm-designated-area)", DS + "national")],
    ["power_mw"], "Capacity of national project j (common wind-farm model, owf:powerMW).")
sym("yj", "y_j", "https://w3id.org/ogc/hosted/seadots/windfarm#year", "timeCoefficient", "Time", None,
    [b(col(DS + "national-windfarm-areas", "year"), "expansion", "first-power or completion year", DS + "national")], ["year"], "First-power year of project j.")
# wind production
TS = DS + "turbine-specs"
WIND = DS + "open-meteo-wind"
for key, s, prop, kind, dim, unit, column, lab in [
        ("Pr", "P_r", "rated-power", "extensiveQuantity", "Power", "unit:MegaW", "rated_kw", "Rated power of the turbine"),
        ("vci", "v_{ci}", "cut-in-speed", "intensiveQuantity", "Velocity", None, "cut_in_ms", "Cut-in wind speed"),
        ("vr", "v_r", "rated-speed", "intensiveQuantity", "Velocity", None, "rated_speed_ms", "Rated wind speed"),
        ("vco", "v_{co}", "cut-out-speed", "intensiveQuantity", "Velocity", None, "cut_out_ms", "Cut-out wind speed"),
        ("A", "A", "swept-area", "featureOfInterest", "Area", None, "swept_area_m2", "Swept rotor area"),
        ("D", "D_i", "rotor-diameter", "featureOfInterest", "Length", "unit:M", "rotor_d_m", "Rotor diameter")]:
    sym(key, s, VAR + prop, kind, dim, unit, [b(col(TS, column), scope="turbine_specs.csv (datasheet)", evidence=TS)], [column], lab + ".")
sym("Pref", "P_{ref}", VAR + "iea15mw-power", "extensiveQuantity", "Power", None,
    [b(col(TS, "power_kw"), scope="iea15mw_reference_power_curve.csv", evidence=TS)], ["power_kw"], "IEA 15 MW reference power curve.")
sym("Cp", "C_{p,ref}", VAR + "iea15mw-cp", "adjustmentFactor", "Dimensionless", None,
    [b(col(TS, "cp"), scope="iea15mw_reference_power_curve.csv", evidence=TS)], ["cp"], "Power coefficient of the reference rotor.")
sym("Ct", "C_{t,i}", VAR + "iea15mw-ct", "adjustmentFactor", "Dimensionless", None,
    [b(col(TS, "ct"), scope="iea15mw_reference_power_curve.csv", evidence=TS)], ["ct"], "Thrust coefficient.")
sym("rho", "\\rho", VAR + "air-density", "intensiveQuantity", "Density", None, [b(VAR + "air-density", scope="constant 1.225 kg m-3")], ["rho"], "Air density.")
sym("v", "v", VAR + "wind-speed", "intensiveQuantity", "Velocity", None,
    [b(col(WIND, "counts_0_to_30ms"), scope="1 m/s bins at hub height", evidence=WIND)], ["v_b"], "Wind speed (bin centre).")
sym("hb", "h_b", VAR + "hours-in-bin", "timeCoefficient", "Time", unit="unit:HR",
    bindings=[b(col(WIND, "counts_0_to_30ms"), "primary", "ICON-EU 2023-2025 at hub height", WIND),
              b(col(WIND, "counts_0_to_30ms"), "alternate", "DMI HARMONIE-AROME 2025; ERA5 at 100 m", WIND)], aliases=["counts"],
    explanation="Hours in wind-speed bin b.")
sym("hsb", "h_{s,b}", VAR + "hours-in-sector-bin", "timeCoefficient", "Time", "unit:HR",
    [b(col(WIND, "counts_0_to_30ms"), scope="ICON-EU hub-height wind rose by direction sector", evidence=WIND)], ["rose counts"], "Hours in direction sector s and speed bin b.")
sym("P", "P(v_b)", VAR + "turbine-power", "extensiveQuantity", "Power", None, None, ["P"], "Power curve used (central estimate: midpoint curve).")
sym("Plow", "P_{low}", VAR + "power-curve-low", "extensiveQuantity", "Power", None, None, [], "Datasheet-anchored power curve.")
sym("Phigh", "P_{high}", VAR + "power-curve-high", "extensiveQuantity", "Power", None, None, [], "Rotor-physics power curve.")
sym("U", "U", VAR + "free-stream-speed", "intensiveQuantity", "Velocity", None, [b(col(WIND, "counts_0_to_30ms"), scope="bin centre, hub height", evidence=WIND)], ["U_b"], "Free-stream wind speed.")
sym("uj", "u_j", VAR + "waked-speed", "intensiveQuantity", "Velocity", None, None, ["u_{j,s,b}"], "Wind speed at turbine j after wakes.")
sym("xij", "x_{ij}", VAR + "downwind-distance", "featureOfInterest", "Length", "unit:M",
    [b(col(DS + "osm-turbines", "geometry"), scope="turbine positions (common-windfarm-turbine), projected per direction", evidence=DS + "osm-turbines")], ["x_ij"], "Downwind distance from turbine i to j.")
sym("Aov", "A_{ij}", VAR + "wake-overlap-area", "featureOfInterest", "Area", None, None, ["A_overlap"], "Overlap of wake i with rotor j.")
sym("rj", "r_j", VAR + "rotor-radius", "featureOfInterest", "Length", "unit:M", [b(col(TS, "rotor_d_m"), scope="D/2", evidence=TS)], [], "Rotor radius of turbine j.")
sym("k", "k", PAR + "wake_decay_k", "adjustmentFactor", "Dimensionless", "unit:UNITLESS", None, ["WAKE_K"], "Jensen wake decay constant.")
sym("G_ij", "G_{ij}", VAR + "wake-coupling", "adjustmentFactor", "Dimensionless", None, None, [], "Wake coupling of turbine i onto j.")
sym("a", "a_i", VAR + "induction-factor", "adjustmentFactor", "Dimensionless", None, None, [], "Axial induction of turbine i.")
sym("U1", "\\bar U(z_1)", VAR + "mean-wind-speed", "intensiveQuantity", "Velocity", None, [b(col(WIND, "mean_ms"), scope="lower height", evidence=WIND)], [], "Mean wind speed at height z_1.")
sym("U2", "\\bar U(z_2)", VAR + "mean-wind-speed", "intensiveQuantity", "Velocity", None, [b(col(WIND, "mean_ms"), scope="upper height", evidence=WIND)], [], "Mean wind speed at height z_2.")
sym("z1", "z_1", VAR + "height", "featureOfInterest", "Length", "unit:M", [b(col(WIND, "height_m"), evidence=WIND)], [], "Lower height.")
sym("z2", "z_2", VAR + "height", "featureOfInterest", "Length", "unit:M", [b(col(WIND, "height_m"), evidence=WIND)], [], "Upper height.")
sym("CFg", "CF_{gross}", SES + "grossCapacityFactor", "adjustmentFactor", "Dimensionless", "unit:UNITLESS", None, [], "Gross capacity factor.")
sym("etaw", "\\eta_{wake}", VAR + "wake-efficiency", "adjustmentFactor", "Dimensionless", "unit:UNITLESS", None, ["wake_eff"], "Wake efficiency of the farm.")
sym("etaav", "\\eta_{av}", PAR + "availability", "adjustmentFactor", "Dimensionless", "unit:UNITLESS", None, ["AVAILABILITY"], "Availability.")
sym("etael", "\\eta_{el}", PAR + "electrical_efficiency", "adjustmentFactor", "Dimensionless", "unit:UNITLESS", None, ["ELECTRICAL"], "Electrical efficiency.")
sym("CFn", "CF_{net,p}", SES + "netCapacityFactor", "adjustmentFactor", "Dimensionless", "unit:UNITLESS", None, [], "Net capacity factor of project p.")
sym("MWp", "MW_p", "https://w3id.org/ogc/hosted/seadots/windfarm#powerMW", "extensiveQuantity", "Power", "unit:MegaW",
    [b(col(DS + "national-windfarm-areas", "power_mw"), "expansion", "contracted projects (Baltic West excluded)", DS + "national")], ["power_mw"], "Capacity of project p.")
sym("CF", "CF", PAR + "capacity_factor", "adjustmentFactor", "Dimensionless", "unit:UNITLESS", None, [], "Capacity-weighted net CF of the contracted pipeline.")


# ------------------------------------------------------------------ equations
EQS = []


def eq(key, target, label, equation, symbols, *, stage, step=None, model="ses", fn=None, aggregation=None, explanation=None):
    """One record. ``symbols`` is a list of (registry key, role, operator[, overrides])."""
    EQS.append(dict(key=key, target=target, label=label, equation=equation, symbols=symbols, stage=stage, step=step,
                    model=model, fn=fn, aggregation=aggregation, explanation=explanation))


def agg(over, index, operator="Sum"):
    return {"type": "prop-rel:Aggregation", "operator": "prop-rel:" + operator, "aggregatesOver": over, "indexSymbol": index}


def ix(index, by, **kw):
    return {"indexed": True, "index": index, "indexedBy": by, **kw}


M = "ses_model.py#"
PR = "ses_production.py#"
PP = "ses_exercise_product.py#"

# --- calibration
eq("surplus-production-observed", SES + "surplusObserved", "Observed surplus production",
   "S_t = x_{t+1} - x_t + q_t",
   [("ssb", "input", "subtract"), ("ssb", "input", "sum", {"symbol": "x_{t+1}", "explanation": "ICES SSB in the following year."}), ("catch_obs", "input", "sum")],
   stage="Calibration", step="surplus-production-fit", fn=M + "fit_surplus_production")
for k in ("alpha", "beta"):
    eq(f"surplus-production-fit-{k}", PAR + k, "Intrinsic growth rate α" if k == "alpha" else "Density dependence β",
       "(\\alpha, \\beta) = \\arg\\min \\sum_{t \\ge 1974} \\left(S_t - \\alpha x_t + \\beta x_t^{2}\\right)^{2}",
       [("S", "input", "other", ix("t", ICES_YEAR)), ("ssb", "input", "other", ix("t", ICES_YEAR))],
       stage="Calibration", step="surplus-production-fit", fn=M + "fit_surplus_production",
       aggregation=agg(ICES_YEAR, "t", "OtherOperator"),
       explanation="Least-squares fit without intercept; α and β are estimated jointly, so the same equation defines both.")
eq("surplus-production-fitted", SES + "surplusFitted", "Fitted surplus production", "\\hat S_t = \\alpha x_t - \\beta x_t^{2}",
   [("alpha", "coefficient", "product"), ("ssb", "input", "product"), ("beta", "coefficient", "subtract")],
   stage="Calibration", step="surplus-production-fit", model="product", fn=PP + "build_tables")
eq("r-squared", SES + "rSquared", "R² of the growth fit", "R^{2} = 1 - \\frac{\\sum_t (S_t - \\hat S_t)^{2}}{\\sum_t (S_t - \\bar S)^{2}}",
   [("S", "input", "subtract", ix("t", ICES_YEAR)), ("Shat", "input", "subtract", ix("t", ICES_YEAR)),
    ("S", "normaliser", "subtract", {"symbol": "\\bar S", "explanation": "Mean observed surplus production."})],
   stage="Calibration", step="surplus-production-fit", fn=M + "fit_surplus_production", aggregation=agg(ICES_YEAR, "t"))
eq("carrying-capacity", SES + "carryingCapacity", "Carrying capacity K", "K = \\frac{\\alpha}{\\beta}",
   [("alpha", "input", "divide"), ("beta", "normaliser", "divide")], stage="Calibration", step="surplus-production-fit", fn=M + "fit_surplus_production")
eq("b-msy", SES + "bmsy", "Biomass at maximum sustainable yield", "B_{MSY} = \\frac{\\alpha}{2\\beta}",
   [("alpha", "input", "divide"), ("beta", "normaliser", "divide")], stage="Calibration", step="derived-parameters", fn=M + "fit_surplus_production")
eq("msy", SES + "msy", "Maximum sustainable yield", "MSY = \\frac{\\alpha^{2}}{4\\beta}",
   [("alpha", "input", "transform"), ("beta", "normaliser", "divide")], stage="Calibration", step="surplus-production-fit", fn=M + "fit_surplus_production")
eq("initial-biomass", PAR + "x0", "Initial fish biomass", "x_0 = 10^{-6}\\,SSB_{2025}",
   [("ssb", "input", "transform", {"symbol": "SSB_{2025}"})], stage="Calibration", step="derived-parameters", fn=M + "build_parameter_set")
eq("fish-price", PAR + "p", "Fish price in model units", "p = 1000\\,p_{kg}",
   [("pkg", "input", "product")], stage="Calibration", step="derived-parameters", fn=M + "build_parameter_set",
   explanation="EUR/kg × 1000 = EUR million per million tonnes.")
eq("fishing-cost-scale", PAR + "cof1", "Fishing cost scale", "c_1 = s_{cost}\\,\\frac{p\\,q_{2024}\\,x_{2024}}{q_{2024}^{c_2}}",
   [("scost", "coefficient", "product"), ("p", "input", "product"), ("catch_obs", "input", "product", {"symbol": "q_{2024}"}),
    ("ssb", "input", "product", {"symbol": "x_{2024}"}), ("c2", "coefficient", "transform")],
   stage="Calibration", step="derived-parameters", fn=M + "build_parameter_set",
   explanation="Calibrated so that fishing costs are the share s_cost of revenue at the 2024 stock and catch.")
eq("wind-cost-effect", PAR + "eps2", "Wind effect on fishing cost", "\\varepsilon_2 = s_{\\varepsilon}\\,c_1",
   [("seps", "coefficient", "product"), ("c1", "input", "product")], stage="Calibration", step="derived-parameters", fn=M + "build_parameter_set")
eq("passive-use-scale", PAR + "pu1", "Passive-use scale", "u_1 = \\frac{100}{(B_{MSY} + 1)^{u_2}}",
   [("Bmsy", "input", "transform"), ("u2", "coefficient", "transform")], stage="Calibration", step="derived-parameters", fn=M + "build_parameter_set",
   explanation="Scaled so that b_p = 100 EUR million per year at B_MSY without wind.")
eq("investment-cost", PAR + "Iwp", "Investment cost per GW", "p_I = \\frac{C_{B2}}{10^{-3} K_{B2}}",
   [("capex", "input", "divide"), ("cap", "normaliser", "divide")], stage="Calibration", step="derived-parameters", fn=M + "build_parameter_set")
eq("depreciation", PAR + "dl", "Depreciation rate", "\\delta = \\frac{1}{L}", [("life", "input", "divide")],
   stage="Calibration", step="derived-parameters", fn=M + "build_parameter_set")
eq("wind-revenue-assumed", PAR + "pe", "Wind revenue per GW and year", "p_e = 10^{-3}\\,p_{auc} \\cdot 8760 \\cdot CF",
   [("pauc", "input", "product"), ("CFa", "coefficient", "product")], stage="Calibration", step="wind-revenue", fn=M + "build_parameter_set",
   explanation="EUR/MWh × 8760 h × CF × 1000 MW/GW / 10^6 EUR/M EUR. The production extension uses the same formula with its modelled CF.")
eq("investment-path", PAR + "Iw_contracted", "Contracted investment path", "I_{w,t} = 10^{-3} \\sum_{j : y_j = t} MW_j",
   [("MWj", "input", "sum", ix("j", PROJECT)), ("yj", "other", "other", ix("j", PROJECT))],
   stage="Calibration", step="investment-path", fn=M + "investment_path", aggregation=agg(PROJECT, "j"),
   explanation="Sum over the national projects in the common wind-farm model whose first-power year is t; Baltic West is excluded from the contracted path.")

# --- SES model
eq("growth", MV + "G", "Fish growth with a wind effect", "G_t = (\\alpha - \\varepsilon_1 w_t)\\,x_t - \\beta x_t^{2}",
   [("alpha", "coefficient", "product"), ("eps1", "coefficient", "subtract"), ("w", "input", "product"), ("x", "input", "product"), ("beta", "coefficient", "subtract")],
   stage="SES model", step="growth", fn=M + "simulate")
eq("harvest-rule", MV + "q", "ICES-style harvest rule",
   "q_t = \\min\\left(\\frac{\\alpha - \\varepsilon_1 w_t}{2} \\min\\left(1, \\frac{x_t}{B_{trig}}\\right) x_t,\\ x_t + G_t\\right)",
   [("alpha", "coefficient", "product"), ("eps1", "coefficient", "subtract"), ("w", "input", "product"), ("x", "input", "product"),
    ("MSYBtrigger", "normaliser", "divide"), ("G", "input", "other")], stage="SES model", step="harvest-rule", fn=M + "ices_harvest_rule",
   explanation="Scenarios S0-S2. S3 requests the fixed 2024 catch instead (fixed_catch); simulate() caps any request at x_t + G_t.")
eq("stock-dynamics", MV + "x", "Stock dynamics", "x_{t+1} = \\max(x_t + G_t - q_t, 0)",
   [("x", "input", "sum"), ("G", "input", "sum"), ("q", "lossTerm", "subtract")], stage="SES model", step="stocks", fn=M + "simulate",
   explanation="Starts from x_0 (SSB 2025).")
eq("wind-dynamics", SES + "windCapacity", "Wind capacity dynamics", "w_{t+1} = w_t + I_{w,t} - \\delta w_t",
   [("w", "input", "sum"), ("Iw", "input", "sum"), ("delta", "lossTerm", "subtract")], stage="SES model", step="stocks", fn=M + "simulate",
   explanation="Starts from w_0 = 0; exponential depreciation (Excel's δ).")
eq("harvest-rate", SES + "harvestRate", "Harvest rate", "h_t = \\frac{q_t}{x_t}", [("q", "input", "divide"), ("x", "normaliser", "divide")],
   stage="SES model", step="harvest-rule", model="product", fn=PP + "trajectory_indicators")
eq("fishery-benefit", SES + "fisheryBenefit", "Fishery benefit", "b_{f,t} = p\\,q_t - (c_1 + \\varepsilon_2 w_t)\\frac{q_t^{c_2}}{x_t}",
   [("p", "coefficient", "product"), ("q", "input", "product"), ("c1", "coefficient", "subtract"), ("eps2", "coefficient", "product"),
    ("w", "input", "product"), ("c2", "coefficient", "transform"), ("x", "normaliser", "divide")], stage="SES model", step="fishery-benefit", fn=M + "simulate")
eq("wind-benefit", SES + "windBenefit", "Wind benefit", "b_{w,t} = p_e w_t - c_{e1} w_t^{c_{e2}} - p_I I_{w,t}",
   [("pe", "coefficient", "product"), ("w", "input", "product"), ("ce1", "coefficient", "subtract"), ("ce2", "coefficient", "transform"),
    ("pI", "coefficient", "subtract"), ("Iw", "input", "product")], stage="SES model", step="wind-benefit", fn=M + "simulate")
eq("passive-use", SES + "passiveUseBenefit", "Passive-use benefit", "b_{p,t} = u_1 (x_t + 1)^{u_2} (w_t + 1)^{u_3}",
   [("u1", "coefficient", "product"), ("x", "input", "transform"), ("u2", "coefficient", "transform"), ("w", "input", "transform"), ("u3", "coefficient", "transform")],
   stage="SES model", step="passive-use", fn=M + "simulate")
for key, target, label, bsym in [("pv-fishery", SES + "pvFishery", "Present value, fishery", "bf"), ("pv-public", SES + "pvPublic", "Present value, passive use", "bp")]:
    s = SYM[bsym]["symbol"]
    eq(key, target, label, f"{SYM[{'bf': 'PVf', 'bp': 'PVp'}[bsym]]['symbol']} = \\sum_{{t=0}}^{{25}} \\frac{{{s}}}{{(1 + r)^{{t+1}}}}",
       [(bsym, "input", "sum", ix("t", YEAR)), ("r", "normaliser", "divide")], stage="SES model", step="present-value", fn=M + "present_values",
       aggregation=agg(YEAR, "t"))
eq("pv-wind", SES + "pvWind", "Present value, wind (with terminal value)",
   "PV_w = \\sum_{t=0}^{25} \\frac{b_{w,t}}{(1 + r)^{t+1}} + \\frac{p_I w_{25} (1 - \\delta)}{(1 + r)^{26}}",
   [("bw", "input", "sum", ix("t", YEAR)), ("r", "normaliser", "divide"), ("pI", "coefficient", "product"),
    ("w", "input", "product", {"symbol": "w_{25}", "explanation": "Wind capacity in the last simulated year (2050)."}), ("delta", "lossTerm", "subtract")],
   stage="SES model", step="present-value", fn=M + "present_values", aggregation=agg(YEAR, "t"))
eq("pv-total", SES + "pvTotal", "Present value, total", "PV = PV_f + PV_w + PV_p",
   [("PVf", "input", "sum"), ("PVw", "input", "sum"), ("PVp", "input", "sum")], stage="SES model", step="present-value", fn=M + "present_values")

# --- indicators of the stored run
eq("biomass-ratio", SES + "biomassRatio", "Biomass relative to B_MSY", "R_{B,t} = \\frac{2\\beta\\,x_t}{\\alpha - \\varepsilon_1 w_t}",
   [("beta", "coefficient", "product"), ("x", "input", "product"), ("alpha", "normaliser", "divide"), ("eps1", "coefficient", "subtract"), ("w", "input", "product")],
   stage="Indicators", step="growth", model="product", fn=PP + "trajectory_indicators", explanation="x_t / B_MSY(w_t) with B_MSY(w) = (α − ε₁w)/2β.")
eq("harvest-ratio", SES + "harvestRatio", "Harvest rate relative to h_MSY", "R_{h,t} = \\frac{2\\,h}{\\alpha - \\varepsilon_1 w_t}",
   [("h", "input", "product"), ("alpha", "normaliser", "divide"), ("eps1", "coefficient", "subtract"), ("w", "input", "product")],
   stage="Indicators", step="harvest-rule", model="product", fn=PP + "trajectory_indicators", explanation="h_t / h_MSY(w_t) with h_MSY(w) = (α − ε₁w)/2; undefined once the stock has collapsed.")
eq("btrigger-ratio", SES + "btriggerRatio", "Biomass relative to MSY Btrigger", "R_{T,t} = \\frac{x_t}{B_{trig}}",
   [("x", "input", "divide"), ("MSYBtrigger", "normaliser", "divide")], stage="Indicators", step="harvest-rule", model="product", fn=PP + "trajectory_indicators")
eq("f-ratio", SES + "fRatio", "Fishing mortality relative to FMSY", "R_{F,y} = \\frac{F_y}{F_{MSY}}",
   [("F", "input", "divide"), ("FMSY", "normaliser", "divide")], stage="Indicators", step="surplus-production-fit", model="product", fn=PP + "build_tables")
for key, target, label, refk in [("years-below-blim", SES + "yearsBelowBlim", "Years below Blim", "Blim"),
                                 ("years-below-btrigger", SES + "yearsBelowBtrigger", "Years below MSY Btrigger", "MSYBtrigger")]:
    rs = SYM[refk]["symbol"]
    eq(key, target, label, f"N = \\sum_{{t=2025}}^{{2050}} \\mathbf{{1}}\\left[x_t < {rs}\\right]",
       [("x", "input", "other", ix("t", YEAR)), (refk, "normaliser", "other")], stage="Indicators", step="stocks", model="product",
       fn=PP + "scenario_summary", aggregation=agg(YEAR, "t"))
eq("years-in-green", SES + "yearsInGreen", "Years in the green Kobe zone",
   "N_{green} = \\sum_{t=2025}^{2050} \\mathbf{1}\\left[R_{B,t} \\ge 0.99 \\wedge R_{h,t} \\le 1.01\\right]",
   [("RB", "input", "other", ix("t", YEAR)), ("Rh", "input", "other", ix("t", YEAR))], stage="Indicators", step="stocks", model="product",
   fn=PP + "scenario_summary", aggregation=agg(YEAR, "t"), explanation="Green Kobe quadrant with a 1 % tolerance around the reference lines.")
eq("min-biomass-ratio", SES + "minBiomassRatio", "Lowest biomass relative to B_MSY", "R_{B,min} = \\min_{t} R_{B,t}",
   [("RB", "input", "other", ix("t", YEAR))], stage="Indicators", step="stocks", model="product", fn=PP + "scenario_summary",
   aggregation=agg(YEAR, "t", "OtherOperator"), explanation="Minimum over the simulated years.")
eq("cumulative-catch", SES + "cumulativeCatch", "Cumulative catch 2025-2050", "Q = \\sum_{t=2025}^{2050} q_t",
   [("q", "input", "sum", ix("t", YEAR))], stage="Indicators", step="harvest-rule", model="product", fn=PP + "scenario_summary", aggregation=agg(YEAR, "t"))
eq("pv-net-revenue-per-gw", SES + "pvNetRevenuePerGW", "Present value of one GW's net revenue", "V_{GW} = \\frac{p_e - c_{e1}}{r + \\delta}",
   [("pe", "input", "subtract"), ("ce1", "lossTerm", "subtract"), ("r", "normaliser", "divide"), ("delta", "normaliser", "divide")],
   stage="Indicators", step="wind-benefit", model="product", fn=PP + "build_tables", explanation="Compared with p_I: close to it means wind just breaks even.")
eq("sustainable-catch", SES + "sustainableCatch", "Sustainable catch", "q^{*} = \\max\\left(0, (\\alpha - \\varepsilon_1 w) x - \\beta x^{2}\\right)",
   [("alpha", "coefficient", "product"), ("eps1", "coefficient", "subtract"), ("w", "input", "product", {"symbol": "w"}),
    ("x", "input", "product", {"symbol": "x"}), ("beta", "coefficient", "subtract")], stage="Indicators", step="growth", fn=M + "sustainable_fishery_returns")
eq("sustainable-fishery-benefit", SES + "sustainableFisheryBenefit", "Sustainable fishery benefit",
   "b_f^{*} = p\\,q^{*} - (c_1 + \\varepsilon_2 w)\\frac{(q^{*})^{c_2}}{x}",
   [("p", "coefficient", "product"), ("q", "input", "product", {"symbol": "q^{*}", "fromProperty": SES + "sustainableCatch",
                                                                  "bindings": [b(SES + "sustainableCatch", scope="sustainable_fishery_returns table")]}),
    ("c1", "coefficient", "subtract"), ("eps2", "coefficient", "product"), ("w", "input", "product", {"symbol": "w"}),
    ("c2", "coefficient", "transform"), ("x", "normaliser", "divide", {"symbol": "x"})], stage="Indicators", step="fishery-benefit", fn=M + "sustainable_fishery_returns")
eq("wind-net-benefit-steady", SES + "windNetBenefitSteady", "Wind net benefit in steady state",
   "b_w^{*} = p_e w - c_{e1} w^{c_{e2}} - (\\delta + r)\\,p_I\\,w",
   [("pe", "coefficient", "product"), ("w", "input", "product", {"symbol": "w"}), ("ce1", "coefficient", "subtract"), ("ce2", "coefficient", "transform"),
    ("delta", "coefficient", "product"), ("r", "coefficient", "product"), ("pI", "coefficient", "product")], stage="Indicators", step="wind-benefit",
   fn=M + "wind_steady_state_returns")
eq("best-harvest-rate", SES + "bestHarvestRate", "Best constant harvest rate", "h^{*} = \\arg\\max_{h} PV(h)",
   [("h", "input", "other", ix("h", SES + "HarvestRateCandidate")), ("PV", "output", "other")], stage="Indicators", step="present-value", model="product",
   fn=PP + "build_tables", aggregation=agg(SES + "HarvestRateCandidate", "h", "OtherOperator"),
   explanation="Grid search over 23 constant harvest rates 0.05-0.6 with q_t = h x_t and the contracted wind path.")

# --- production extension
eq("datasheet-curve", VAR + "power-curve-low", "Datasheet-anchored power curve",
   "P_{low}(v) = P_r \\frac{P_{ref}(v')}{\\max P_{ref}},\\quad v' = v^{ref}_{ci} + (v - v_{ci}) \\frac{v^{ref}_r - v^{ref}_{ci}}{v_r - v_{ci}}",
   [("Pr", "coefficient", "product"), ("Pref", "input", "transform"), ("v", "input", "transform"), ("vci", "coefficient", "subtract"), ("vr", "normaliser", "divide")],
   stage="Wind production", step="datasheet-curve", model="production", fn=PR + "spec_anchored_curve",
   explanation="For v ≤ v_r; P_low = P_r between v_r and v_co, 0 outside cut-in and cut-out. v^ref are the reference turbine's speeds.")
eq("rotor-physics-curve", VAR + "power-curve-high", "Rotor-physics power curve",
   "P_{high}(v) = \\min\\left(C_{p,ref}(v)\\,\\tfrac12 \\rho A v^{3},\\ P_r\\right)",
   [("Cp", "coefficient", "product"), ("rho", "coefficient", "product"), ("A", "input", "product"), ("v", "input", "transform"), ("Pr", "other", "other")],
   stage="Wind production", step="rotor-physics-curve", model="production", fn=PR + "rotor_physics_curve")
eq("midpoint-curve", VAR + "turbine-power", "Midpoint power curve", "P(v) = \\tfrac12\\left(P_{low}(v) + P_{high}(v)\\right)",
   [("Plow", "input", "sum"), ("Phigh", "input", "sum")], stage="Wind production", step="midpoint-curve", model="production", fn=PR + "blend_curves")
eq("gross-cf", SES + "grossCapacityFactor", "Gross capacity factor", "CF_{gross} = \\frac{\\sum_b h_b P(v_b)}{P_r \\sum_b h_b}",
   [("hb", "input", "weightedSum", ix("b", BIN)), ("P", "input", "weightedSum", ix("b", BIN)), ("Pr", "normaliser", "divide")],
   stage="Wind production", step="gross-cf", model="production", fn=PR + "gross_capacity_factor", aggregation=agg(BIN, "b", "WeightedSum"))
eq("shear-exponent", VAR + "shear-exponent", "Wind shear exponent", "\\alpha_s = \\frac{\\ln(\\bar U(z_2) / \\bar U(z_1))}{\\ln(z_2 / z_1)}",
   [("U2", "input", "transform"), ("U1", "input", "transform"), ("z2", "input", "transform"), ("z1", "input", "transform")],
   stage="Wind production", step="shear", model="production", fn=PR + "shear_exponent", explanation="Diagnostic only.")
eq("wake-coupling", VAR + "wake-coupling", "Jensen wake coupling", "G_{ij} = \\left(\\frac{D_i}{D_i + 2k\\,x_{ij}}\\right)^{2} \\frac{A_{ij}}{\\pi r_j^{2}}",
   [("D", "input", "divide"), ("k", "coefficient", "product"), ("xij", "input", "product"), ("Aov", "input", "divide"), ("rj", "normaliser", "divide")],
   stage="Wind production", step="jensen-wake", model="production", fn=PR + "wake_energy")
eq("induction", VAR + "induction-factor", "Axial induction", "a_i = 1 - \\sqrt{1 - C_{t,i}(u_i)}", [("Ct", "input", "transform")],
   stage="Wind production", step="jensen-wake", model="production", fn=PR + "wake_energy")
eq("waked-speed", VAR + "waked-speed", "Wind speed after wakes", "u_j = U\\left(1 - \\sqrt{\\sum_i a_i^{2} G_{ij}^{2}}\\right)",
   [("U", "input", "product"), ("a", "lossTerm", "transform", ix("i", TURBINE)), ("G_ij", "lossTerm", "transform", ix("i", TURBINE))],
   stage="Wind production", step="jensen-wake", model="production", fn=PR + "wake_energy", aggregation=agg(TURBINE, "i"),
   explanation="Root-sum-square superposition over upwind turbines; 3 fixed-point iterations.")
eq("wake-efficiency", VAR + "wake-efficiency", "Wake efficiency", "\\eta_{wake} = \\frac{\\sum_{s,b} h_{s,b} \\sum_j P(u_j)}{\\sum_{s,b} h_{s,b} \\sum_j P(U)}",
   [("hsb", "input", "weightedSum", ix("s,b", SECTOR_BIN)), ("uj", "input", "transform", ix("j", TURBINE)), ("U", "normaliser", "transform"),
    ("P", "other", "transform", {"symbol": "P(u_j)"})],
   stage="Wind production", step="wake-efficiency", model="production", fn=PR + "wake_efficiencies", aggregation=agg(SECTOR_BIN, "s,b", "WeightedSum"))
eq("net-cf", SES + "netCapacityFactor", "Net capacity factor", "CF_{net} = CF_{gross}\\,\\eta_{wake}\\,\\eta_{av}\\,\\eta_{el}",
   [("CFg", "input", "product"), ("etaw", "lossTerm", "product"), ("etaav", "lossTerm", "product"), ("etael", "lossTerm", "product")],
   stage="Wind production", step="net-cf", model="production", fn=PR + "net_capacity_factor")
eq("contracted-cf", PAR + "capacity_factor", "Capacity factor of the contracted pipeline", "CF = \\frac{\\sum_p MW_p\\,CF_{net,p}}{\\sum_p MW_p}",
   [("MWp", "input", "weightedSum", ix("p", PROJECT)), ("CFn", "input", "weightedSum", ix("p", PROJECT))],
   stage="Wind production", step="contracted-cf", model="production", fn=PR + "capacity_weighted", aggregation=agg(PROJECT, "p", "WeightedSum"),
   explanation="Over the contracted projects (Baltic West excluded).")
eq("wind-revenue-modelled", SES + "windRevenuePerGW", "Wind revenue per GW with the modelled CF", "p_e = 10^{-3}\\,p_{auc} \\cdot 8760 \\cdot CF",
   [("pauc", "input", "product"), ("CF", "coefficient", "product")], stage="Wind production", step="wind-revenue", model="production", fn=PR + "ses_wind_value")


# ------------------------------------------------------------------ records
def _definitions():
    try:
        g = json.loads((DATA / "model_inputs.jsonld").read_text(encoding="utf-8"))["@graph"]
    except FileNotFoundError:
        return {}
    pre = {"ses:": SES}
    def full(i):
        for p, iri in pre.items():
            if i.startswith(p):
                return iri + i[len(p):]
        return i
    return {full(n["@id"]): n for n in g}


def record(e, defs=None):
    defs = defs or {}
    symbols = []
    for item in e["symbols"]:
        key, role, op = item[:3]
        over = item[3] if len(item) > 3 else {}
        s = {k: v for k, v in SYM[key].items() if v not in (None, [])}
        s.update(over)
        entry = {"symbol": s["symbol"]}
        if s.get("symbolAliases"):
            entry["symbolAliases"] = s["symbolAliases"]
        entry["fromProperty"] = s["fromProperty"]
        entry["variableKind"] = s["variableKind"]
        if s.get("dimensionKind"):
            entry["dimensionKind"] = s["dimensionKind"]
        entry["indexed"] = bool(s.get("indexed"))
        for k in ("index", "indexedBy"):
            if s.get(k):
                entry[k] = s[k]
        entry["equationRole"], entry["operator"] = role, op
        if s.get("unit"):                      # full IRIs: in the symbol table "unit" is a term, so unit: cannot be a prefix
            entry["unit"] = s["unit"].replace("unit:", "http://qudt.org/vocab/unit/").replace("ses:", SES)
        entry["bindings"] = s["bindings"]
        lab = defs.get(s["fromProperty"], {}).get("label")
        expl = s.get("explanation") or lab
        if expl:
            entry["explanation"] = expl
        symbols.append(entry)
    derived = list(dict.fromkeys(s["fromProperty"] for s in symbols))
    target = {"id": e["target"], "type": "prov:Entity", "name": defs.get(e["target"], {}).get("label") or e["label"],
              "mathExpression": e["equation"], "wasDerivedFrom": derived}
    if e["aggregation"]:
        target["aggregation"] = e["aggregation"]
    rec = {"id": REC + e["key"], "type": ["PropertyRelationship", "EquationPropertyRelationship"], "relationshipKind": "equation",
           "name": e["label"], "toProperty": e["target"], "equation": e["equation"], "targetDefinition": target, "symbols": symbols,
           "model": MODELS[e["model"]], "stage": e["stage"]}
    if e["step"]:
        rec["evidence"] = EQ + e["step"]
        rec["pipelineStep"] = EQ + e["step"]
    if e["fn"]:
        rec["implementedBy"] = "../../" + e["fn"]
    rec["explanation"] = e["explanation"] or f"Equation-level record for {e['label'].lower()}; symbols[] is the complete symbol table."
    return rec


def records():
    defs = _definitions()
    return [record(e, defs) for e in EQS]


def context():
    """The block's JSON-LD context, plus the terms this export adds (stage, pipelineStep, implementedBy, unit)."""
    ctx = json.loads((BLOCK / "context.jsonld").read_text(encoding="utf-8"))["@context"]
    ctx = {**ctx, "ses": SES, "stage": "urn:baltic-ses:vocab:pipelineStage",
           "pipelineStep": {"@id": "urn:baltic-ses:vocab:pipelineStep", "@type": "@id"},
           "implementedBy": "urn:baltic-ses:vocab:implementedBy", "@vocab": "https://w3id.org/ogc/hosted/seadots/prop-rel/"}
    ctx["symbols"] = {**ctx["symbols"], "@context": {**ctx["symbols"]["@context"], "unit": {"@id": "http://qudt.org/schema/qudt/unit", "@type": "@id"}}}
    return ctx


def check(recs):
    """The block's validation intent: schema-required fields, symbols literally in the equation, mathExpression equal to
    equation, lineage closure, aggregation for indexed terms. Returns a list of problems (empty when all pass)."""
    problems = []
    for r in recs:
        for k in ("toProperty", "equation", "symbols", "model"):
            if not r.get(k):
                problems.append(f"{r['id']}: missing {k}")
        t = r["targetDefinition"]
        if t["mathExpression"] != r["equation"]:
            problems.append(f"{r['id']}: mathExpression differs from equation")
        for s in r["symbols"]:
            if s["symbol"] not in r["equation"]:
                problems.append(f"{r['id']}: symbol {s['symbol']} not in the equation")
            if s["fromProperty"] not in t["wasDerivedFrom"]:
                problems.append(f"{r['id']}: {s['fromProperty']} not in wasDerivedFrom")
            if s.get("indexed") and not t.get("aggregation"):
                problems.append(f"{r['id']}: indexed {s['symbol']} without aggregation")
            if s.get("indexed") and not s.get("indexedBy"):
                problems.append(f"{r['id']}: indexed {s['symbol']} without indexedBy")
    ids = [r["id"] for r in recs]
    if len(ids) != len(set(ids)):
        problems.append("duplicate record ids")
    targets = {}
    for r in recs:
        if targets.setdefault(r["toProperty"], r["equation"]) != r["equation"]:
            problems.append(f"{r['toProperty']}: two different equations for one target")
    return problems


def build(out=OUT):
    """Write one JSON file per record and the JSON-LD collection; returns the records."""
    recs = records()
    problems = check(recs)
    if problems:
        raise ValueError("equation records do not meet the block's rules:\n  " + "\n  ".join(problems))
    out.mkdir(parents=True, exist_ok=True)
    for old in out.glob("*.json"):
        old.unlink()
    for r in recs:
        (out / f"{r['id'].rsplit(':', 1)[1]}.json").write_text(json.dumps(r, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    index = {"id": "urn:baltic-ses:equation-relationships", "type": "urn:baltic-ses:vocab:EquationSet",
             "name": "Equations of the Baltic SES pipeline (equation-property-relationship records)",
             "http://purl.org/dc/terms/conformsTo": {"@id": "bblocks://ogc.hosted.seadots.equation-property-relationship"},
             "http://www.w3.org/2000/01/rdf-schema#isDefinedBy": {"@id": "../model_inputs.jsonld"},
             "http://purl.org/dc/terms/hasPart": [{"@id": r["id"]} for r in recs]}
    # quantities that model_inputs.jsonld does not define get a labelled node here, so every IRI resolves in the collection
    defs = _definitions()
    seen = {r["toProperty"] for r in recs}
    extra = {}
    for r in recs:
        for s in r["symbols"]:
            if s["fromProperty"] not in defs and s["fromProperty"] not in seen and s["fromProperty"] not in extra:
                extra[s["fromProperty"]] = {"id": s["fromProperty"], "type": "prov:Entity",
                                            "name": s.get("explanation", s["symbol"]).rstrip("."),
                                            "http://www.w3.org/2004/02/skos/core#notation": s["symbol"]}
    coll = {"@context": context(), "@graph": [index] + recs + list(extra.values())}   # default graph, so SHACL and SPARQL see the records
    (out / "equations.jsonld").write_text(json.dumps(coll, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return recs


if __name__ == "__main__":
    recs = build()
    print(f"wrote {len(recs)} equation records to {OUT}")
