import streamlit as st
from pathlib import Path

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="EduPro Predictive Analytics",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -----------------------------
# Load CSS
# -----------------------------
css_file = Path(__file__).parent / "assets" / "style.css"

if css_file.exists():
    with open(css_file, "r", encoding="utf-8") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# -----------------------------
# Sidebar Branding
# -----------------------------
st.sidebar.markdown(
    """
    <div style="text-align:center; padding:20px 10px;">
        <h1 style="margin-bottom:0;color:white;">🎓 EduPro</h1>
        <p style="color:#E5E7EB; margin-top:5px;">
            Predictive Analytics
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

st.sidebar.divider()

# -----------------------------
# Navigation
# -----------------------------

pg = st.navigation(
    {
        "Application": [
            st.Page("pages/home.py", title="Home", icon="🏠"),
            st.Page("pages/dashboard.py", title="Dashboard", icon="📊"),
            st.Page("pages/prediction.py", title="Prediction", icon="🔮"),
            st.Page("pages/revenue_prediction.py", title="Revenue Prediction", icon="💰"),
            st.Page("pages/model_performance.py", title="Model Performance", icon="📈"),
            st.Page("pages/scenario_simulator.py", title="Scenario Simulator", icon="🎯"),
            st.Page("pages/business_insights.py", title="Business Insights", icon="💼"),
            st.Page("pages/about.py", title="About", icon="ℹ️"),
        ]
    }
)
st.sidebar.divider()

st.sidebar.caption("Version 1.0")

# -----------------------------
# Run Selected Page
# -----------------------------
pg.run()