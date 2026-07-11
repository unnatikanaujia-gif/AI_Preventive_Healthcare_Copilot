import streamlit as st
import datetime
from utils.pdf_generator import generate_pdf

st.set_page_config(
    page_title="AI Health Dashboard",
    page_icon="📊",
    layout="wide"
)
# =====================================================
# GET RESULTS
# =====================================================

results = st.session_state.get("results", {})

patient_name = st.session_state.get(
    "patient_name",
    "Patient"
)

health_data = st.session_state.get(
    "health_data",
    {}
)
    

# ---------------- CSS ---------------- #

st.markdown("""
<style>

.stApp{
    background:#F5E8D8;
}

.block-container{
    padding-top:2rem;
}

h1,h2,h3,h4,p{
    color:#222222 !important;
}

.card{
    background:#FFF4EC;
    padding:22px;
    border-radius:20px;
    box-shadow:0px 8px 18px rgba(0,0,0,.08);
    text-align:center;
}

.score{
    font-size:60px;
    font-weight:bold;
    color:#2E8B57;
}

.big{
    font-size:28px;
    font-weight:bold;
}

/* ---------------- BUTTONS ---------------- */

/* ================= BUTTONS ================= */

div.stButton > button {
    background-color: #151B2D !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 18px !important;
    height: 55px !important;
    width: 100% !important;
    font-size: 18px !important;
    font-weight: 700 !important;
    opacity: 1 !important;
}

/* Force ALL text inside button to white */
div.stButton > button,
div.stButton > button span,
div.stButton > button p,
div.stButton > button div,
div.stButton > button label,
div.stButton > button * {
    color: #FFFFFF !important;
    fill: #FFFFFF !important;
    opacity: 1 !important;
}

/* Button hover */
div.stButton > button:hover {
    background-color: #232B45 !important;
    color: #FFFFFF !important;
}

/* Button focus */
div.stButton > button:focus {
    color: #FFFFFF !important;

}
/* ================= SIDEBAR ================= */

/* Sidebar background */
section[data-testid="stSidebar"]{
    background:#151B2D !important;
}

/* All sidebar text */
section[data-testid="stSidebar"] *{
    color:#FFFFFF !important;
}

/* Navigation page names */
section[data-testid="stSidebarNav"] span{
    color:#FFFFFF !important;
    font-weight:600 !important;
}

/* Selected page */
section[data-testid="stSidebarNav"] li[data-selected="true"]{
    background:#F8C8DC !important;
    border-radius:12px !important;
}

/* Selected page text */
section[data-testid="stSidebarNav"] li[data-selected="true"] span{
    color:#151B2D !important;
}

/* Hover */
section[data-testid="stSidebarNav"] li:hover{
    background:#2D3245 !important;
    border-radius:12px !important;
}

/* Collapse button */
button[kind="header"] svg{
    fill:white !important;
}
/* ===== DOWNLOAD BUTTON ===== */

div[data-testid="stDownloadButton"] > button {
    background: #151B2D !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 18px !important;
    font-weight: 700 !important;
}

div[data-testid="stDownloadButton"] > button * {
    color: #FFFFFF !important;
    fill: #FFFFFF !important;
    opacity: 1 !important;
}

div[data-testid="stDownloadButton"] > button:hover {
    background: #232B45 !important;
    color: #FFFFFF !important;
}

</style>
""",unsafe_allow_html=True)

# ---------------- TITLE ---------------- #

st.title("📊 AI Health Dashboard")

st.write("Your AI health analysis has been completed successfully.")

st.divider()

# ---------------- HEALTH SCORE ---------------- #

score = 100

for disease in results.values():

    disease = str(disease).lower()

    if "high" in disease or disease=="1":

        score -= 25

    elif "medium" in disease:

        score -= 15

    elif "low" in disease:

        score -= 5

score=max(score,0)

if score>=80:

    risk="🟢 Low Risk"

elif score>=60:

    risk="🟡 Medium Risk"

else:

    risk="🔴 High Risk"

st.markdown(f"""
<div class="card">

<h2>Overall Health Score</h2>

<div class="score">

{score}/100

</div>

<h3>

{risk}

</h3>

</div>
""",unsafe_allow_html=True)

st.write("")

# ---------------- RESULTS ---------------- #

col1,col2=st.columns(2)

with col1:

    st.success(
    f"❤️ Heart Disease : {results.get('heart','Pending')}"
)

    st.error(
    f"🩸 Diabetes : {results.get('diabetes','Pending')}"
)

with col2:

    st.warning(
    f"🫘 Kidney Disease : {results.get('kidney','Pending')}"
)
    st.success(
    f"🩺 Hypertension : {results.get('hypertension','Pending')}"
)

st.divider()

# ---------------- SUMMARY ---------------- #

st.markdown("""
<div class="card">

<h2>🤖 AI Doctor Summary</h2>

<p>

Patient shows a significantly elevated risk of Diabetes.

Heart Disease, Kidney Disease and Hypertension are currently within acceptable limits.

Lifestyle modifications, regular exercise, healthy diet and routine blood sugar monitoring are recommended.

</p>

</div>
""",unsafe_allow_html=True)

st.write("")

# ---------------- RECOMMENDATIONS ---------------- #

st.markdown("""
<div class="card">

<h2>💊 Recommendations</h2>

✔ Exercise at least 30 minutes daily

<br><br>

✔ Reduce sugar intake

<br><br>

✔ Drink 2-3 litres of water

<br><br>

✔ Maintain healthy body weight

<br><br>

✔ Schedule routine medical check-ups

</div>
""",unsafe_allow_html=True)

st.write("")

# ---------------- BUTTONS ---------------- #

c1,c2,c3=st.columns(3)

with c1:

    if st.button("🏠 Home"):

        st.switch_page("app.py")

with c2:

    if st.button("📜 History"):

        st.switch_page("pages/3_History.py")

with c3:

    

     if st.button("📄 Download Report"):

        generate_pdf(
            "Health_Report.pdf",
            patient_name,
            results,
            score
        )

        with open("Health_Report.pdf", "rb") as pdf:

            st.download_button(
                "⬇ Download PDF",
                data=pdf,
                file_name="Health_Report.pdf",
                mime="application/pdf"
            ) 