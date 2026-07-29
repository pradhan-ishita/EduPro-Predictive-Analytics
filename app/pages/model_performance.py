import streamlit as st
import pandas as pd
import joblib
from pathlib import Path
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

import sys
sys.path.append(str(Path(__file__).resolve().parents[2] / "src"))

from feature_builder import build_features



st.title("📈 Model Performance")
st.markdown("---")

# -----------------------------
# Load Dataset
# -----------------------------

DATA_PATH = Path("data/processed/featured_dataset.csv")
MODEL_PATH = Path("models/best_model.pkl")

df = pd.read_csv(DATA_PATH)

BASE_FEATURES = [
    "is_paid",
    "price",
    "num_subscribers",
    "num_reviews",
    "num_lectures",
    "level",
    "content_duration",
    "subject",
    "Expertise",
    "YearsOfExperience",
    "TeacherRating",
    "Discount",
    "Enrollments"
]

TARGET = "Revenue"

X = df[BASE_FEATURES].copy()
X = build_features(X)

y = df[TARGET]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42
)

model = joblib.load(MODEL_PATH)

pred = model.predict(X_test)

mae = mean_absolute_error(y_test, pred)
rmse = mean_squared_error(y_test, pred) ** 0.5
r2 = r2_score(y_test, pred)

# -----------------------------
# KPI Cards
# -----------------------------

c1, c2, c3, c4 = st.columns(4)

c1.metric("🏆 Best Model", "Gradient Boosting")
c2.metric("📈 R² Score", f"{r2:.4f}")
c3.metric("📉 MAE", f"{mae:,.2f}")
c4.metric("📊 RMSE", f"{rmse:,.2f}")

st.markdown("---")

# -----------------------------
# Actual vs Predicted
# -----------------------------

st.subheader("Actual vs Predicted")

fig, ax = plt.subplots(figsize=(7,6))

ax.scatter(
    y_test,
    pred,
    alpha=0.7
)

ax.plot(
    [y_test.min(), y_test.max()],
    [y_test.min(), y_test.max()],
    color="red"
)

ax.set_xlabel("Actual Revenue")
ax.set_ylabel("Predicted Revenue")
ax.set_title("Actual vs Predicted")

st.pyplot(fig)

# -----------------------------
# Residual Plot
# -----------------------------

st.subheader("Residual Plot")

residuals = y_test - pred

fig, ax = plt.subplots(figsize=(7,6))

ax.scatter(
    pred,
    residuals,
    alpha=0.7
)

ax.axhline(
    y=0,
    color="red"
)

ax.set_xlabel("Predicted Revenue")
ax.set_ylabel("Residual")

st.pyplot(fig)

# -----------------------------
# Feature Importance
# -----------------------------

st.subheader("Feature Importance")

try:

    preprocessor = model.named_steps["preprocessor"]

    feature_names = preprocessor.get_feature_names_out()

    importance = model.named_steps["model"].feature_importances_

    importance_df = pd.DataFrame({
        "Feature": feature_names,
        "Importance": importance
    })

    importance_df = importance_df.sort_values(
        "Importance",
        ascending=False
    ).head(20)

    fig, ax = plt.subplots(figsize=(10,6))

    ax.barh(
        importance_df["Feature"],
        importance_df["Importance"]
    )

    ax.invert_yaxis()

    st.pyplot(fig)

except Exception as e:
    st.warning(f"Feature importance not available: {e}")

# -----------------------------
# Metrics Table
# -----------------------------

st.subheader("Performance Metrics")

metrics = pd.DataFrame({
    "Metric": ["MAE", "RMSE", "R²"],
    "Value": [mae, rmse, r2]
})

st.dataframe(metrics, use_container_width=True)