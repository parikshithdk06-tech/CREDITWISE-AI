#!/usr/bin/env python3
"""Reproduce validation of CREDITWISE's existing Altair exports; no model retraining.

Python 3.9+, standard library only. Raw labels are NOT validated lending outcomes.
This is offline validation and a supplemental prototype, not a production decision engine.
"""
import argparse
import csv
import hashlib
import html
import math
from collections import Counter, defaultdict
from pathlib import Path
from statistics import mean

MODELS = ("LR", "RF", "GBT")
FEATURES = (
    ("Person Income", "Person_Income", "Z_Income", 79947.495, 79869.258),
    ("Employee Experience", "Employee_Experience", "Z_Experience", 5.408, 6.077),
    ("Loan Amount", "Loan_Amount", "Z_LoanAmount", 9558.804, 6286.948),
    ("Loan percentage", "Loan_Percentage", "Z_LoanPercentage", .140, .087),
    ("Credit History", "Credit_History", "Z_CreditHistory", 5.872, 3.899),
    ("Credit Score", "Credit_Score", "Z_CreditScore", 632.872, 50.331),
)
RULES = (
    ("HIGH_LOAN_TO_INCOME", "Loan percentage", lambda x: x > .40),
    ("LOW_CREDIT_SCORE", "Credit Score", lambda x: x < 600),
    ("LIMITED_CREDIT_HISTORY", "Credit History", lambda x: x < 3),
    ("LIMITED_EMPLOYMENT_EXPERIENCE", "Employee Experience", lambda x: x < 1),
)
MODEL_COLUMNS = {"Application_ID", "Actual_Label", "Age", "Gender",
    "Model_Disagreement_PP", "Prediction_Disagreement", "GBT_Max_Confidence",
    "Label_Mapping_Status"} | {f[0] for f in FEATURES} | {
    f"{m}_{s}" for m in MODELS for s in ("Score_False", "Score_True", "Prediction")}
GOV_COLUMNS = {"Application_ID", "Numerical_Distance", "OOD_Status",
    "Decision_Support_Status", "Model_Disagreement_Pct", "Disagreement_Status",
    "Final_Decision_Support_Status"} | {f[j] for f in FEATURES for j in (1, 2)}


def num(v):
    result = float(v)
    if not math.isfinite(result):
        raise ValueError("Non-finite number")
    return result


def raw_bool(v):
    token = str(v).strip().lower()
    if token not in {"true", "false", "0", "1"}:
        raise ValueError(f"Invalid raw Boolean/class: {v!r}")
    return token in {"true", "1"}


def check_id_rows(rows):
    indexed = {}
    for row in rows:
        key = row["Application_ID"]
        if not key or key != key.strip() or key in indexed:
            raise ValueError(f"Blank, malformed or duplicate Application_ID: {key!r}")
        indexed[key] = row
    return indexed


def read_csv(path, delimiter, required):
    with path.open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f, delimiter=delimiter)
        if not reader.fieldnames or len(set(reader.fieldnames)) != len(reader.fieldnames):
            raise ValueError(f"Missing or duplicate header: {path}")
        if not required.issubset(reader.fieldnames):
            raise ValueError(f"Missing headers in {path}: {required-set(reader.fieldnames)}")
        rows = []
        for row in reader:
            if None in row or any(row.get(c) is None for c in required):
                raise ValueError(f"Malformed row in {path} near line {reader.line_num}")
            rows.append(row)
    return check_id_rows(rows)


def verify_join(m, g):
    if not m or set(m) != set(g):
        raise ValueError(f"Join failure: {len(set(m)-set(g))} model-only, {len(set(g)-set(m))} governance-only")


def model_values(m):
    pairs = [(num(m[f"{t}_Score_False"]), num(m[f"{t}_Score_True"])) for t in MODELS]
    for a, b in pairs:
        if not (0 <= a <= 1 and 0 <= b <= 1 and abs(a+b-1) <= 1e-8):
            raise ValueError("Invalid raw confidence pair")
    scores = [a for a, _ in pairs]
    spread = 100 * (max(scores) - min(scores))
    disagreement = len({raw_bool(m[f"{t}_Prediction"]) for t in MODELS}) > 1
    return spread, disagreement, max(pairs[-1])


def ood_status(distance):
    if distance > 5.721:
        return "POTENTIAL_OOD"
    if distance > 3.896:
        return "ELEVATED_UNUSUALNESS"
    return "IN_DISTRIBUTION"


