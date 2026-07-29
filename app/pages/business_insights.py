import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# -----------------------------
# Page Config
# -----------------------------
st.set_page_config(
    page_title="Business Insights",
    page_icon="💼",
    layout="wide"
)

# -----------------------------
# Load Dataset
# -----------------------------
DATA_PATH = Path("data/processed/featured_dataset.csv")

df = pd.read_csv(DATA_PATH)

# -----------------------------
# Calculate Revenue
# -----------------------------
if "Revenue" not in df.columns:
    df["Revenue"] = df["price"] * df["num_subscribers"]

# -----------------------------
# Header
# -----------------------------
st.markdown("""
<div style='
padding:30px;
border-radius:18px;
background:linear-gradient(90deg,#111827,#2563eb,#38bdf8);
color:white;
'>
<h1>💼 Business Insights Dashboard</h1>
<p>Executive analytics and strategic recommendations for EduPro.</p>
</div>
""", unsafe_allow_html=True)

st.write("")

# =====================================================
# KPI
# =====================================================

c1,c2,c3,c4 = st.columns(4)

c1.metric(
    "💰 Total Revenue",
    f"${df['Revenue'].sum():,.0f}"
)

c2.metric(
    "📚 Total Courses",
    len(df)
)

c3.metric(
    "⭐ Avg Rating",
    f"{df['TeacherRating'].mean():.2f}"
)

c4.metric(
    "👨‍🏫 Avg Experience",
    f"{df['YearsOfExperience'].mean():.1f} yrs"
)

st.divider()

# =====================================================
# Charts
# =====================================================

left,right = st.columns(2)

with left:

    st.subheader("Revenue by Subject")

    revenue_subject = (
        df.groupby("subject")["Revenue"]
        .sum()
        .reset_index()
    )

    fig = px.bar(
        revenue_subject,
        x="subject",
        y="Revenue",
        color="Revenue",
        text_auto=".2s"
    )

    st.plotly_chart(fig,use_container_width=True)

with right:

    st.subheader("Revenue by Level")

    revenue_level = (
        df.groupby("level")["Revenue"]
        .sum()
        .reset_index()
    )

    fig = px.pie(
        revenue_level,
        names="level",
        values="Revenue",
        hole=.5
    )

    st.plotly_chart(fig,use_container_width=True)

# =====================================================
# Paid vs Free
# =====================================================

st.subheader("Paid vs Free Courses")

paid = (
    df.groupby("is_paid")["Revenue"]
    .sum()
    .reset_index()
)
paid["Type"] = paid["is_paid"].astype(int).map({
    0: "Free",
    1: "Paid"
})


fig = px.bar(
    paid,
    x="Type",
    y="Revenue",
    color="Type",
    text_auto=".2s"
)
st.plotly_chart(fig, width="stretch")

# =====================================================
# Top Courses
# =====================================================

st.subheader("Top Revenue Courses")

top = (
    df.sort_values("Revenue",ascending=False)
    .head(10)
)

title_col = None

for col in [
    "course_title",
    "course_name",
    "title"
]:
    if col in top.columns:
        title_col = col
        break

if title_col:

    fig = px.bar(
        top,
        x="Revenue",
        y=title_col,
        orientation="h",
        color="Revenue"
    )

    st.plotly_chart(fig,use_container_width=True)

else:

    st.info("Course title column not found.")

# =====================================================
# Teacher Performance
# =====================================================

if "TeacherRating" in df.columns:

    st.subheader("Teacher Rating Distribution")

    fig = px.histogram(
        df,
        x="TeacherRating",
        nbins=20
    )

    st.plotly_chart(fig,use_container_width=True)

# =====================================================
# Executive Summary
# =====================================================

st.subheader("📋 Executive Insights")

best_subject = revenue_subject.sort_values(
    "Revenue",
    ascending=False
).iloc[0]

best_level = revenue_level.sort_values(
    "Revenue",
    ascending=False
).iloc[0]

paid_rev = (
    paid.loc[paid["Type"] == "Paid", "Revenue"].sum()
)

free_rev = (
    paid.loc[paid["Type"] == "Free", "Revenue"].sum()
)

st.success(f"""

### Key Findings

✅ Highest Revenue Subject:
**{best_subject['subject']}**

💰 Revenue:
**${best_subject['Revenue']:,.0f}**

---

✅ Best Performing Level:
**{best_level['level']}**

---

Paid Courses generated
**${paid_rev:,.0f}**

Free Courses generated
**${free_rev:,.0f}**

---

### Business Recommendations

• Invest more in **{best_subject['subject']}**.

• Focus on **{best_level['level']}** courses.

• Encourage instructors to maintain high ratings.

• Increase premium course offerings.

• Use targeted discounts instead of blanket discounts.

""")

# =====================================================
# Download Report
# =====================================================

st.download_button(
    "⬇ Download Dataset",
    df.to_csv(index=False).encode(),
    "business_report.csv",
    "text/csv",
    
     width="stretch"
)