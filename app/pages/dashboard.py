
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(
    page_title="EduPro Premium Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
.main{background:#f6f8fc;}
.metric-card{
padding:16px;border-radius:16px;background:white;
box-shadow:0 4px 14px rgba(0,0,0,.08);}
</style>
""", unsafe_allow_html=True)

DATA_PATH = Path("data/processed/featured_dataset.csv")

@st.cache_data
def load_data():
    return pd.read_csv(DATA_PATH)

df = load_data()

st.markdown("""
<div style="padding:30px;border-radius:18px;
background:linear-gradient(90deg,#0f172a,#2563eb,#38bdf8);
color:white">
<h1>🚀 EduPro Premium Revenue Intelligence</h1>
<p>Interactive business intelligence dashboard with premium styling, KPIs,
advanced filtering, drill-down analytics and downloadable insights.</p>
</div>
""", unsafe_allow_html=True)

with st.sidebar:
    st.header("🎛 Filters")
    subject = st.multiselect("Subject",
        sorted(df.subject.dropna().unique()),
        default=sorted(df.subject.dropna().unique()))
    level = st.multiselect("Level",
        sorted(df.level.dropna().unique()),
        default=sorted(df.level.dropna().unique()))

filtered = df[df.subject.isin(subject) & df.level.isin(level)]

c1,c2,c3,c4 = st.columns(4)
metrics=[
("Revenue", f"${filtered['Revenue'].sum():,.0f}"),
("Courses", f"{filtered['CourseID'].nunique():,}"),
("Teachers", f"{filtered['TeacherID'].nunique():,}"),
("Avg Rating", f"{filtered['TeacherRating'].mean():.2f}")
]
for col,(t,v) in zip((c1,c2,c3,c4),metrics):
    with col:
        st.markdown('<div class="metric-card">',unsafe_allow_html=True)
        st.metric(t,v)
        st.markdown('</div>',unsafe_allow_html=True)

left,right=st.columns((2,1))
with left:
    rev=(filtered.groupby("subject",as_index=False)["Revenue"].sum()
         .sort_values("Revenue",ascending=False))
    fig=px.bar(rev,x="subject",y="Revenue",color="Revenue",
               color_continuous_scale="Blues",text_auto=".2s")
    fig.update_layout(height=420)
    st.plotly_chart(fig,use_container_width=True)

with right:
    paid=filtered.copy()
    paid["Type"]=paid["is_paid"].astype(str).str.lower().replace(
        {"1":"Paid","0":"Free","true":"Paid","false":"Free"})
    fig=px.pie(paid,names="Type",hole=.6)
    fig.update_layout(height=420)
    st.plotly_chart(fig,use_container_width=True)

a,b=st.columns(2)
with a:
    st.plotly_chart(
        px.histogram(filtered,x="Revenue",nbins=35),
        use_container_width=True)
with b:
    top=(filtered.sort_values("Revenue",ascending=False)
         .head(10))
    st.plotly_chart(
        px.bar(top,x="Revenue",y="course_title",
               orientation="h",color="Revenue"),
        use_container_width=True)

st.subheader("📋 Dataset Explorer")
st.dataframe(filtered,use_container_width=True,height=450)

st.download_button(
    "⬇ Download Filtered Dataset",
    filtered.to_csv(index=False).encode(),
    "filtered_dataset.csv",
    "text/csv",
    use_container_width=True)

st.markdown("---")
st.caption("Built with Streamlit • Plotly • Pandas • Premium Dashboard UI")
