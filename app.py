import streamlit as st
from database import create_user, authenticate

st.set_page_config(
    page_title="AI Preventive Healthcare Copilot",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ---------------- Session ---------------- #

if "page" not in st.session_state:
    st.session_state.page = "welcome"

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "user" not in st.session_state:
    st.session_state.user = None

# ---------------- CSS ---------------- #

st.markdown("""
<style>

/* Background */

.stApp{
    background:#F5E8D8;
}

body,
label,
small,
strong,
{
    color:#222222 !important;
}

p,
span{
    color:#222222;
}

/* Headings */

h1,h2,h3,h4,h5,h6{
    color:#3E2F2F !important;
}

/* Markdown */

[data-testid="stMarkdownContainer"]{
    color:#222222 !important;
}

/* Container */

.block-container{
    padding-top:1rem;
    padding-bottom:1rem;
}

/* Title */

.big-title{
    font-size:52px;
    font-weight:800;
    color:#3E2F2F !important;
    text-align:center;
}

/* Subtitle */

.subtitle{
    font-size:22px;
    color:#5B4B49 !important;
    text-align:center;
}

/* Card */

.card{

    background:#FFF4EC;

    color:#222222 !important;

    padding:30px;

    border-radius:25px;

    box-shadow:0px 8px 20px rgba(0,0,0,0.08);

    transition:0.3s;

}

.card *{
    color:#222222 !important;
}

.card:hover{

    transform:translateY(-6px);

}

/* ---------- Inputs ---------- */

input,
textarea{

    color:#222222 !important;

    background:white !important;

}

/* ---------- Selectbox ---------- */

/* Selected value */
.stSelectbox div[data-baseweb="select"] > div{
    background:#5B4B49 !important;
    color:white !important;
}

/* Selected text */
.stSelectbox span{
    color:white !important;
}

/* Dropdown menu */
div[role="listbox"]{
    background:#5B4B49 !important;
}

/* Dropdown options */
div[role="option"]{
    color:white !important;
    background:#5B4B49 !important;
}

/* Hover effect */
div[role="option"]:hover{
    background:#7D6E6B !important;
}

/* Buttons */

div.stButton>button{

    background:#151B2D;

    color:white !important;

    border:none;

    border-radius:30px;

    height:55px;

    font-size:20px;

    font-weight:bold;

    width:100%;

}

div.stButton>button p,
div.stButton>button span,
div.stButton>button div{

    color:white !important;

}

div.stButton>button:hover{

    background:#F7B8CF;

}
/* ================= SIDEBAR ================= */

/* Sidebar background */
[data-testid="stSidebar"]{
    background:#151B2D !important;
}

/* Sidebar page names */
[data-testid="stSidebar"] *{
    color:white !important;
}

/* Navigation buttons */
[data-testid="stSidebarNav"] span{
    color:white !important;
}

/* Selected page */
[data-testid="stSidebarNav"] li[data-selected="true"]{
    background:#F8C8DC !important;
    border-radius:12px;
}

/* Selected page text */
[data-testid="stSidebarNav"] li[data-selected="true"] span{
    color:#151B2D !important;
    font-weight:bold;
}

/* Hover */
[data-testid="stSidebarNav"] li:hover{
    background:#283655 !important;
    border-radius:12px;
}

/* Sidebar collapse arrow */
[data-testid="stSidebarCollapseButton"] svg{
    fill:white !important;
}            

</style>
""", unsafe_allow_html=True)

# ---------------- Welcome Page ---------------- #

if st.session_state.page == "welcome":

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown(
        "<div class='big-title'>🩺 AI Preventive Healthcare Copilot</div>",
        unsafe_allow_html=True
    )

    st.markdown(
        "<div class='subtitle'>Prevent Today. Live Healthier Tomorrow.</div>",
        unsafe_allow_html=True
    )

    st.write("")

    c1, c2, c3 = st.columns([1,2,1])

    with c2:

        st.markdown("""
        <div class='card'>

        <center>

        <h2>🤖 Welcome</h2>

        <p>Your AI healthcare companion can:</p>

        <br>

        ❤️ Detect Heart Disease

        <br><br>

        🩸 Detect Diabetes

        <br><br>

        🫘 Detect Kidney Disease

        <br><br>

        🩺 Detect Hypertension

        <br><br>

        Upload reports or enter health data manually.

        </center>

        </div>
        """, unsafe_allow_html=True)

        st.write("")

        if st.button("✨ Get Started"):

            st.session_state.page = "login"

            st.rerun()
            # ---------------- Login Page ---------------- #

elif st.session_state.page == "login":

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown(
        "<div class='big-title'>🔐 Welcome Back</div>",
        unsafe_allow_html=True
    )

    st.markdown(
        "<div class='subtitle'>Login or create your account</div>",
        unsafe_allow_html=True
    )

    tab1, tab2 = st.tabs(["🔑 Login", "📝 Sign Up"])

    # ---------------- LOGIN ---------------- #

    with tab1:

        st.markdown("<br>", unsafe_allow_html=True)

        email = st.text_input(
            "📧 Email",
            key="login_email"
        )

        password = st.text_input(
            "🔒 Password",
            type="password",
            key="login_password"
        )

        st.write("")

        if st.button("Login"):

            user = authenticate(email, password)

            if user:

                st.session_state.logged_in = True
                st.session_state.user = user
                st.session_state.page = "home"

                st.success("Login Successful!")

                st.rerun()

            else:

                st.error("Invalid Email or Password")

    # ---------------- SIGN UP ---------------- #

    with tab2:

        st.markdown("<br>", unsafe_allow_html=True)

        fullname = st.text_input(
            "👤 Full Name"
        )

        email = st.text_input(
            "📧 Email"
        )

        age = st.number_input(
            "🎂 Age",
            min_value=1,
            max_value=120,
            step=1
        )

        gender = st.selectbox(
            "🚻 Gender",
            [
                "Male",
                "Female",
                "Other"
            ]
        )

        password = st.text_input(
            "🔒 Password",
            type="password"
        )

        confirm = st.text_input(
            "🔒 Confirm Password",
            type="password"
        )

        st.write("")

        if st.button("Create Account"):

            if password != confirm:

                st.error("Passwords do not match.")

            else:

                created = create_user(
                    fullname,
                    email,
                    age,
                    gender,
                    password
                )

                if created:

                    st.success(
                        "Account created successfully! Please login."
                    )

                else:

                    st.error(
                        "Email already exists."
                    )

# ---------------- HOME ---------------- #

elif st.session_state.page == "home":

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown(
        f"<div class='big-title'>👋 Welcome, {st.session_state.user['fullname']}</div>",
        unsafe_allow_html=True
    )

    st.markdown(
        "<div class='subtitle'>Your AI Preventive Healthcare Copilot is ready.</div>",
        unsafe_allow_html=True
    )

    st.write("")

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("""
        <div class='card'>

        <center>

        <h2>📝 Manual Health Check</h2>

        Enter your health details and let AI analyze
        all four diseases automatically.

        </center>

        </div>
        """, unsafe_allow_html=True)

        st.write("")

        if st.button("🩺 Start Manual Check"):
             st.switch_page("pages/1_AI_Health_Check.py")

           

    with col2:

        st.markdown("""
        <div class='card'>

        <center>

        <h2>📄 Upload Medical Report</h2>

        Upload your PDF report and let AI analyze it.

        </center>

        </div>
        """, unsafe_allow_html=True)

        uploaded = st.file_uploader(
            "Upload Report",
            type=["pdf"]
        )

        if uploaded:

            st.success("Report Uploaded Successfully!")

    st.write("")

    if st.button("🚪 Logout"):

        st.session_state.logged_in = False
        st.session_state.user = None
        st.session_state.page = "welcome"

        st.rerun()