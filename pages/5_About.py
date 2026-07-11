import streamlit as st

st.set_page_config(
    page_title="About",
    page_icon="ℹ️",
    layout="wide"
)


st.markdown("""

<style>
.card h2,
.card h3,
.card p,
.card li,
.card ul{
    color:#222222 !important;
}

.stApp{
background:#F5E8D8;
}

h1,h2,h3,p{
color:#222222 !important;
}

.card{
background:#FFF4EC;
padding:25px;
border-radius:20px;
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

st.title("ℹ️ About Project")

st.markdown("""
<div class="card">

<h2 style="color:#222222;">🩺 AI Preventive Healthcare Copilot</h2>

<h3 style="color:#222222;">Developed using:</h3>

<ul style="color:#222222;">
<li>IBM watsonx.ai</li>
<li>IBM AutoAI</li>
<li>IBM Granite</li>
<li>Streamlit</li>
<li>SQLite</li>
<li>Python</li>
</ul>

<h3 style="color:#222222;">Features</h3>

<ul style="color:#222222;">
<li>AI Health Risk Prediction</li>
<li>Medical Report Upload</li>
<li>AI Doctor Summary</li>
<li>Patient History</li>
<li>Dashboard Analytics</li>
</ul>

</div>
""", unsafe_allow_html=True)