def disagreement_status(spread):
    if spread >= 20:
        return "HIGH_DISAGREEMENT"
    if spread >= 10:
        return "MODERATE_DISAGREEMENT"
    return "LOW_DISAGREEMENT"


def base_route(ood, disagreement):
    if ood == "POTENTIAL_OOD":
        return "ABSTAIN_HIGH_OOD"
    if ood == "ELEVATED_UNUSUALNESS":
        return "MANUAL_REVIEW"
    if disagreement == "HIGH_DISAGREEMENT":
        return "MANUAL_REVIEW_HIGH_DISAGREEMENT"
    return "ELIGIBLE_FOR_NORMAL_EVALUATION"


def prototype_route(distance, spread, max_conf, cutoff):
    """Supplemental review routing; not a replacement for existing Altair output."""
    if any(x is None or not math.isfinite(x) for x in (distance, spread, max_conf)):
        return "MANUAL_REVIEW_MISSING_OR_INVALID_INPUT"
    if distance < 0 or not (0 <= spread <= 100 and .5 <= max_conf <= 1):
        return "MANUAL_REVIEW_MISSING_OR_INVALID_INPUT"
    route = base_route(ood_status(distance), disagreement_status(spread))
    if route != "ELIGIBLE_FOR_NORMAL_EVALUATION":
        return route
    if max_conf <= cutoff:
        return "MANUAL_REVIEW_LOW_CONFIDENCE_PROTOTYPE"
    # Normal eligibility never implies approval; class labels are unverified.
    return "MANUAL_REVIEW_UNVERIFIED_LABEL"


def reason_codes(row):
    return [code for code, feature, test in RULES if test(num(row[feature]))]


def nearest_rank(values, p):
    return sorted(values)[max(0, math.ceil(len(values)*p)-1)]


def age_group(v):
    age = num(v)
    if age < 18:
        return "Under 18"
    if age <= 25:
        return "18–25"
    if age <= 35:
        return "26–35"
    if age <= 50:
        return "36–50"
    return ">50"


def pct(n, d):
    return f"{100*n/d:.2f}%" if d else "N/A"


def self_tests(cutoff):
    fixtures = [
        ("normal", 2.0, 4, .95, "MANUAL_REVIEW_UNVERIFIED_LABEL"),
        ("potential OOD", 6.0, 5, .95, "ABSTAIN_HIGH_OOD"),
        ("elevated", 4.5, 3, .95, "MANUAL_REVIEW"),
        ("low confidence", 2.0, 2, .5, "MANUAL_REVIEW_LOW_CONFIDENCE_PROTOTYPE"),
        ("high disagreement", 2.0, 20, .95, "MANUAL_REVIEW_HIGH_DISAGREEMENT"),
        ("missing input", None, 2, .9, "MANUAL_REVIEW_MISSING_OR_INVALID_INPUT"),
        ("nonfinite input", 2, float("nan"), .9, "MANUAL_REVIEW_MISSING_OR_INVALID_INPUT"),
        ("combined OOD/high disagreement/low confidence", 6, 90, .5, "ABSTAIN_HIGH_OOD"),
        ("OOD threshold inclusive", 3.896, 5, .95, "MANUAL_REVIEW_UNVERIFIED_LABEL"),
        ("potential OOD boundary", 5.721, 20, .95, "MANUAL_REVIEW"),
        ("spread 10 pp", 2, 10, .95, "MANUAL_REVIEW_UNVERIFIED_LABEL"),
        ("invalid score", 2, 5, 1.01, "MANUAL_REVIEW_MISSING_OR_INVALID_INPUT"),
    ]
    # A hypothetical .60 cutoff isolates boundary behavior from observed quantile.
    out = []
    for name, d, s, c, expected in fixtures:
        actual = prototype_route(d, s, c, .60)
        assert actual == expected, (name, actual, expected)
        out.append((name, expected, actual))
    assert prototype_route(2, 2, cutoff, cutoff) == "MANUAL_REVIEW_LOW_CONFIDENCE_PROTOTYPE"
    for name, rows in (("duplicate ID", [{"Application_ID":"a"}, {"Application_ID":"a"}]),
                       ("blank ID", [{"Application_ID":""}])):
        try:
            check_id_rows(rows)
        except ValueError:
            out.append((name, "reject", "reject"))
        else:
            raise AssertionError(name)
    assert disagreement_status(9.999) == "LOW_DISAGREEMENT"
    assert disagreement_status(10) == "MODERATE_DISAGREEMENT"
    assert disagreement_status(20) == "HIGH_DISAGREEMENT"
    # Exercise the same join guard used by the canonical audit.
    try:
        verify_join({"a":1}, {"b":1})
    except ValueError:
        out.append(("unmatched ID", "detect unmatched", "detect unmatched"))
    else:
        raise AssertionError("Join accepted mismatched IDs")
    invalid = {f"{t}_{s}": v for t in MODELS for s,v in (("Score_False", .5), ("Score_True", .5), ("Prediction", "False"))}
    invalid["LR_Score_True"] = 1.1
    try:
        model_values(invalid)
    except ValueError:
        out.append(("malformed probability pair", "reject", "reject"))
    else:
        raise AssertionError("Invalid raw scores accepted")
    return out


