import streamlit as st
import streamlit.components.v1 as components
from datetime import datetime

st.set_page_config(page_title="MediNova | Medical Data Insights", page_icon="🩺", layout="wide", initial_sidebar_state="collapsed")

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

if "page" not in st.session_state: st.session_state.page="Dashboard"
if "patient_data" not in st.session_state: st.session_state.patient_data=None
if "analysis" not in st.session_state: st.session_state.analysis=None

def top_header():
    st.markdown("""<div style="display:flex;align-items:center;justify-content:space-between;gap:12px;padding:12px 18px;background:#153D36;border-radius:18px;margin-bottom:20px;flex-wrap:wrap"><div style="color:white;font-size:23px;font-weight:800">🩺 MediNova</div><div style="color:#DCEFE7;font-size:13px">Medical Data Insights • Educational Demo</div></div>""",unsafe_allow_html=True)
    pages=["Dashboard","New Analysis","Results & Reports"]
    current=st.session_state.page
    selected=st.radio("Navigation",pages,index=pages.index(current),horizontal=True,label_visibility="collapsed",key="nav_radio")
    if selected != current:
        st.session_state.page=selected
        st.rerun()
top_header()

def dashboard_page():
    st.title("Welcome to MediNova")
    st.markdown("### Medical data insights in a simple, organized experience")
    st.markdown("Enter patient details and available laboratory values to generate an educational overview.")
    a,b,c=st.columns(3)
    a.metric("Demo Platform","Active"); b.metric("Specialties","6"); c.metric("Analysis Mode","Educational")
    st.markdown("---")
    st.subheader("Start a new analysis")
    st.markdown("""<div style="background:white;border:1px solid #E2E9E4;border-radius:18px;padding:20px"><h3 style="margin-top:0">Patient data and laboratory overview</h3><p style="color:#718079">Enter the available information. Missing optional laboratory values can be left blank.</p></div>""",unsafe_allow_html=True)
    if st.button("＋ Start New Analysis",use_container_width=True):
        st.session_state.page="New Analysis"; st.rerun()
    st.markdown("---")
    st.caption("MediNova is an educational presentation demo. It does not provide a medical diagnosis.")

def analyze_data(d):
    findings=[]; evidence=[]
    hb,mcv,ferritin=d["hb"],d["mcv"],d["ferritin"]
    if hb is not None and hb<12:
        findings.append("Hemoglobin is below the demo threshold of 12 g/dL."); evidence.append(("Hemoglobin",hb,"g/dL","Below demo threshold"))
    if mcv is not None and mcv<80:
        findings.append("MCV is below the demo threshold of 80 fL."); evidence.append(("MCV",mcv,"fL","Below demo threshold"))
    if ferritin is not None and ferritin<15:
        findings.append("Ferritin is below the simplified demo reference of 15 ng/mL."); evidence.append(("Ferritin",ferritin,"ng/mL","Below demo reference"))
    if hb is not None and hb<12 and mcv is not None and mcv<80 and ferritin is not None and ferritin<15:
        pattern="Pattern consistent with iron deficiency for review"
        summary="The entered values show low hemoglobin, low MCV, and low ferritin in this educational example."
    elif hb is not None and hb<12 and mcv is not None and mcv<80:
        pattern="Low Hb and MCV pattern for review"
        summary="Some entered values are below the demo thresholds. Additional information may be needed for interpretation."
    elif findings:
        pattern="Values requiring review"; summary="Some entered values fall outside the simplified demo thresholds."
    else:
        pattern="No flagged values in the entered data"; summary="No entered values crossed the simplified demo thresholds. This does not exclude a medical condition."
    return {"findings":findings,"evidence":evidence,"pattern":pattern,"summary":summary}

def new_analysis_page():
    st.title("New Analysis")
    st.markdown("Enter patient information and available laboratory values.")
    with st.form("patient_form"):
        st.subheader("Patient Information")
        c1,c2,c3=st.columns(3)
        patient_name=c1.text_input("Patient name / ID",placeholder="Enter patient name")
        age=c2.number_input("Age",min_value=0,max_value=120,value=25,step=1)
        sex=c3.selectbox("Sex",["Male","Female","Other / Not specified"])
        st.markdown("---"); st.subheader("Specialty & Symptoms")
        specialty=st.selectbox("Choose specialty",["Blood Disorders","Diabetes & Endocrine","Kidney Disorders","Liver Disorders","Thyroid Disorders","Vitamins & Nutrition"])
        symptoms=st.multiselect("Symptoms",["Fatigue","Dizziness","Headache","Shortness of breath","Weakness","Increased thirst","Frequent urination","Nausea","Abdominal pain","Swelling","Weight changes","Hair loss","Other"],placeholder="Choose symptoms")
        st.markdown("---"); st.subheader("Laboratory Values")
        st.caption("Enter values only when available. Demo reference ranges are simplified examples.")
        l1,l2,l3=st.columns(3)
        hb=l1.number_input("Hemoglobin (g/dL)",min_value=0.0,max_value=30.0,value=None,step=0.1,format="%.2f")
        mcv=l2.number_input("MCV (fL)",min_value=0.0,max_value=200.0,value=None,step=0.1,format="%.2f")
        ferritin=l3.number_input("Ferritin (ng/mL)",min_value=0.0,max_value=10000.0,value=None,step=0.1,format="%.2f")
        notes=st.text_area("Additional notes (optional)",placeholder="Add brief context...",height=100)
        submitted=st.form_submit_button("Generate Analysis",use_container_width=True)
    if submitted:
        if not patient_name.strip(): st.error("Please enter a patient name or ID.")
        else:
            d={"name":patient_name.strip(),"age":age,"sex":sex,"specialty":specialty,"symptoms":symptoms,"hb":hb,"mcv":mcv,"ferritin":ferritin,"notes":notes,"created_at":datetime.now().strftime("%Y-%m-%d %H:%M")}
            st.session_state.patient_data=d; st.session_state.analysis=analyze_data(d); st.session_state.page="Results & Reports"; st.rerun()

