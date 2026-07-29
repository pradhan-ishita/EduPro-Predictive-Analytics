import streamlit as st

# ==========================
# HERO SECTION
# ==========================

st.markdown("""
<div style="
background: linear-gradient(135deg,#2563EB,#1E40AF);
padding:45px;
border-radius:20px;
text-align:center;
margin-bottom:30px;
box-shadow:0 10px 30px rgba(37,99,235,.25);
">
<h1 style="color:white;font-size:42px;margin-bottom:10px;">
🎓 EduPro Predictive Analytics
</h1>

<p style="color:#E5E7EB;font-size:20px;">
Predict Online Course Revenue using Machine Learning and Business Intelligence
</p>

</div>
""", unsafe_allow_html=True)

# ==========================
# KPI CARDS
# ==========================

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("📚 Courses", "3,678")

with col2:
    st.metric("👨‍🏫 Teachers", "3,672")

with col3:
    st.metric("🤖 Models", "5")

with col4:
    st.metric("🎯 Accuracy", "98.81%")

st.markdown("<br>", unsafe_allow_html=True)

# ==========================
# FEATURES
# ==========================

st.subheader("🚀 Why Choose EduPro?")

c1, c2, c3 = st.columns(3)

with c1:
    with st.container(border=True):
        st.markdown("## 📊")
        st.markdown("### Interactive Dashboard")
        st.write(
            "Visualize revenue trends, teacher performance and course insights using interactive charts."
        )

with c2:
    with st.container(border=True):
        st.markdown("## 🔮")
        st.markdown("### Revenue Prediction")
        st.write(
            "Predict the expected revenue of an online course using a trained Gradient Boosting model."
        )

with c3:
    with st.container(border=True):
        st.markdown("## 📈")
        st.markdown("### Model Analytics")
        st.write(
            "Evaluate model performance using R², RMSE, MAE and feature importance."
        )

st.markdown("<br>", unsafe_allow_html=True)

# ==========================
# WORKFLOW
# ==========================

st.subheader("⚙️ Machine Learning Workflow")

workflow_col1, workflow_col2 = st.columns([2, 3])

with workflow_col1:
    st.code(
        """
Raw Data
      │
      ▼
Data Cleaning
      │
      ▼
Feature Engineering
      │
      ▼
Model Training
      │
      ▼
Gradient Boosting
      │
      ▼
Revenue Prediction
""",
        language="text",
    )

with workflow_col2:
    st.info(
        """
### Project Highlights

✅ End-to-End Machine Learning Pipeline

✅ Feature Engineering

✅ Interactive Analytics Dashboard

✅ Revenue Prediction

✅ Model Performance Evaluation

✅ Modern Streamlit Interface
"""
    )

st.markdown("<br>", unsafe_allow_html=True)

# ==========================
# GET STARTED
# ==========================

st.success(
    "🚀 Use the navigation menu on the left to explore the Dashboard, Prediction, Model Performance and About pages."
)