def chart_svg(statuses, rules, n):
    # Render an editable vector chart from actual counts, no external libraries.
    groups = [
        ("Imported governance routes", [
            ("Normal evaluation eligibility", statuses["ELIGIBLE_FOR_NORMAL_EVALUATION"]),
            ("High disagreement review", statuses["MANUAL_REVIEW_HIGH_DISAGREEMENT"]),
            ("Elevated OOD review", statuses["MANUAL_REVIEW"]),
            ("Potential OOD abstention", statuses["ABSTAIN_HIGH_OOD"])]),
        ("Rule indicators (not model attribution)", [(k.replace("_", " ").title(), rules[k]) for k, _, _ in RULES])
    ]
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="590" viewBox="0 0 1000 590">',
             '<rect width="1000" height="590" fill="#fff"/>',
             '<g font-family="Arial, sans-serif" fill="#14233c">',
             f'<text x="32" y="36" font-size="23" font-weight="bold">CREDITWISE AI — validation evidence (n={n:,})</text>']
    for idx, (title, pairs) in enumerate(groups):
        top = 70 + idx*235
        parts.append(f'<text x="32" y="{top}" font-size="18" font-weight="bold">{html.escape(title)}</text>')
        for j, (label, count) in enumerate(pairs):
            y = top + 28 + j*42
            width = 525*count/n
            color = ("#6542b6" if "abstention" in label else "#245b83") if idx == 0 else "#297d77"
            parts.extend([f'<text x="32" y="{y+18}" font-size="14">{html.escape(label)}</text>',
                          f'<rect x="330" y="{y}" width="{width:.2f}" height="23" rx="3" fill="{color}"/>',
                          f'<text x="{340+width:.2f}" y="{y+18}" font-size="14">{count:,} ({100*count/n:.1f}%)</text>'])
    parts.extend(['<text x="32" y="563" font-size="13" fill="#4b5563">Offline validation sample; rule indicators may overlap. No causal or lending-approval claims.</text>', '</g></svg>'])
    return "\n".join(parts)


