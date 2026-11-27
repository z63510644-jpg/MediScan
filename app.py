import streamlit as st
from datetime import datetime

st.set_page_config(page_title="MediNova | Medical Data Insights", page_icon="🩺", layout="wide", initial_sidebar_state="collapsed")

# Preserve the original MediNova palette and UI styling.
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Cairo:wght@400;500;600;700;800&family=Inter:wght@400;500;600;700;800&display=swap');
:root{--green:#153D36;--green2:#236B58;--mint:#DCEFE7;--bg:#F5F7F5;--text:#253630;--muted:#718079;--border:#E2E9E4;--red:#C74756;--yellow:#FFF5D9}
html,body,[class*="css"]{font-family:'Inter','Cairo',sans-serif}
.stApp{background:var(--bg);color:var(--text)}
header[data-testid="stHeader"]{background:transparent}
[data-testid="stSidebar"]{display:none}
.block-container{padding-top:1.3rem;padding-bottom:3rem;max-width:1200px}
h1,h2,h3{color:var(--green)!important;font-weight:750!important}
h1{font-size:2.2rem!important} h2{font-size:1.55rem!important} h3{font-size:1.2rem!important}
div[data-testid="stForm"]{background:white;padding:1.4rem;border:1px solid var(--border);border-radius:20px}
div[data-testid="stMetric"]{background:white;padding:1.1rem;border:1px solid var(--border);border-radius:16px}
div[data-testid="stMetric"] label{color:var(--muted)!important}
div[data-testid="stMetric"] [data-testid="stMetricValue"]{color:var(--green)!important;font-weight:750}
.stTextInput input,.stNumberInput input,.stSelectbox div,.stMultiSelect div,.stTextArea textarea{border-radius:12px!important}
.stButton button,.stFormSubmitButton button{background:var(--green)!important;color:white!important;border:none!important;border-radius:12px!important;padding:.65rem 1.2rem!important;font-weight:650!important;min-height:45px}
.stButton button:hover,.stFormSubmitButton button:hover{background:var(--green2)!important}
div[role="radiogroup"]{background:white;border:1px solid var(--border);border-radius:15px;padding:.5rem}
hr{border-color:var(--border)!important}
[data-testid="stAlert"]{border-radius:14px}
@media(max-width:700px){.block-container{padding-left:.8rem;padding-right:.8rem}h1{font-size:1.7rem!important}h2{font-size:1.35rem!important}}
</style>
""", unsafe_allow_html=True)

if "page" not in st.session_state: st.session_state.page = "New Analysis"
if "patient_data" not in st.session_state: st.session_state.patient_data = None
if "analysis" not in st.session_state: st.session_state.analysis = None


# Arabic subtitles are intentionally small and placed directly beneath English labels.
AR_TRANSLATIONS = {
    "Blood Disorders":"أمراض الدم", "Diabetes":"مرض السكري", "Kidney Disorders":"أمراض الكلى", "Thyroid Disorders":"أمراض الغدة الدرقية",
    "Hemoglobin":"الهيموجلوبين", "MCV":"متوسط حجم كريات الدم الحمراء", "MCH":"متوسط هيموجلوبين الكرية", "Ferritin":"مخزون الحديد", "Serum Iron":"حديد الدم", "TIBC":"السعة الكلية لارتباط الحديد", "WBC":"كريات الدم البيضاء", "Platelets":"الصفائح الدموية",
    "Fasting Glucose":"سكر صائم", "HbA1c":"السكر التراكمي", "Random Glucose":"سكر عشوائي", "Creatinine":"الكرياتينين", "BUN":"نيتروجين اليوريا", "eGFR":"معدل الترشيح الكبيبي", "TSH":"الهرمون المحفز للغدة الدرقية", "Free T4":"الثيروكسين الحر", "Free T3":"ثلاثي يودوثيرونين الحر",
    "Fatigue":"إرهاق", "Dizziness":"دوخة", "Headache":"صداع", "Shortness of breath":"ضيق التنفس", "Weakness":"ضعف", "Increased thirst":"عطش زائد", "Frequent urination":"كثرة التبول", "Nausea":"غثيان", "Abdominal pain":"ألم بالبطن", "Swelling":"تورم", "Weight changes":"تغير الوزن", "Hair loss":"تساقط الشعر", "Palpitations":"خفقان", "Blurred vision":"تشوش الرؤية", "Chest discomfort":"انزعاج بالصدر", "Cold intolerance":"عدم تحمل البرد", "Heat intolerance":"عدم تحمل الحرارة", "Muscle cramps":"تقلصات عضلية", "Loss of appetite":"فقدان الشهية",
    "Patient Information":"بيانات المريض", "Symptoms":"الأعراض", "Laboratory Results":"نتائج التحاليل", "Additional notes":"ملاحظات إضافية", "Medical specialty":"التخصص الطبي", "Try a sample case":"جرّب حالة جاهزة", "Load selected sample":"تحميل الحالة المختارة", "Patient name / ID":"اسم المريض / رقم التعريف", "Age":"العمر", "Sex":"النوع", "Symptoms duration":"مدة الأعراض", "Medical history":"التاريخ المرضي", "Review priority":"أولوية المراجعة", "Select symptoms":"اختار الأعراض", "Generate Analysis":"تحليل البيانات", "Results & Reports":"النتائج والتقارير", "New Analysis":"تحليل جديد", "Edit Patient Data":"تعديل بيانات المريض", "Patient Overview":"ملخص المريض", "Evidence Indicators":"المؤشرات الداعمة", "Entered Laboratory Values":"قيم التحاليل المدخلة", "Educational Next Steps":"الخطوات المقترحة",
    "Routine":"عادي", "Needs Review":"يحتاج مراجعة", "Urgent Review":"مراجعة عاجلة", "Male":"ذكر", "Female":"أنثى", "Other / Not specified":"آخر / غير محدد",
}
def bilingual(en):
    ar = AR_TRANSLATIONS.get(en, "")
    if not ar: return en
    return f"{en}\n{ar}"
def bilingual_html(en, ar=None):
    ar = ar or AR_TRANSLATIONS.get(en, "")
    return f"<div style='line-height:1.25'><b>{en}</b><div style='font-family:Cairo,sans-serif;color:#718079;font-size:12px;margin-top:2px' dir='rtl'>{ar}</div></div>"

SPECIALTY_LABS = {
    "Blood Disorders": [
        ("Hemoglobin", "g/dL", 0.0, 30.0), ("MCV", "fL", 0.0, 200.0),
        ("MCH", "pg", 0.0, 100.0), ("Ferritin", "ng/mL", 0.0, 10000.0),
        ("Serum Iron", "µg/dL", 0.0, 10000.0), ("TIBC", "µg/dL", 0.0, 10000.0),
        ("WBC", "cells/µL", 0.0, 500000.0), ("Platelets", "cells/µL", 0.0, 2000000.0),
    ],
    "Diabetes": [
        ("Fasting Glucose", "mg/dL", 0.0, 2000.0), ("HbA1c", "%", 0.0, 30.0),
        ("Random Glucose", "mg/dL", 0.0, 2000.0),
    ],
    "Kidney Disorders": [
        ("Creatinine", "mg/dL", 0.0, 100.0), ("BUN", "mg/dL", 0.0, 1000.0),
        ("eGFR", "mL/min/1.73m²", 0.0, 300.0),
    ],
    "Thyroid Disorders": [
        ("TSH", "mIU/L", 0.0, 1000.0), ("Free T4", "ng/dL", 0.0, 100.0),
        ("Free T3", "pg/mL", 0.0, 100.0),
    ],
}

DEMO_CASES = {
    "Blood Disorders": {
        "Iron-deficiency pattern (demo)": {"Hemoglobin": 10.4, "MCV": 72.0, "MCH": 24.0, "Ferritin": 6.0, "Serum Iron": 35.0, "TIBC": 420.0, "WBC": 7500.0, "Platelets": 300000.0, "symptoms": ["Fatigue", "Dizziness"], "duration": "3 months", "history": "No known history", "notes": "Fatigue increases with activity."},
        "Values in sample ranges (demo)": {"Hemoglobin": 14.0, "MCV": 90.0, "MCH": 30.0, "Ferritin": 65.0, "Serum Iron": 90.0, "TIBC": 300.0, "WBC": 6500.0, "Platelets": 260000.0, "symptoms": [], "duration": "None", "history": "No known history", "notes": ""},
        "Low hemoglobin sample (demo)": {"Hemoglobin": 10.8, "MCV": 88.0, "MCH": 29.0, "Ferritin": 40.0, "Serum Iron": 80.0, "TIBC": 310.0, "WBC": 7000.0, "Platelets": 280000.0, "symptoms": ["Fatigue"], "duration": "1 month", "history": "No known history", "notes": ""},
    },
    "Diabetes": {
        "Elevated glucose sample (demo)": {"Fasting Glucose": 145.0, "HbA1c": 7.2, "Random Glucose": 180.0, "symptoms": ["Increased thirst", "Frequent urination"]},
        "Sample values in ranges (demo)": {"Fasting Glucose": 92.0, "HbA1c": 5.4, "Random Glucose": 110.0, "symptoms": []},
        "Borderline sample (demo)": {"Fasting Glucose": 112.0, "HbA1c": 6.0, "Random Glucose": 125.0, "symptoms": []},
    },
    "Kidney Disorders": {
        "Elevated creatinine sample (demo)": {"Creatinine": 1.8, "BUN": 28.0, "eGFR": 55.0, "symptoms": ["Swelling", "Fatigue"]},
        "Sample values in ranges (demo)": {"Creatinine": 0.9, "BUN": 14.0, "eGFR": 105.0, "symptoms": []},
        "Reduced eGFR sample (demo)": {"Creatinine": 1.3, "BUN": 20.0, "eGFR": 68.0, "symptoms": []},
    },
    "Thyroid Disorders": {
        "High TSH sample (demo)": {"TSH": 8.0, "Free T4": 0.8, "Free T3": 2.5, "symptoms": ["Fatigue", "Weight changes"]},
        "Sample values in ranges (demo)": {"TSH": 2.0, "Free T4": 1.2, "Free T3": 3.2, "symptoms": []},
        "Low TSH sample (demo)": {"TSH": 0.1, "Free T4": 1.8, "Free T3": 4.5, "symptoms": ["Palpitations", "Weight changes"]},
    },
}

SYMPTOMS = ["Fatigue", "Dizziness", "Headache", "Shortness of breath", "Weakness", "Increased thirst", "Frequent urination", "Nausea", "Abdominal pain", "Swelling", "Weight changes", "Hair loss", "Palpitations", "Blurred vision", "Chest discomfort", "Cold intolerance", "Heat intolerance", "Muscle cramps", "Loss of appetite"]

# Demo pattern checks are deliberately limited and educational; they are not diagnostic criteria.
DEMO_THRESHOLDS = {
    "Blood Disorders": {"Hemoglobin": (12.0, "below"), "MCV": (80.0, "below"), "Ferritin": (15.0, "below")},
    "Diabetes": {"Fasting Glucose": (100.0, "above"), "HbA1c": (5.7, "above")},
    "Kidney Disorders": {"Creatinine": (1.2, "above"), "eGFR": (90.0, "below")},
    "Thyroid Disorders": {"TSH": (4.0, "above")},
}

UNITS_REFERENCE = {
    "Blood Disorders": {"Hemoglobin": ("g/dL", "12–16"), "MCV": ("fL", "80–100"), "MCH": ("pg", "27–33"), "Ferritin": ("ng/mL", "15–150"), "Serum Iron": ("µg/dL", "varies by lab"), "TIBC": ("µg/dL", "varies by lab"), "WBC": ("cells/µL", "4,000–11,000"), "Platelets": ("cells/µL", "150,000–450,000")},
    "Diabetes": {"Fasting Glucose": ("mg/dL", "70–99"), "HbA1c": ("%", "below 5.7"), "Random Glucose": ("mg/dL", "varies by context")},
    "Kidney Disorders": {"Creatinine": ("mg/dL", "varies by age/sex/lab"), "BUN": ("mg/dL", "7–20"), "eGFR": ("mL/min/1.73m²", "90 or above")},
    "Thyroid Disorders": {"TSH": ("mIU/L", "0.4–4.0"), "Free T4": ("ng/dL", "0.8–1.8"), "Free T3": ("pg/mL", "varies by lab")},
}

def analyze_data(specialty, lab_values):
    flagged = []
    rules = DEMO_THRESHOLDS.get(specialty, {})
    for test, value in lab_values.items():
        if value is None or test not in rules: continue
        threshold, direction = rules[test]
        out = value < threshold if direction == "below" else value > threshold
        if out:
            flagged.append((test, value, threshold, direction))
    if not flagged:
        title = "No demo thresholds flagged"
        summary = "The supplied values did not cross the simplified example thresholds. This does not rule out a condition."
    else:
        title = "Entered values need review"
        summary = "One or more entered values crossed simplified demo thresholds. A clinician should interpret results using the lab's reference ranges and the patient's context."
    return {"flagged": flagged, "pattern": title, "summary": summary}


def header():
    st.markdown("""<div style="display:flex;align-items:center;justify-content:space-between;gap:12px;padding:12px 18px;background:#153D36;border-radius:18px;margin-bottom:20px;flex-wrap:wrap"><div style="color:white;font-size:23px;font-weight:800">🩺 MediNova</div><div style="color:#DCEFE7;font-size:13px">Medical Data Insights • Educational Demo</div></div>""", unsafe_allow_html=True)
    # Two destinations only: form and report. Dashboard removed.
    pages = ["New Analysis", "Results & Reports"]
    current = st.session_state.page
    selected = st.radio("Navigation", pages, index=pages.index(current), horizontal=True, format_func=lambda x: "New Analysis / تحليل جديد" if x == "New Analysis" else "Results & Reports / النتائج والتقارير", label_visibility="collapsed", key="nav_radio")
    if selected != current:
        st.session_state.page = selected
        st.rerun()

header()


def new_analysis_page():
    st.markdown("# New Analysis\n<small style='color:#718079;font-family:Cairo'>تحليل جديد</small>", unsafe_allow_html=True)
    st.markdown("Enter patient details, choose a specialty, and add available laboratory values. Or load a sample case to try the workflow.\n\n<small style='color:#718079;font-family:Cairo' dir='rtl'>ادخل بيانات المريض واختار التخصص وأضف التحاليل المتاحة، أو حمّل حالة تجريبية.</small>", unsafe_allow_html=True)
    # Specialty and sample selector outside the form, to support loading presets.
    specialty = st.selectbox("Medical specialty / التخصص الطبي", list(SPECIALTY_LABS.keys()), format_func=bilingual, key="specialty_selector")
    sample_options = ["Manual entry"] + list(DEMO_CASES[specialty].keys())
    sample_choice = st.selectbox("Try a sample case / جرّب حالة جاهزة", sample_options, format_func=lambda x: x + (" / إدخال يدوي" if x == "Manual entry" else " / حالة تجريبية"), key="demo_choice")
    if st.button("Load selected sample / تحميل الحالة", use_container_width=True, disabled=(sample_choice == "Manual entry")):
        preset = DEMO_CASES[specialty][sample_choice]
        st.session_state["loaded_sample"] = {"specialty": specialty, **preset}
        st.session_state["specialty_selector"] = specialty
        st.session_state["demo_choice"] = sample_choice
        st.session_state["patient_name_input"] = f"Demo — {specialty}"
        st.session_state["patient_age_input"] = 25
        st.session_state["patient_sex_input"] = "Male"
        st.session_state["symptoms_input"] = preset.get("symptoms", [])
        st.session_state["duration_input"] = preset.get("duration", "")
        st.session_state["history_input"] = preset.get("history", "")
        st.session_state["notes_input"] = preset.get("notes", "")
        st.session_state["priority_input"] = preset.get("priority", "Routine")
        # Clear all currently displayed lab keys first so values from another
        # specialty/demo cannot accidentally remain in the form.
        for test, _unit, _min_v, _max_v in SPECIALTY_LABS[specialty]:
            st.session_state[f"lab_{test}"] = None
        for lab, value in preset.items():
            if lab not in {"symptoms", "duration", "history", "notes", "priority"}: st.session_state[f"lab_{lab}"] = float(value)
        st.success("Sample loaded into the form. You can edit any value before analysis. / تم تحميل الحالة، ويمكنك تعديل البيانات قبل التحليل.")
        st.rerun()

    loaded = st.session_state.get("loaded_sample", {})
    with st.form("patient_form"):
        st.markdown(bilingual_html("Patient Information"), unsafe_allow_html=True)
        c1, c2, c3 = st.columns(3)
        patient_name = c1.text_input("Patient name / ID · اسم المريض / رقم التعريف", placeholder="Enter patient name", key="patient_name_input")
        age = c2.number_input("Age · العمر", min_value=0, max_value=120, value=25, step=1, key="patient_age_input")
        sex = c3.selectbox("Sex · النوع", ["Male", "Female", "Other / Not specified"], format_func=bilingual, key="patient_sex_input")
        c4, c5 = st.columns(2)
        duration = c4.text_input("Symptoms duration · مدة الأعراض", placeholder="e.g., 3 weeks / months", key="duration_input")
        history = c5.text_input("Medical history · التاريخ المرضي", placeholder="e.g., none known", key="history_input")
        priority = st.selectbox("Review priority · أولوية المراجعة", ["Routine", "Needs Review", "Urgent Review"], format_func=bilingual, key="priority_input")
        st.markdown("---")
        st.markdown(bilingual_html("Symptoms"), unsafe_allow_html=True)
        symptoms = st.multiselect("Select symptoms · اختار الأعراض", SYMPTOMS, format_func=bilingual, key="symptoms_input")
        st.markdown("---")
        st.markdown(bilingual_html("Laboratory Results"), unsafe_allow_html=True)
        st.markdown("<small style='color:#718079'>The form is arranged as a test/value table. Enter only available results; reference intervals are illustrative.<br><span dir='rtl' style='font-family:Cairo'>النموذج مرتب كجدول تحاليل وقيم. أدخل النتائج المتاحة فقط؛ والمدى المرجعي توضيحي.</span></small>", unsafe_allow_html=True)
        lab_values = {}
        labs = SPECIALTY_LABS[specialty]
        st.markdown("**Test name** · **Result / value**")
        for test, unit, min_v, max_v in labs:
            left, right = st.columns([1.5, 1])
            left.markdown(bilingual_html(test, AR_TRANSLATIONS.get(test, "")) + f"<small style='color:#718079'>{unit}</small>", unsafe_allow_html=True)
            lab_values[test] = right.number_input(test, min_value=min_v, max_value=max_v, value=None, step=0.1, format="%.2f", key=f"lab_{test}", label_visibility="collapsed")
        notes = st.text_area("Additional notes (optional) · ملاحظات إضافية (اختياري)", placeholder="Relevant context...", height=90, key="notes_input")
        submitted = st.form_submit_button("Generate Analysis / تحليل البيانات", use_container_width=True)
    if submitted:
        if not patient_name.strip():
            st.error("Please enter a patient name or ID.")
        elif not any(v is not None for v in lab_values.values()):
            st.error("Please enter at least one laboratory value before generating the analysis.")
        else:
            data = {"name": patient_name.strip(), "age": age, "sex": sex, "specialty": specialty, "symptoms": symptoms, "labs": lab_values, "notes": notes, "duration": duration, "history": history, "priority": priority, "created_at": datetime.now().strftime("%Y-%m-%d %H:%M")}
            st.session_state.patient_data = data
            st.session_state.analysis = analyze_data(specialty, lab_values)
            st.session_state.page = "Results & Reports"
            st.rerun()


def results_page():
    st.markdown("# Results & Reports\n<small style='color:#718079;font-family:Cairo'>النتائج والتقارير</small>", unsafe_allow_html=True)
    d = st.session_state.patient_data
    a = st.session_state.analysis
    if not d or not a:
        st.info("No analysis is available yet. Start with New Analysis. / لا توجد نتيجة بعد، ابدأ بتحليل جديد.")
        if st.button("Go to New Analysis", use_container_width=True):
            st.session_state.page = "New Analysis"
            st.rerun()
        return
    st.caption("Review this educational overview and the entered values. / راجع الملخص التوضيحي والقيم المدخلة.")
    st.markdown(bilingual_html("Patient Overview"), unsafe_allow_html=True)
    c1, c2, c3 = st.columns(3)
    c1.metric("Patient / ID · المريض", d["name"]); c2.metric("Age · العمر", d["age"]); c3.metric("Specialty · التخصص", d["specialty"])
    info1, info2, info3 = st.columns(3)
    info1.write(f"**Sex / النوع:** {d['sex']}")
    info2.write(f"**Symptoms duration / مدة الأعراض:** {d.get('duration') or 'Not entered / لم يتم إدخالها'}")
    info3.write(f"**Priority / الأولوية:** {d.get('priority', 'Routine')}")
    st.write(f"**Medical history / التاريخ المرضي:** {d.get('history') or 'Not entered / لم يتم إدخاله'}")
    st.markdown(f"""<div style="background:#153D36;padding:25px;border-radius:20px;margin:16px 0;color:white"><div style="color:#DCEFE7;font-size:14px">MAIN EDUCATIONAL FINDING</div><div style="font-size:25px;font-weight:800;color:white;margin-top:8px">{a['pattern']}</div><div style="font-size:15px;color:#DCEFE7;margin-top:12px">{a['summary']}</div></div>""", unsafe_allow_html=True)
    st.markdown(bilingual_html("Evidence Indicators"), unsafe_allow_html=True)
    if a["flagged"]:
        cols = st.columns(min(len(a["flagged"]), 3))
        for i, (test, value, threshold, direction) in enumerate(a["flagged"]):
            with cols[i % len(cols)]:
                status = f"Demo threshold: {'<' if direction == 'below' else '>'} {threshold}"
                st.markdown(f"""<div style="background:white;border:1px solid #E2E9E4;border-radius:16px;padding:16px;min-height:140px"><div style="color:#718079;font-size:13px">{test}</div><div style="color:#153D36;font-size:25px;font-weight:800;margin:8px 0">{value}</div><div style="color:#C74756;font-size:13px;font-weight:600">{status}</div></div>""", unsafe_allow_html=True)
    else:
        st.success("No supplied values were flagged by the simplified demo checks.")
    st.markdown(bilingual_html("Entered Laboratory Values"), unsafe_allow_html=True)
    table_rows = []
    ref_map = UNITS_REFERENCE.get(d["specialty"], {})
    for test, value in d["labs"].items():
        if value is None: continue
        unit, ref = ref_map.get(test, ("", "Not configured"))
        table_rows.append({"Test": test, "Value": value, "Unit": unit, "Illustrative Reference": ref})
    if table_rows: st.dataframe(table_rows, hide_index=True, use_container_width=True)
    st.markdown(bilingual_html("Symptoms"), unsafe_allow_html=True)
    st.write(", ".join(d["symptoms"]) if d["symptoms"] else "No symptoms entered.")
    if d["notes"]:
        st.markdown(bilingual_html("Additional Notes", "ملاحظات إضافية"), unsafe_allow_html=True)
        st.write(d["notes"])
    st.markdown(bilingual_html("Educational Next Steps", "خطوات تالية للتثقيف"), unsafe_allow_html=True)
    st.write("Review the original laboratory report, confirm the laboratory's own reference ranges, and discuss symptoms and results with a qualified healthcare professional.")
    st.warning("MediNova is a presentation/learning demo. Thresholds and sample cases are simplified examples, not validated clinical rules. This report is not a diagnosis and should not guide treatment.")
    st.markdown("---")
    col_a, col_b = st.columns(2)
    if col_a.button("← Edit Patient Data / تعديل البيانات", use_container_width=True):
        st.session_state.page = "New Analysis"
        st.rerun()
    if col_b.button("＋ New Analysis / تحليل جديد", use_container_width=True):
        st.session_state.patient_data = None
        st.session_state.analysis = None
        st.session_state.page = "New Analysis"
        # Reset selected form fields for a fresh entry.
        for key in list(st.session_state.keys()):
            if key.startswith("lab_"):
                st.session_state[key] = None
        st.session_state["patient_name_input"] = ""
        st.session_state["symptoms_input"] = []
        st.session_state["duration_input"] = ""
        st.session_state["history_input"] = ""
        st.session_state["notes_input"] = ""
        st.session_state["priority_input"] = "Routine"
        st.session_state["demo_choice"] = "Manual entry"
        st.rerun()

if st.session_state.page == "New Analysis":
    new_analysis_page()
else:
    results_page()
