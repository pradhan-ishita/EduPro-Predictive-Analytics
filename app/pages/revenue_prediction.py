import streamlit as st
import pandas as pd
import plotly.express as px
import sys
from pathlib import Path

# ----------------------------
# Import project modules
# ----------------------------
sys.path.append(str(Path(__file__).resolve().parents[2] / "src"))

from feature_builder import build_features
from app_utils import load_model

# ----------------------------
# Page Config
# ----------------------------
st.set_page_config(
    page_title="Revenue Prediction",
    page_icon="📈",
    layout="wide"
)

# ----------------------------
# Load Model
# ----------------------------
model = load_model()

# ----------------------------
# Custom CSS
# ----------------------------
st.markdown("""
<style>
.metric-card{
background:white;
padding:20px;
border-radius:15px;
box-shadow:0 5px 15px rgba(0,0,0,.08);
}

.hero{
padding:30px;
border-radius:20px;
background:linear-gradient(90deg,#0f172a,#2563eb,#38bdf8);
color:white;
margin-bottom:20px;
}
</style>
""", unsafe_allow_html=True)

# ----------------------------
# Header
# ----------------------------
st.markdown("""
<div class="hero">
<h1>📈 Revenue Prediction Dashboard</h1>
<p>
Upload a CSV file and predict revenue for every course using the trained
Machine Learning model.
</p>
</div>
""", unsafe_allow_html=True)

# ----------------------------
# Upload CSV
# ----------------------------
uploaded_file = st.file_uploader(
    "Upload Dataset",
    type=["csv"]
)

if uploaded_file:

    df = pd.read_csv(uploaded_file)

    st.success("Dataset Loaded Successfully")

    st.subheader("Dataset Preview")

    st.dataframe(df.head(), use_container_width=True)

    # ----------------------------
    # Dataset Summary
    # ----------------------------

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Rows", len(df))
    c2.metric("Columns", len(df.columns))
    c3.metric("Missing Values", int(df.isna().sum().sum()))
    c4.metric(
        "Memory",
        f"{df.memory_usage().sum()/1024:.1f} KB"
    )

    st.divider()

    # ----------------------------
    # Prediction
    # ----------------------------

    if st.button("🚀 Predict Revenue", use_container_width=True):

        try:

            prediction_df = build_features(df.copy())

            predictions = model.predict(prediction_df)

            df["Predicted Revenue"] = predictions

            st.success("Prediction Completed!")

            # ----------------------------
            # KPI Cards
            # ----------------------------

            a, b, c, d = st.columns(4)

            a.metric(
                "Average Revenue",
                f"${predictions.mean():,.0f}"
            )

            b.metric(
                "Highest Revenue",
                f"${predictions.max():,.0f}"
            )

            c.metric(
                "Lowest Revenue",
                f"${predictions.min():,.0f}"
            )

            d.metric(
                "Total Revenue",
                f"${predictions.sum():,.0f}"
            )

            st.divider()

            # ----------------------------
            # Distribution
            # ----------------------------

            col1, col2 = st.columns(2)

            with col1:

                fig = px.histogram(
                    df,
                    x="Predicted Revenue",
                    nbins=30,
                    title="Revenue Distribution"
                )

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )

            with col2:

                if "course_title" in df.columns:

                    top = df.sort_values(
                        "Predicted Revenue",
                        ascending=False
                    ).head(10)

                    fig = px.bar(
                        top,
                        x="Predicted Revenue",
                        y="course_title",
                        orientation="h",
                        title="Top 10 Predicted Courses",
                        color="Predicted Revenue"
                    )

                    st.plotly_chart(
                        fig,
                        use_container_width=True
                    )

            st.divider()

            # ----------------------------
            # AI Insights
            # ----------------------------

            st.subheader("🤖 AI Insights")

            highest_subject = "N/A"

            if "subject" in df.columns:

                highest_subject = (
                    df.groupby("subject")["Predicted Revenue"]
                    .mean()
                    .idxmax()
                )

            st.info(f"""
**Highest Revenue Subject:** {highest_subject}

**Average Predicted Revenue:** ${predictions.mean():,.0f}

**Maximum Predicted Revenue:** ${predictions.max():,.0f}

**Total Expected Revenue:** ${predictions.sum():,.0f}
""")

            st.divider()

            st.subheader("Prediction Results")

            st.dataframe(
                df,
                use_container_width=True
            )

            st.download_button(
                "⬇ Download Predictions",
                df.to_csv(index=False).encode("utf-8"),
                "predicted_revenue.csv",
                "text/csv",
                use_container_width=True
            )

        except Exception as e:

            st.error(f"Prediction Failed\n\n{e}")

else:

    st.info("Upload a CSV file to begin.")