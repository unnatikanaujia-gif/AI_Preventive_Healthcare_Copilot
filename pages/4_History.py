import streamlit as st
import sqlite3
import pandas as pd
import datetime

st.set_page_config(
    page_title="Patient History",
    page_icon="📜",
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
    padding:20px;
    border-radius:20px;
    box-shadow:0px 8px 18px rgba(0,0,0,.08);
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

st.title("📜 Patient History")

st.write("View all previous AI health analyses.")

st.divider()
# ====================================================
# SAVE CURRENT RESULT
# ====================================================

if "results" in st.session_state:

    current = {

        "patient_name": st.session_state.get(
            "patient_name",
            "Patient"
        ),

        "date": datetime.datetime.now().strftime(
            "%d-%m-%Y %H:%M"
        ),

        "heart": st.session_state["results"].get(
            "heart",
            ""
        ),

        "diabetes": st.session_state["results"].get(
            "diabetes",
            ""
        ),

        "kidney": st.session_state["results"].get(
            "kidney",
            ""
        ),

        "hypertension": st.session_state["results"].get(
            "hypertension",
            ""
        )

    }

# ---------------- DATABASE ---------------- #

try:

    conn = sqlite3.connect("database/patient_history.db")

    df = pd.read_sql_query(
        "SELECT * FROM history",
        conn
    )

    conn.close()

except:

    df = pd.DataFrame()

# ---------------- SEARCH ---------------- #

search = st.text_input(
    "🔍 Search by Patient Name"
)

if search != "":

    if "patient_name" in df.columns:

     df = df[
        df["patient_name"].str.contains(
            search,
            case=False,
            na=False
        )
    ]

# ---------------- TABLE ---------------- #

if len(df)==0:

    st.info("No previous records found.")

else:

    st.subheader("📋 Previous Health Reports")

st.dataframe(
    df.sort_values(
        by="date",
        ascending=False
    ),
    use_container_width=True
)

st.write("")

# ---------------- BUTTONS ---------------- #

c1,c2,c3=st.columns(3)

with c1:

    if st.button("🏠 Home"):

        st.switch_page("app.py")

with c2:

    if st.button("📊 Dashboard"):

        st.switch_page("pages/2_Dashboard.py")

with c3:

    if st.button("👨‍⚕️ AI Doctor"):

        st.switch_page("pages/3_AI_Doctor.py")