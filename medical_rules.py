"""
MediNova - Demo laboratory reference rules

These example ranges are for software demonstration only. They are not clinical
reference intervals and must not be used to interpret real patient results.
Reference ranges vary by laboratory, age, sex, pregnancy status, and context.
"""

# Demo-only reference intervals: (low, high, unit)
# Values are illustrative placeholders for the application demo.
LAB_RULES = {
    "blood": {
        "hemoglobin": {"low": 12.0, "high": 16.0, "unit": "g/dL"},
        "wbc": {"low": 4.0, "high": 11.0, "unit": "10^9/L"},
        "platelets": {"low": 150.0, "high": 400.0, "unit": "10^9/L"},
    },
    "diabetes": {
        "glucose": {"low": 70.0, "high": 99.0, "unit": "mg/dL"},
        "hba1c": {"low": 4.0, "high": 5.6, "unit": "%"},
    },
    "kidney": {
        "creatinine": {"low": 0.6, "high": 1.3, "unit": "mg/dL"},
        "urea": {"low": 7.0, "high": 20.0, "unit": "mg/dL"},
    },
    "liver": {
        "alt": {"low": 7.0, "high": 56.0, "unit": "U/L"},
        "ast": {"low": 10.0, "high": 40.0, "unit": "U/L"},
        "bilirubin": {"low": 0.1, "high": 1.2, "unit": "mg/dL"},
    },
    "thyroid": {
        "tsh": {"low": 0.4, "high": 4.0, "unit": "mIU/L"},
        "t4_free": {"low": 0.8, "high": 1.8, "unit": "ng/dL"},
    },
    "nutrition": {
        "vitamin_d": {"low": 20.0, "high": 50.0, "unit": "ng/mL"},
        "vitamin_b12": {"low": 200.0, "high": 900.0, "unit": "pg/mL"},
    },
}

SPECIALTY_LABELS = {
    "blood": "Blood Disorders",
    "diabetes": "Diabetes & Endocrine",
    "kidney": "Kidney Disorders",
    "liver": "Liver Disorders",
    "thyroid": "Thyroid Disorders",
    "nutrition": "Vitamins & Nutrition",
}


def get_specialty_rules(specialty: str) -> dict:
    """Return the demo lab rules for a specialty, or an empty dict."""
    return LAB_RULES.get(specialty, {})


def flag_lab_value(test_name: str, value: float, specialty: str) -> dict:
    """
    Compare one value with its illustrative demo interval.
    Returns a neutral status label and the interval metadata.
    """
    rules = get_specialty_rules(specialty)
    rule = rules.get(test_name)

    if rule is None:
        return {
            "test": test_name,
            "value": value,
            "unit": "",
            "status": "unknown_test",
            "message": "No demo interval is configured for this test.",
        }

    if value < rule["low"]:
        status = "below_demo_range"
        message = "Value is below the illustrative demo interval."
    elif value > rule["high"]:
        status = "above_demo_range"
        message = "Value is above the illustrative demo interval."
    else:
        status = "within_demo_range"
        message = "Value is within the illustrative demo interval."

    return {
        "test": test_name,
        "value": value,
        "unit": rule["unit"],
        "low": rule["low"],
        "high": rule["high"],
        "status": status,
        "message": message,
    }
