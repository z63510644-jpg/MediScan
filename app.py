"""
MediNova - Main Application
Educational medical-data demo. Not a diagnostic system.
Run with: streamlit run app.py
"""

import streamlit as st
import pandas as pd

try:
    from charts import reference_range_chart, display_chart
except Exception:
    reference_range_chart = None
    display_chart = None

# ----------------------- Page setup & theme -----------------------
st.set_page_config(
    page_title="MediNova | Medical Insights",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
    .stApp { background: #F7F9F8; }
    [data-testid="stSidebar"] { background: #FFFFFF; border-right: 1px solid #E7ECE9; }
    .mn-title { color: #233C34; font-size: 2.1rem; font-weight: 750; margin-bottom: 0; }
    .mn-subtitle { color: #82918A; margin-top: .15rem; }
    .mn-card { background: #FFFFFF; border: 1px solid #E7ECE9; border-radius: 16px;
               padding: 18px 20px; }
    .mn-small { color: #82918A; font-size: .9rem; }
    div[data-testid="stMetric"] { background: #FFFFFF; border: 1px solid #E7ECE9;
        padding: 14px; border-radius: 14px; }
    .stButton button { border-radius: 10px; }
</style>
""", unsafe_allow_html=True)

# ----------------------- Demo state -----------------------
if "analysis_result" not in st.session_state:
    st.session_state.analysis_result = None
if "patient_record" not in st.session_state:
    st.session_state.patient_record = None

SPECIALTIES = [
    "Blood Disorders",
    "Diabetes & Endocrine",
    "Kidney Disorders",
    "Liver Disorders",
    "Thyroid Disorders",
    "Vitamins & Nutrition",
]

SYMPTOMS = [
    "Fatigue", "Dizziness", "Headache", "Increased thirst",
    "Frequent urination", "Nausea", "Abdominal discomfort",
    "Unintentional weight change", "Pale skin", "None selected",
]

# ----------------------- Sidebar navigation -----------------------
with st.sidebar:
    st.markdown("## 🩺 MediNova")
    st.caption("Medical Data Insights — Demo")
    page = st.radio(
        "Navigation",
        ["Dashboard", "New Analysis", "Results & Reports"],
        label_visibility="collapsed",
    )
    st.divider()
    st.caption("Educational demo only • Not for diagnosis")

# ----------------------- Header helper -----------------------
def page_header(title, subtitle):
    st.markdown(f'<div class="mn-title">{title}</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="mn-subtitle">{subtitle}</div>', unsafe_allow_html=True)
    st.write("")

# ----------------------- Dashboard -----------------------
if page == "Dashboard":
    page_header("Dashboard", "A clear overview of your medical-data demo workspace.")

    col1, col2, col3 = st.columns(3)
    col1.metric("Demo analyses", "—", help="This demo does not currently store a real analysis history.")
    col2.metric("Specialties", len(SPECIALTIES))
    col3.metric("Workspace", "Ready")

    st.write("")
    st.markdown("### Welcome to MediNova")
    st.markdown(
        "MediNova is a learning demo that organizes symptoms and laboratory values "
        "into an easy-to-read overview. It does not provide a confirmed medical diagnosis."
    )
    left, right = st.columns([1.2, 1])
    with left:
        st.markdown('<div class="mn-card">', unsafe_allow_html=True)
        st.markdown("#### Start a new analysis")
        st.write("Enter a demo patient profile, select a specialty, and add symptoms or lab values.")
        if st.button("Go to New Analysis", type="primary", use_container_width=True):
            st.session_state._navigate_to_analysis = True
            st.info("Choose **New Analysis** from the sidebar to continue.")
        st.markdown("</div>", unsafe_allow_html=True)
    with right:
        st.markdown('<div class="mn-card">', unsafe_allow_html=True)
        st.markdown("#### Available specialties")
        for specialty in SPECIALTIES:
            st.write(f"• {specialty}")
        st.markdown("</div>", unsafe_allow_html=True)

# ----------------------- New Analysis -----------------------
elif page == "New Analysis":
    page_header("New Analysis", "Add demo details and laboratory values for a structured overview.")

    with st.form("analysis_form"):
        st.markdown("### Patient information")
        p1, p2, p3 = st.columns(3)
        with p1:
            patient_name = st.text_input("Patient name / ID", placeholder="Demo Patient")
        with p2:
            age = st.number_input("Age", min_value=0, max_value=120, value=25)
        with p3:
            sex = st.selectbox("Sex", ["Not specified", "Female", "Male"])

        st.markdown("### Specialty & symptoms")
        specialty = st.selectbox("Choose specialty", SPECIALTIES)
        symptoms = st.multiselect("Symptoms", SYMPTOMS)

        st.markdown("### Laboratory values (optional)")
        st.caption("Enter values only when available. Reference ranges are demo placeholders and must be checked against the lab report.")
        lab1, lab2, lab3 = st.columns(3)
        with lab1:
            hemoglobin = st.number_input("Hemoglobin (g/dL)", min_value=0.0, max_value=30.0, value=0.0, step=0.1, help="Use 0 if not available.")
        with lab2:
            mcv = st.number_input("MCV (fL)", min_value=0.0, max_value=200.0, value=0.0, step=0.1, help="Use 0 if not available.")
        with lab3:
            ferritin = st.number_input("Ferritin (ng/mL)", min_value=0.0, max_value=5000.0, value=0.0, step=1.0, help="Use 0 if not available.")

        notes = st.text_area("Additional notes (optional)", placeholder="Add brief context...")
        submitted = st.form_submit_button("Generate demo overview", type="primary", use_container_width=True)

    if submitted:
        record = {
            "name": patient_name.strip() or "Demo Patient",
            "age": int(age),
            "sex": sex,
            "specialty": specialty,
            "symptoms": symptoms,
            "hemoglobin": hemoglobin if hemoglobin > 0 else None,
            "mcv": mcv if mcv > 0 else None,
            "ferritin": ferritin if ferritin > 0 else None,
            "notes": notes.strip(),
        }
        st.session_state.patient_record = record

        # A deliberately limited educational pattern example, not a diagnosis.
        flags = []
        if record["hemoglobin"] is not None:
            if record["hemoglobin"] < 12:
                flags.append("Hemoglobin is below the demo threshold of 12 g/dL.")
            elif record["hemoglobin"] > 16:
                flags.append("Hemoglobin is above the demo threshold of 16 g/dL.")
        if record["mcv"] is not None:
            if record["mcv"] < 80:
                flags.append("MCV is below the demo threshold of 80 fL.")
            elif record["mcv"] > 100:
                flags.append("MCV is above the demo threshold of 100 fL.")
        if record["ferritin"] is not None and record["ferritin"] < 15:
            flags.append("Ferritin is below the demo threshold of 15 ng/mL.")

        # No diagnosis is generated; present an educational pattern summary only.
        if specialty == "Blood Disorders" and flags:
            summary = "Some entered blood-related values fall outside the demo thresholds."
        elif flags:
            summary = "Some entered values fall outside the demo thresholds."
        elif any([record["hemoglobin"], record["mcv"], record["ferritin"]]):
            summary = "Entered values did not cross the simple demo thresholds."
        else:
            summary = "Symptoms were recorded. Add laboratory values for a numerical comparison."

        st.session_state.analysis_result = {
            "summary": summary,
            "flags": flags,
            "record": record,
        }
        st.success("Demo overview created. Open Results & Reports in the sidebar.")

# ----------------------- Results & Reports -----------------------
elif page == "Results & Reports":
    page_header("Results & Reports", "Review the latest demo overview and its supporting values.")

    result = st.session_state.analysis_result
    record = st.session_state.patient_record

    if not result or not record:
        st.info("No analysis is available yet. Go to **New Analysis** and generate a demo overview first.")
    else:
        st.markdown("### Patient overview")
        c1, c2, c3 = st.columns(3)
        c1.metric("Patient / ID", record["name"])
        c2.metric("Age", record["age"])
        c3.metric("Specialty", record["specialty"])

        st.markdown("### Summary")
        st.markdown(f'<div class="mn-card">{result["summary"]}</div>', unsafe_allow_html=True)

        st.markdown("### Entered laboratory values")
        lab_data = []
        if record["hemoglobin"] is not None:
            lab_data.append({"Test": "Hemoglobin", "Value": record["hemoglobin"], "Unit": "g/dL", "Demo reference": "12–16"})
        if record["mcv"] is not None:
            lab_data.append({"Test": "MCV", "Value": record["mcv"], "Unit": "fL", "Demo reference": "80–100"})
        if record["ferritin"] is not None:
            lab_data.append({"Test": "Ferritin", "Value": record["ferritin"], "Unit": "ng/mL", "Demo reference": "15–150"})
        if lab_data:
            st.dataframe(pd.DataFrame(lab_data), use_container_width=True, hide_index=True)
        else:
            st.caption("No laboratory values were entered.")

        if result["flags"]:
            st.markdown("### Values to review")
            for flag in result["flags"]:
                st.warning(flag)
        else:
            st.markdown("### Review notes")
            st.write("No demo threshold flags were generated from the available values.")

        if record["symptoms"]:
            st.markdown("### Selected symptoms")
            st.write(", ".join(record["symptoms"]))
        if record["notes"]:
            st.markdown("### Additional notes")
            st.write(record["notes"])

        st.markdown("### Educational next steps")
        st.write(
            "Review the original laboratory report, verify the reference intervals with the laboratory, "
            "and discuss symptoms and results with a qualified healthcare professional."
        )

        st.warning(
            "MediNova is a presentation/learning demo. Thresholds shown are simplified examples, "
            "not validated clinical rules. This page is not a diagnosis and should not guide treatment."
        )

        # Export a lightweight text report for the demo.
        report_lines = [
            "MediNova - Educational Demo Report",
            f"Patient/ID: {record['name']}",
            f"Age: {record['age']}",
            f"Sex: {record['sex']}",
            f"Specialty: {record['specialty']}",
            f"Symptoms: {', '.join(record['symptoms']) or 'None recorded'}",
            "",
            f"Summary: {result['summary']}",
            "Flags:",
            *(f"- {flag}" for flag in result["flags"]),
            "",
            "Note: Demo only; not a medical diagnosis.",
        ]
        st.download_button(
            "Download text report",
            data="\n".join(report_lines),
            file_name="medinova_demo_report.txt",
            mime="text/plain",
        )
