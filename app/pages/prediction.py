import streamlit as st
import pandas as pd
import sys
from pathlib import Path

# Add src folder to Python path
sys.path.append(str(Path(__file__).resolve().parents[2] / "src"))

from feature_builder import build_features
from app_utils import load_model

st.title("🔮 Revenue Prediction")

model = load_model()

st.write("Enter the course details below.")

# -----------------------------
# User Inputs
# -----------------------------

is_paid = st.selectbox(
    "Is the Course Paid?",
    [0, 1],
    format_func=lambda x: "Paid" if x == 1 else "Free"
)

price = st.number_input(
    "Course Price ($)",
    min_value=0.0,
    value=50.0
)

num_subscribers = st.number_input(
    "Number of Subscribers",
    min_value=0,
    value=1000
)

num_reviews = st.number_input(
    "Number of Reviews",
    min_value=0,
    value=100
)

num_lectures = st.number_input(
    "Number of Lectures",
    min_value=1,
    value=20
)

level = st.selectbox(
    "Course Level",
    [
        "All Levels",
        "Beginner Level",
        "Intermediate Level",
        "Expert Level"
    ]
)

content_duration = st.number_input(
    "Content Duration (Hours)",
    min_value=0.5,
    value=10.0
)

subject = st.selectbox(
    "Subject",
    [
        "Business Finance",
        "Graphic Design",
        "Musical Instruments",
        "Web Development"
    ]
)

expertise = st.selectbox(
    "Teacher Expertise",
    [
        "Beginner",
        "Intermediate",
        "Advanced",
        "Expert"
    ]
)

years_experience = st.slider(
    "Years of Experience",
    0,
    20,
    5
)

teacher_rating = st.slider(
    "Teacher Rating",
    1.0,
    5.0,
    4.5,
    0.1
)

discount = st.number_input(
    "Discount ($)",
    min_value=0.0,
    value=10.0
)

enrollments = st.number_input(
    "Expected Enrollments",
    min_value=0,
    value=500
)

# -----------------------------
# Prediction
# -----------------------------

if st.button("Predict Revenue"):

    input_df = pd.DataFrame({
        "is_paid": [is_paid],
        "price": [price],
        "num_subscribers": [num_subscribers],
        "num_reviews": [num_reviews],
        "num_lectures": [num_lectures],
        "level": [level],
        "content_duration": [content_duration],
        "subject": [subject],
        "Expertise": [expertise],
        "YearsOfExperience": [years_experience],
        "TeacherRating": [teacher_rating],
        "Discount": [discount],
        "Enrollments": [enrollments]
    })

    # Create engineered features
    input_df = build_features(input_df)

    prediction = model.predict(input_df)[0]

    st.success(f"💰 Predicted Revenue: ${prediction:,.2f}")