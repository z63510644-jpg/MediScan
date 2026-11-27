"""
MediNova - Demo analysis engine

Educational software demonstration only. This is not a medical diagnosis,
and the example rules must not be used for real clinical decisions.
"""

from typing import Any, Dict, List

from medical_rules import get_specialty_rules, flag_lab_value, SPECIALTY_LABELS


DEMO_RECOMMENDATIONS = [
    "Review the result with a qualified healthcare professional.",
    "Use the reference interval provided by the laboratory that performed the test.",
    "Do not make medication or treatment changes based on this demo output.",
]


def analyze_lab_values(specialty: str, lab_values: Dict[str, Any]) -> Dict[str, Any]:
    """Analyze supplied lab values against illustrative demo intervals."""
    rules = get_specialty_rules(specialty)
    findings: List[Dict[str, Any]] = []

    for test_name, raw_value in lab_values.items():
        if raw_value is None or raw_value == "":
            continue
        try:
            numeric_value = float(raw_value)
        except (TypeError, ValueError):
            continue

        if test_name not in rules:
            findings.append(flag_lab_value(test_name, numeric_value, specialty))
            continue

        findings.append(flag_lab_value(test_name, numeric_value, specialty))

    flagged = [
        item for item in findings
        if item["status"] in ("below_demo_range", "above_demo_range")
    ]

    if not findings:
        title = "No lab values entered"
        summary = "Enter at least one supported lab value to run the demo analysis."
    elif flagged:
        title = "Values outside illustrative ranges"
        summary = (
            f"{len(flagged)} of {len(findings)} entered value(s) are outside "
            "the illustrative demo intervals."
        )
    else:
        title = "Values within illustrative ranges"
        summary = (
            "All supported entered values are within the illustrative demo intervals. "
            "This does not establish that a person is healthy."
        )

    return {
        "specialty": specialty,
        "specialty_label": SPECIALTY_LABELS.get(specialty, specialty),
        "result_title": title,
        "result_summary": summary,
        "findings": findings,
        "flagged_findings": flagged,
        "recommendations": DEMO_RECOMMENDATIONS.copy(),
        "is_demo": True,
    }


def run_analysis(data: Dict[str, Any]) -> Dict[str, Any]:
    """Run the demo analysis from the app's submitted form data."""
    specialty = str(data.get("specialty", "")).strip()
    lab_values = data.get("lab_values") or {}

    if not isinstance(lab_values, dict):
        lab_values = {}

    result = analyze_lab_values(specialty, lab_values)
    result["patient_name"] = str(data.get("patient_name", "")).strip()
    result["age"] = data.get("age")
    result["symptoms"] = data.get("symptoms") or []
    result["medical_history"] = data.get("medical_history") or ""
    return result