def results_page():
    st.title("Results & Reports")
    d=st.session_state.patient_data; a=st.session_state.analysis
    if not d or not a:
        st.info("No analysis is available yet. Start a new analysis first.")
        if st.button("Go to New Analysis"): st.session_state.page="New Analysis"; st.rerun()
        return
    st.markdown("Review the demo overview and its supporting values.")
    st.subheader("Patient Overview")
    x,y,z=st.columns(3); x.metric("Patient / ID",d["name"]); y.metric("Age",d["age"]); z.metric("Specialty",d["specialty"])
    st.markdown(f"""<div style="background:#153D36;padding:25px;border-radius:20px;margin:16px 0;color:white"><div style="color:#DCEFE7;font-size:14px">MAIN EDUCATIONAL FINDING</div><div style="font-size:25px;font-weight:800;color:white;margin-top:8px">{a['pattern']}</div><div style="font-size:15px;color:#DCEFE7;margin-top:12px">{a['summary']}</div></div>""",unsafe_allow_html=True)
    st.subheader("Evidence Indicators")
    if a["evidence"]:
        cols=st.columns(len(a["evidence"]))
        for i,item in enumerate(a["evidence"]):
            with cols[i]:
                st.markdown(f"""<div style="background:white;border:1px solid #E2E9E4;border-radius:16px;padding:16px;min-height:150px"><div style="color:#718079;font-size:13px">{item[0]}</div><div style="color:#153D36;font-size:25px;font-weight:800;margin:8px 0">{item[1]} {item[2]}</div><div style="color:#C74756;font-size:13px;font-weight:600">{item[3]}</div></div>""",unsafe_allow_html=True)
    else: st.success("No entered values were flagged by the demo rules.")
    st.subheader("Entered Laboratory Values")
    rows=[]
    if d["hb"] is not None: rows.append(["Hemoglobin",d["hb"],"g/dL","12–16"])
    if d["mcv"] is not None: rows.append(["MCV",d["mcv"],"fL","80–100"])
    if d["ferritin"] is not None: rows.append(["Ferritin",d["ferritin"],"ng/mL","15–150"])
    if rows: st.table({"Test":[r[0] for r in rows],"Value":[r[1] for r in rows],"Unit":[r[2] for r in rows],"Demo Reference":[r[3] for r in rows]})
    st.subheader("Symptoms"); st.write(", ".join(d["symptoms"]) if d["symptoms"] else "No symptoms entered.")
    if d["notes"]: st.subheader("Additional Notes"); st.write(d["notes"])
    st.subheader("Educational Next Steps")
    st.write("Review the original laboratory report, verify reference intervals with the laboratory, and discuss symptoms and results with a qualified healthcare professional.")
    st.warning("MediNova is a presentation/learning demo. Thresholds shown are simplified examples, not validated clinical rules. This page is not a diagnosis and should not guide treatment.")
    st.subheader("Save Report as Image")
    def esc(v):
        return str(v).replace("&","&amp;").replace("<","&lt;").replace(">","&gt;").replace('"',"&quot;")
    symptom_txt=", ".join(d["symptoms"]) if d["symptoms"] else "None entered"
    lab_html=""
    if d["hb"] is not None: lab_html+=f"<tr><td>Hemoglobin</td><td>{d['hb']}</td><td>g/dL</td><td>12–16</td></tr>"
    if d["mcv"] is not None: lab_html+=f"<tr><td>MCV</td><td>{d['mcv']}</td><td>fL</td><td>80–100</td></tr>"
    if d["ferritin"] is not None: lab_html+=f"<tr><td>Ferritin</td><td>{d['ferritin']}</td><td>ng/mL</td><td>15–150</td></tr>"
    evidence_html="".join(f'<div class="evidence-card"><div class="evidence-name">{esc(i[0])}</div><div class="evidence-value">{esc(i[1])} {esc(i[2])}</div><div class="evidence-status">{esc(i[3])}</div></div>' for i in a["evidence"])
    report=f"""<div id="reportCapture" style="font-family:Arial,sans-serif;background:#F5F7F5;padding:22px;border-radius:18px"><div style="background:#153D36;padding:22px;border-radius:16px;color:white"><h1 style="color:white;margin:0">MediNova</h1><p style="color:#DCEFE7;margin:6px 0 0">Medical Data Insights • Educational Report</p></div>
    <div style="background:white;border:1px solid #E2E9E4;padding:18px;border-radius:16px;margin-top:14px"><h2 style="color:#153D36;margin-top:0">Patient Overview</h2><p><b>Patient:</b> {esc(d['name'])}</p><p><b>Age:</b> {esc(d['age'])}</p><p><b>Sex:</b> {esc(d['sex'])}</p><p><b>Specialty:</b> {esc(d['specialty'])}</p><p><b>Date:</b> {esc(d['created_at'])}</p></div>
    <div style="background:#153D36;padding:20px;border-radius:16px;margin-top:14px"><div style="color:#DCEFE7;font-size:13px">MAIN EDUCATIONAL FINDING</div><h2 style="color:white;margin:10px 0">{esc(a['pattern'])}</h2><p style="color:#DCEFE7">{esc(a['summary'])}</p></div>
    <div style="background:white;padding:18px;border-radius:16px;margin-top:14px;border:1px solid #E2E9E4"><h2 style="color:#153D36;margin-top:0">Evidence Indicators</h2><div style="display:flex;flex-wrap:wrap;gap:10px">{evidence_html if evidence_html else '<p>No flagged values in the demo.</p>'}</div></div>
    <div style="background:white;padding:18px;border-radius:16px;margin-top:14px;border:1px solid #E2E9E4"><h2 style="color:#153D36;margin-top:0">Laboratory Values</h2><table style="width:100%;border-collapse:collapse"><thead><tr style="background:#DCEFE7"><th style="padding:10px;text-align:left">Test</th><th style="padding:10px;text-align:left">Value</th><th style="padding:10px;text-align:left">Unit</th><th style="padding:10px;text-align:left">Demo Reference</th></tr></thead><tbody>{lab_html}</tbody></table></div>
    <div style="background:white;padding:18px;border-radius:16px;margin-top:14px;border:1px solid #E2E9E4"><h2 style="color:#153D36;margin-top:0">Symptoms</h2><p>{esc(symptom_txt)}</p><h3 style="color:#153D36">Additional Notes</h3><p>{esc(d['notes'] or 'None')}</p></div>
    <div style="background:#FFF5D9;padding:18px;border-radius:16px;margin-top:14px"><h3 style="color:#796323;margin-top:0">Educational Disclaimer</h3><p style="color:#796323">MediNova is a presentation/learning demo. Thresholds are simplified examples, not validated clinical rules. This report is not a diagnosis and should not guide treatment.</p></div></div>"""
    html=f"""<!doctype html><html><head><script src="https://cdnjs.cloudflare.com/ajax/libs/html2canvas/1.4.1/html2canvas.min.js"></script><style>body{{font-family:Arial;background:#F5F7F5}}.evidence-card{{background:#F5F7F5;border:1px solid #E2E9E4;border-radius:14px;padding:12px;flex:1;min-width:140px}}.evidence-name{{color:#718079;font-size:13px}}.evidence-value{{color:#153D36;font-size:22px;font-weight:bold;margin:8px 0}}.evidence-status{{color:#C74756;font-size:12px}}table,th,td{{border:1px solid #E2E9E4}}button{{background:#153D36;color:white;border:0;border-radius:10px;padding:12px 18px;font-weight:bold;cursor:pointer;margin-bottom:12px}}</style></head><body><button onclick="saveImage()">📷 Save Report as PNG</button>{report}<script>async function saveImage(){{const el=document.getElementById('reportCapture');const canvas=await html2canvas(el,{{scale:2,backgroundColor:'#F5F7F5',useCORS:true}});const link=document.createElement('a');link.download='MediNova_Report.png';link.href=canvas.toDataURL('image/png');link.click();}}</script></body></html>"""
    components.html(html,height=1150,scrolling=True)
    st.markdown("---")
    q,r=st.columns(2)
    if q.button("← Edit Patient Data",use_container_width=True): st.session_state.page="New Analysis"; st.rerun()
    if r.button("＋ New Analysis",use_container_width=True): st.session_state.patient_data=None; st.session_state.analysis=None; st.session_state.page="New Analysis"; st.rerun()

if st.session_state.page=="Dashboard": dashboard_page()
elif st.session_state.page=="New Analysis": new_analysis_page()
elif st.session_state.page=="Results & Reports": results_page()
