import streamlit as st
import time
results = st.session_state.get("results", {})
patient_name = st.session_state.get("patient_name", "Patient")

st.set_page_config(
    page_title="AI Doctor",
    page_icon="👨‍⚕️",
    layout="wide"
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

h1,h2,h3,h4,p,label{
    color:#222222 !important;
}

.card{
    background:#FFF4EC;
    padding:25px;
    border-radius:20px;
    box-shadow:0px 8px 18px rgba(0,0,0,.08);
}

/* ---------------- BUTTONS ---------------- */

div.stButton > button{
    background:#151B2D !important;
    color:#FFFFFF !important;
    border:none !important;
    border-radius:18px !important;
    height:55px !important;
    font-size:18px !important;
    font-weight:bold !important;
    width:100% !important;
}

/* Force Streamlit button text */
div.stButton > button,
div.stButton > button *,
div.stButton > button p,
div.stButton > button span,
div.stButton > button div,
div.stButton > button svg{
    color:#FFFFFF !important;
    fill:#FFFFFF !important;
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



</style>
""",unsafe_allow_html=True)

# ---------------- HEADER ---------------- #

st.title("👨‍⚕️ AI Doctor")

st.write(
"Granite AI has analyzed your health report."
)

st.divider()

# ---------------- SUMMARY ---------------- #

st.subheader("🩺 Doctor Summary")

heart = str(results.get("heart", "")).lower()
diabetes = str(results.get("diabetes", "")).lower()
kidney = str(results.get("kidney", "")).lower()
hypertension = str(results.get("hypertension", "")).lower()

st.write(f"### Patient: {patient_name}")

summary = []

if "high" in heart:
    summary.append("❤️ High risk of Heart Disease detected.")

if "high" in diabetes:
    summary.append("🩸 High risk of Diabetes detected.")

if "high" in kidney:
    summary.append("🫘 Possible Kidney Disease detected.")

if "high" in hypertension:
    summary.append("🩺 High risk of Hypertension detected.")

if len(summary) == 0:
    summary.append(
        "✅ No major health risks detected. Continue maintaining a healthy lifestyle."
    )

for line in summary:
    st.info(line)

# ---------------- RECOMMENDATIONS ---------------- #

c1,c2=st.columns(2)

with c1:

    st.markdown('<div class="card">', unsafe_allow_html=True)

    st.subheader("🥗 Lifestyle Advice")

    if "high" in diabetes:
        st.success("Reduce sugar intake and monitor blood glucose regularly.")

    if "high" in heart:
        st.success("Exercise regularly and follow a heart-healthy diet.")

    if "high" in kidney:
        st.success("Drink adequate water and avoid excessive salt.")

    if "high" in hypertension:
        st.success("Reduce sodium intake and monitor blood pressure regularly.")

    if len(summary) == 1 and "No major" in summary[0]:
        st.success("Maintain a balanced diet, regular exercise, proper sleep and yearly health checkups.")

    st.markdown("</div>", unsafe_allow_html=True)
with c2:

    st.markdown('<div class="card">', unsafe_allow_html=True)

    st.subheader("💊 Medical Advice")

    st.success("Consult a physician for confirmation.")
    st.success("Continue regular health checkups.")
    st.success("Follow prescribed medication if applicable.")
    st.success("Maintain a healthy BMI.")
    st.success("Repeat screening every 6–12 months.")

    st.markdown("</div>", unsafe_allow_html=True)
st.write("")

# ---------------- AI Confidence ---------------- #

st.subheader("🤖 Granite AI Confidence")

st.progress(100)

st.success("IBM watsonx.ai Prediction Completed")

st.divider()

# ---------------- BUTTONS ---------------- #

col1,col2,col3=st.columns(3)

with col1:

    if st.button("📊 Dashboard"):

        st.switch_page("pages/2_Dashboard.py")

with col2:

    if st.button("📜 History"):

        st.switch_page("pages/4_History.py")

with col3:

    if st.button("⬇ Download Summary"):

        st.success("PDF Download will be added in the final step.")