def audit(model_path, gov_path, output):
    m = read_csv(model_path, ",", MODEL_COLUMNS)
    g = read_csv(gov_path, ";", GOV_COLUMNS)
    verify_join(m, g)
    errs = Counter()
    stats, statuses, oods, disag, rule_counts, labels = (Counter() for _ in range(6))
    max_conf = []
    max_z_diff = 0.0
    num_features = defaultdict(list)
    fair = defaultdict(Counter)
    distances = {}
    for key, row in m.items():
        rg = g[key]
        spread, pred_disagreement, confidence = model_values(row)
        max_conf.append(confidence)
        label = raw_bool(row["Actual_Label"])
        raw_pred = raw_bool(row["GBT_Prediction"])
        for group in (("Gender", row["Gender"] or "Unknown"), ("Age", age_group(row["Age"]))):
            v = fair[group]
            v["n"] += 1; v["true_pred"] += raw_pred; v["actual_true"] += label
            v["tp"] += label and raw_pred; v["fp"] += not label and raw_pred
            v["abstain"] += rg["Final_Decision_Support_Status"] == "ABSTAIN_HIGH_OOD"
        labels[row["Label_Mapping_Status"]] += 1
        if abs(spread-num(row["Model_Disagreement_PP"])) > 1e-7: errs["model spread"] += 1
        if abs(spread-num(rg["Model_Disagreement_Pct"])) > 1e-7: errs["governance spread"] += 1
        if pred_disagreement != raw_bool(row["Prediction_Disagreement"]): errs["prediction disagreement Boolean"] += 1
        if abs(confidence-num(row["GBT_Max_Confidence"])) > 1e-8: errs["GBT confidence"] += 1
        stats["class mismatch"] += pred_disagreement
        zs = []
        for a,b,z,mu,sd in FEATURES:
            x = num(row[a]); num_features[a].append(x)
            if abs(x-num(rg[b])) > 1e-8: errs["financial feature join"] += 1
            zz = num(rg[z]); zs.append(zz)
            max_z_diff = max(max_z_diff, abs((x-mu)/sd-zz))
        d = math.sqrt(sum(z*z for z in zs))
        distances[key] = d
        os = ood_status(d); ds = disagreement_status(spread)
        route = base_route(os, ds)
        if abs(d-num(rg["Numerical_Distance"])) > 1e-8: errs["distance"] += 1
        if os != rg["OOD_Status"]: errs["OOD status"] += 1
        if ds != rg["Disagreement_Status"]: errs["disagreement status"] += 1
        if route != rg["Final_Decision_Support_Status"]: errs["final route"] += 1
        if base_route(os, "LOW_DISAGREEMENT") != rg["Decision_Support_Status"]: errs["OOD-only route"] += 1
        statuses[rg["Final_Decision_Support_Status"]] += 1
        oods[rg["OOD_Status"]] += 1
        disag[rg["Disagreement_Status"]] += 1
        c = reason_codes(row); rule_counts.update(c); stats["any rule"] += bool(c)
    n = len(m)
    cutoff = nearest_rank(max_conf, .10)
    low = sum(x <= cutoff for x in max_conf)
    routes = Counter(prototype_route(distances[k], model_values(r)[0], model_values(r)[2], cutoff) for k,r in m.items())
    fixtures = self_tests(cutoff)
    lines = ["# CREDITWISE AI — offline governance verification",
             "", "Executed on the canonical validation exports. This report does not replace the Altair pipeline, train a model, or validate real lending semantics.",
             "", f"- Records: {n:,} in each input, {n:,} unique matching IDs, 0 blank/duplicate/unmatched IDs.",
             f"- Raw label-mapping statuses: {dict(labels)}. These are original class labels; never interpret them as verified approvals/rejections.",
             f"- Input SHA-256 (model): `{hashlib.sha256(model_path.read_bytes()).hexdigest()}`.",
             f"- Input SHA-256 (governance): `{hashlib.sha256(gov_path.read_bytes()).hexdigest()}`.",
             "", "## Independent consistency checks", "",
             f"- Confidences: all six finite and within [0,1], each same-model pair sums to 1 within 1e-8.",
             f"- Cross-file numerical features, exported Euclidean distance, same-class score spread, raw class disagreement, GBT max confidence, OOD/disagreement/final route: {'PASS' if not errs else 'MISMATCHES: '+str(dict(errs))}.",
             f"- Class prediction disagreement: {stats['class mismatch']:,} (distinct from high score spread).",
             f"- Maximum absolute difference between exported z-scores and z-scores recomputed from the published rounded reference statistics: {max_z_diff:.8g}. This check does not independently establish reference training statistics or calibration.",
             "- OOD thresholds (3.896 and 5.721) and high disagreement ≥20 pp / moderate ≥10 pp are the existing prototype cutoffs. No validation against an independent OOD-labelled test set is claimed.",
             "", "## Imported outcome distribution", "", "| Final decision-support status | Count | Share |", "|---|---:|---:|"]
    lines += [f"| {k} | {v:,} | {pct(v,n)} |" for k,v in sorted(statuses.items())]
    lines += ["", "| OOD status | Count | Share |", "|---|---:|---:|"]
    lines += [f"| {k} | {v:,} | {pct(v,n)} |" for k,v in sorted(oods.items())]
    lines += ["", "| Disagreement status | Count | Share |", "|---|---:|---:|"]
    lines += [f"| {k} | {v:,} | {pct(v,n)} |" for k,v in sorted(disag.items())]
    lines += ["", "## Supplemental uncertainty prototype (not imported)", "",
              f"GBT raw maximum confidence ≤ validation empirical 10th percentile ({cutoff:.8f}, nearest-rank rule): {low:,}/{n:,} ({pct(low,n)}).",
              "This is a descriptive same-validation-sample cutoff, not a calibrated error-risk threshold or independent validation. Existing OOD and disagreement routes take precedence. No normal case automatically approves or rejects; unverified labels remain manual review.",
              "", "| Supplemental review route | Count |", "|---|---:|"]
    lines += [f"| {k} | {v:,} |" for k,v in sorted(routes.items())]
    lines += ["", "## Rule-based indicators (not SHAP / not model contributions)", "", "| Rule | Triggered | Share |", "|---|---:|---:|"]
    lines += [f"| {k} | {rule_counts[k]:,} | {pct(rule_counts[k],n)} |" for k,_,_ in RULES]
    lines += [f"\nAt least one indicator: {stats['any rule']:,} ({pct(stats['any rule'],n)}). Indicators may overlap. See reason_codes.md for exact rules. They describe input characteristics, not why a model predicted its class. No protected attributes used in rule or routing logic.",
              "", "| Example ID | Rule indicators | Existing route |", "|---|---|---|"]
    for k in ("61","6","13","44221","42640","576"):
        if k in m:
            lines.append(f"| {k} | {', '.join(reason_codes(m[k])) or 'None triggered'} | {g[k]['Final_Decision_Support_Status']} |")
    lines += ["", "![Actual validation route and indicator counts](governance_validation_chart.svg)",
              "", "## Descriptive subgroup reliability (raw True class, GBT)", "",
              "Age and gender are audit-only. TPR/FPR compare raw predicted True against raw Actual_Label True, not validated approval or repayment outcomes. Small groups and historical bias limit interpretation; no legal/fairness certification.",
              "", "| Group | n | Raw True prediction rate | Raw True TPR | Raw True FPR | OOD abstention |", "|---|---:|---:|---:|---:|---:|"]
    for (kind,group),v in sorted(fair.items()):
        lines.append(f"| {kind}: {group} | {v['n']:,} | {pct(v['true_pred'],v['n'])} | {pct(v['tp'],v['actual_true'])} | {pct(v['fp'],v['n']-v['actual_true'])} | {pct(v['abstain'],v['n'])} |")
    lines += ["", "The above-50 subgroup is small and has a much higher abstention share in this particular validation batch; investigate proxy effects, feature distribution and data quality. Do not use age/gender to determine an individual review route.", "", "## Monitoring: training reference versus actual validation mean", "",
              "Reference means are reported (rounded) in uncertainity_ood.md; validation means are independently calculated from export. This is not live drift.",
              "", "| Feature | Reference mean | Actual validation mean | Relative shift |", "|---|---:|---:|---:|"]
    for a,b,z,mu,sd in FEATURES:
        v = mean(num_features[a])
        lines.append(f"| {a} | {mu:.6g} | {v:.6g} | {(v-mu)/mu*100:+.2f}% |")
    lines += ["", "The Loan Amount mean shift is +0.93% against the rounded reference, correcting the unverified 0.00% previously reported in monitoring.md; the source file is retained unchanged.", "", "## Executed synthetic tests", "", "Boundary and precedence tests use a fixed illustrative .60 cutoff, separate from the descriptive sample-derived threshold.", "",
              "| Fixture | Expected | Actual | Result |", "|---|---|---|---|"]
    lines += [f"| {k} | {e} | {a} | PASS |" for k,e,a in fixtures]
    lines += ["", "## Limitations and handoff", "",
              "- Existing model pipeline and native Mendix app are separate; this validates exported data, not the server-side microflow or new applicants.",
              "- No SHAP/feature attribution because the trained model object and matching preprocessing were not executed here; rule indicators are justified transparent substitutes only.",
              "- No new canonical CSV or live automation; existing score values, labels, governance statuses, and officer decisions are untouched. No actual counterfactual rescoring.",
              "- Source label semantics unresolved. Do not use these prototype outputs for lending. Preserve manual review, senior referral and audit.",
              "- Run with Python 3.9+ (standard library only), see script command below.", "",
              "```bash", "python 03_Decision_Engine/validate_governance.py --models 05_Exports/model_predictions.csv --governance 01_Dataset/CREDITWISE_Final_Decision_Intelligence.csv --out 03_Decision_Engine", "```", ""]
    output.mkdir(parents=True,exist_ok=True)
    (output/"GOVERNANCE_VALIDATION_REPORT.md").write_text("\n".join(lines),encoding="utf-8")
    (output/"governance_validation_chart.svg").write_text(chart_svg(statuses,rule_counts,n),encoding="utf-8")
    print(f"Matched {n:,}; check mismatches: {dict(errs)}; synthetic tests: {len(fixtures)} passed; cutoff {cutoff:.8f}; flagged {low}")
    if errs:
        raise SystemExit("Canonical export consistency mismatches: inspect report before use")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--models", required=True, type=Path)
    ap.add_argument("--governance", required=True, type=Path)
    ap.add_argument("--out", required=True, type=Path)
    a = ap.parse_args()
    audit(a.models,a.governance,a.out)


if __name__ == "__main__":
    main()
