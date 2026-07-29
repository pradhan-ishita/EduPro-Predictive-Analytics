import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import sys
from pathlib import Path

# -----------------------------
# Import project modules
# -----------------------------
sys.path.append(str(Path(__file__).resolve().parents[2] / "src"))

from feature_builder import build_features
from app_utils import load_model

# -----------------------------
# Page Config
# -----------------------------
st.set_page_config(
    page_title="Scenario Simulator",
    page_icon="🎯",
    layout="wide"
)

model = load_model()

# -----------------------------
# CSS
# -----------------------------
st.markdown("""
<style>

.hero{
padding:30px;
border-radius:18px;
background:linear-gradient(90deg,#0f172a,#2563eb,#38bdf8);
color:white;
margin-bottom:20px;
}

.metric-card{
background:white;
padding:15px;
border-radius:15px;
box-shadow:0 5px 15px rgba(0,0,0,.08);
}

</style>
""", unsafe_allow_html=True)

# -----------------------------
# Header
# -----------------------------
st.markdown("""
<div class="hero">

<h1>🎯 Revenue Scenario Simulator</h1>

<p>
Experiment with different course settings and instantly see
how they affect predicted revenue.
</p>

</div>
""", unsafe_allow_html=True)

# -----------------------------
# Input Layout
# -----------------------------
left, right = st.columns(2)

with left:

    st.subheader("📚 Course Details")

    is_paid = st.selectbox(
        "Course Type",
        [1,0],
        format_func=lambda x:"Paid" if x else "Free"
    )

    price = st.slider(
        "Course Price ($)",
        0,
        500,
        80
    )

    subscribers = st.slider(
        "Subscribers",
        0,
        200000,
        10000
    )

    reviews = st.slider(
        "Reviews",
        0,
        50000,
        500
    )

    lectures = st.slider(
        "Lectures",
        1,
        500,
        50
    )

    duration = st.slider(
        "Duration (Hours)",
        1.0,
        80.0,
        10.0
    )

with right:

    st.subheader("👨‍🏫 Instructor Details")

    subject = st.selectbox(
        "Subject",
        [
            "Business Finance",
            "Graphic Design",
            "Musical Instruments",
            "Web Development"
        ]
    )

    level = st.selectbox(
        "Level",
        [
            "All Levels",
            "Beginner Level",
            "Intermediate Level",
            "Expert Level"
        ]
    )

    expertise = st.selectbox(
        "Expertise",
        [
            "Beginner",
            "Intermediate",
            "Advanced",
            "Expert"
        ]
    )

    experience = st.slider(
        "Years of Experience",
        0,
        25,
        5
    )

    rating = st.slider(
        "Teacher Rating",
        1.0,
        5.0,
        4.5,
        0.1
    )

    discount = st.slider(
        "Discount ($)",
        0,
        200,
        10
    )

    enrollments = st.slider(
        "Expected Enrollments",
        0,
        50000,
        1000
    )

# -----------------------------
# Predict
# -----------------------------
if st.button("🚀 Simulate Revenue", use_container_width=True):

    baseline = {
        "is_paid":[1],
        "price":[50],
        "num_subscribers":[5000],
        "num_reviews":[250],
        "num_lectures":[30],
        "level":["Beginner Level"],
        "content_duration":[8],
        "subject":["Web Development"],
        "Expertise":["Intermediate"],
        "YearsOfExperience":[3],
        "TeacherRating":[4.2],
        "Discount":[5],
        "Enrollments":[500]
    }

    scenario = {
        "is_paid":[is_paid],
        "price":[price],
        "num_subscribers":[subscribers],
        "num_reviews":[reviews],
        "num_lectures":[lectures],
        "level":[level],
        "content_duration":[duration],
        "subject":[subject],
        "Expertise":[expertise],
        "YearsOfExperience":[experience],
        "TeacherRating":[rating],
        "Discount":[discount],
        "Enrollments":[enrollments]
    }

    baseline_df = build_features(pd.DataFrame(baseline))
    scenario_df = build_features(pd.DataFrame(scenario))

    baseline_prediction = model.predict(baseline_df)[0]
    scenario_prediction = model.predict(scenario_df)[0]

    improvement = scenario_prediction - baseline_prediction
    percent = (improvement / baseline_prediction) * 100 if baseline_prediction != 0 else 0

    st.divider()

    c1,c2,c3 = st.columns(3)

    c1.metric(
        "Baseline Revenue",
        f"${baseline_prediction:,.0f}"
    )

    c2.metric(
        "Scenario Revenue",
        f"${scenario_prediction:,.0f}"
    )

    c3.metric(
        "Revenue Change",
        f"${improvement:,.0f}",
        f"{percent:.1f}%"
    )

    st.divider()

    fig = go.Figure()

    fig.add_trace(go.Bar(
        x=["Baseline","Scenario"],
        y=[baseline_prediction,scenario_prediction],
        text=[
            f"${baseline_prediction:,.0f}",
            f"${scenario_prediction:,.0f}"
        ],
        textposition="outside"
    ))

    fig.update_layout(
        title="Revenue Comparison",
        height=500
    )

    st.plotly_chart(fig,use_container_width=True)

    st.subheader("🤖 AI Recommendation")

    if improvement > 0:

        st.success(f"""
Increasing these settings is predicted to improve revenue by **{percent:.2f}%**.

Main drivers include:

- Higher course quality
- Better instructor rating
- More enrollments
- Improved pricing strategy
""")

    elif improvement < 0:

        st.error(f"""
The current scenario reduces expected revenue by **{abs(percent):.2f}%**.

Consider:

- Lowering the discount
- Increasing teacher rating
- Increasing subscribers
- Improving course quality
""")

    else:

        st.info("The scenario produces approximately the same revenue.")

    st.subheader("Scenario Summary")

    summary = pd.DataFrame({
        "Feature":[
            "Price",
            "Subscribers",
            "Reviews",
            "Lectures",
            "Duration",
            "Rating",
            "Enrollments"
        ],
        "Value":[
            price,
            subscribers,
            reviews,
            lectures,
            duration,
            rating,
            enrollments
        ]
    })

    st.dataframe(summary, use_container_width=True)