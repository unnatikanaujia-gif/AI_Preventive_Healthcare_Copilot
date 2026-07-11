import streamlit as st
import time
from backend import predict_all
from database import save_history

st.set_page_config(
    page_title="AI Health Check",
    page_icon="🩺",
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
padding-bottom:2rem;
}

h1,h2,h3,h4,label,p{
color:#222222 !important;
}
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
.card{
background:#FFF4EC;
padding:22px;
border-radius:18px;
box-shadow:0px 8px 18px rgba(0,0,0,.08);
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

st.title("🩺 AI Health Screening")

st.write(
"Complete the health questionnaire below. AI will automatically analyze all four diseases."
)

st.divider()

# =====================================================
# PERSONAL INFORMATION
# =====================================================

st.subheader("👤 Personal Information")

c1,c2=st.columns(2)

with c1:

    full_name=st.text_input("Full Name")

    age=st.number_input(
        "Age",
        1,
        120,
        25
    )

    gender=st.selectbox(
        "Gender",
        [
            "Male",
            "Female"
        ]
    )

with c2:

    height=st.number_input(
        "Height (cm)",
        100,
        230,
        170
    )

    weight=st.number_input(
        "Weight (kg)",
        20,
        200,
        70
    )

    bmi=round(weight/((height/100)**2),2)

    st.metric(
        "BMI",
        bmi
    )

st.divider()

# =====================================================
# VITALS
# =====================================================

st.subheader("🩺 Vital Signs")

c1,c2=st.columns(2)

with c1:

    blood_pressure=st.number_input(
        "Blood Pressure",
        50,
        250,
        120
    )

    glucose=st.number_input(
        "Glucose",
        50,
        400,
        100
    )

    cholesterol=st.number_input(
        "Cholesterol",
        50,
        600,
        180
    )

with c2:

    heart_rate=st.number_input(
        "Heart Rate",
        40,
        220,
        72
    )

    pregnancies=0

    if gender=="Female":

        pregnancies=st.number_input(
            "Pregnancies",
            0,
            20,
            0
        )

    insulin=st.number_input(
        "Insulin",
        0,
        900,
        80
    )

    skin_thickness=st.number_input(
        "Skin Thickness",
        0,
        100,
        20
    )

    diabetes_pedigree=st.number_input(
        "Diabetes Pedigree Function",
        0.0,
        3.0,
        0.5
    )

st.divider()
# =====================================================
# HEART HEALTH
# =====================================================

st.subheader("❤️ Heart Disease Parameters")

c1,c2=st.columns(2)

with c1:

    cp=st.selectbox(
        "Chest Pain Type",
        [0,1,2,3]
    )

    exang=st.selectbox(
        "Exercise Induced Angina",
        [0,1]
    )

    trestbps=st.number_input(
        "Resting Blood Pressure",
        50,
        250,
        120
    )

    thalach=st.number_input(
        "Maximum Heart Rate",
                40,
        250,
        150
    )

    oldpeak=st.number_input(
        "Old Peak",
        0.0,
        10.0,
        1.0
    )

with c2:

    sex=1 if gender=="Male" else 0

    ca=st.selectbox(
        "Major Vessels (CA)",
        [0,1,2,3]
    )

    fbs=st.selectbox(
        "Fasting Blood Sugar >120",
        [0,1]
    )

    restecg=st.selectbox(
        "Rest ECG",
        [0,1,2]
    )

    slope=st.selectbox(
        "ST Slope",
        [0,1,2]
    )

    thal=st.selectbox(
        "Thalassemia",
        [0,1,2,3]
    )

st.divider()

# =====================================================
# KIDNEY HEALTH
# =====================================================

st.subheader("🫘 Kidney Disease Parameters")

c1,c2=st.columns(2)

with c1:

    bu=st.number_input(
        "Blood Urea",
        1,
        300,
        25
    )

    sc=st.number_input(
        "Serum Creatinine",
        0.0,
        20.0,
        1.2
    )

    hemo=st.number_input(
        "Hemoglobin",
        1.0,
        25.0,
        14.0
    )

    sod=st.number_input(
        "Sodium",
        100,
        180,
        140
    )

with c2:

    pot=st.number_input(
        "Potassium",
        1.0,
        10.0,
        4.5
    )

    sg=st.number_input(
        "Specific Gravity",
        1.000,
        1.030,
        1.020,
        format="%.3f"
    )

    al=st.number_input(
        "Albumin",
        0,
        5,
        0
    )

    su=st.number_input(
        "Sugar",
        0,
        5,
        0
    )

    htn=st.selectbox(
        "Hypertension History",
        [0,1]
    )

    rbc=st.selectbox(
        "Red Blood Cells",
        [0,1]
    )

    rbcc=st.number_input(
        "RBC Count",
        1.0,
        10.0,
        5.0
    )

    wbcc=st.number_input(
        "WBC Count",
        1000,
        20000,
        8000
    )

st.divider()
# =====================================================
# LIFESTYLE
# =====================================================

st.subheader("🌿 Lifestyle & Medical History")

c1,c2=st.columns(2)

with c1:

    smoking_status = st.selectbox(
        "Smoking Status",
        ["No","Yes"]
    )

    exercise_level = st.selectbox(
        "Exercise Level",
        ["Low","Moderate","High"]
    )

    family_history = st.selectbox(
        "Family History",
        ["No","Yes"]
    )

    medication = st.selectbox(
        "Currently Taking Medication",
        ["No","Yes"]
    )

with c2:

    sleep_duration = st.slider(
        "Sleep Duration (hours)",
        3,
        12,
        7
    )

    salt_intake = st.selectbox(
        "Salt Intake",
        ["Low","Medium","High"]
    )

    stress_score = st.slider(
        "Stress Score",
        1,
        10,
        5
    )

    bp_history = st.selectbox(
        "Previous BP History",
        ["No","Yes"]
    )

st.divider()

# =====================================================
# MEDICAL REPORT
# =====================================================

st.subheader("📄 Upload Medical Report (Optional)")

uploaded_file = st.file_uploader(
    "Choose PDF Report",
    type=["pdf"]
)

st.divider()

# =====================================================
# ANALYZE
# =====================================================

if st.button("🤖 Analyze My Health"):

    with st.spinner("Running IBM AI Models..."):

        data = {

            # Diabetes
            "age": age,
            "blood_pressure": blood_pressure,
            "bmi": bmi,
            "diabetes_pedigree": diabetes_pedigree,
            "glucose": glucose,
            "insulin": insulin,
            "pregnancies": pregnancies,
            "skin_thickness": skin_thickness,

            # Heart
            "ca": ca,
            "chol": cholesterol,
            "cp": cp,
            "exang": exang,
            "fbs": fbs,
            "oldpeak": oldpeak,
            "restecg": restecg,
            "sex": sex,
            "slope": slope,
            "thal": thal,
            "thalach": thalach,
            "trestbps": trestbps,

            # Kidney
            "al": al,
            "bp": blood_pressure,
            "bu": bu,
            "hemo": hemo,
            "htn": htn,
            "pot": pot,
            "rbc": rbc,
            "rbcc": rbcc,
            "sc": sc,
            "sg": sg,
            "sod": sod,
            "su": su,
            "wbcc": wbcc,

            # Hypertension
            "bp_history": 1 if bp_history == "Yes" else 0,
            "exercise_level": exercise_level,
            "family_history": 1 if family_history == "Yes" else 0,
            "medication": 1 if medication == "Yes" else 0,
            "salt_intake": salt_intake,
            "sleep_duration": sleep_duration,
            "smoking_status": 1 if smoking_status == "Yes" else 0,
            "stress_score": stress_score

        }

        try:

            results = predict_all(data)
            

            st.session_state["patient_name"] = full_name
            st.session_state["results"] = results
            st.session_state["health_data"] = data

            score = 100

            summary = "AI Health Screening Completed"

            save_history(

                full_name,

                str(results.get("diabetes", "")),

                str(results.get("heart", "")),

                str(results.get("kidney", "")),

                str(results.get("hypertension", "")),

                score,

                summary

)
            st.success("✅ Analysis Completed Successfully!")

            time.sleep(1.5)

            st.switch_page("pages/2_Dashboard.py")

        except Exception as e:

            st.error(f"Prediction Failed: {e}")