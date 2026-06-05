import asyncio
import sys

if sys.platform == "win32":
    asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
    
import streamlit as st
import requests
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Job Market Analytics",
    page_icon="💼",
    layout="wide"
)

st.markdown("""
<style>
    .metric-card {
        background: linear-gradient(135deg, #1a1a2e, #16213e);
        padding: 20px; border-radius: 12px;
        text-align: center; color: white; margin: 5px;
        border: 1px solid #0f3460;
    }
    .metric-number { font-size: 2rem; font-weight: bold; color: #e94560; }
    .metric-label { font-size: 0.9rem; color: #a8b2d8; margin-top: 4px; }
</style>
""", unsafe_allow_html=True)

BASE = "http://localhost:8000"

st.markdown("""
<div style='text-align:center; padding:20px 0'>
    <h1 style='color:#e94560; font-size:2.5rem'>💼 Job Market Analytics</h1>
    <p style='color:#a8b2d8'>Real-time insights into tech hiring trends</p>
</div>
""", unsafe_allow_html=True)

st.markdown("---")

# Load data
stats = requests.get(f"{BASE}/stats").json()
skills_data = requests.get(f"{BASE}/stats/top-skills").json()
jobs_data = requests.get(f"{BASE}/jobs?limit=100").json()

# Metric cards
c1, c2, c3, c4 = st.columns(4)
total = stats.get("total_jobs", 0)
locations = stats.get("jobs_by_location", {})
top_skill = skills_data["top_skills"][0]["skill"] if skills_data.get("top_skills") else "N/A"
top_skill_count = skills_data["top_skills"][0]["count"] if skills_data.get("top_skills") else 0

c1.markdown(f"""<div class='metric-card'>
    <div class='metric-number'>{total}</div>
    <div class='metric-label'>Total Jobs</div></div>""",
    unsafe_allow_html=True)
c2.markdown(f"""<div class='metric-card'>
    <div class='metric-number'>{len(locations)}</div>
    <div class='metric-label'>Cities</div></div>""",
    unsafe_allow_html=True)
c3.markdown(f"""<div class='metric-card'>
    <div class='metric-number'>{top_skill.upper()}</div>
    <div class='metric-label'>Most Demanded Skill</div></div>""",
    unsafe_allow_html=True)
c4.markdown(f"""<div class='metric-card'>
    <div class='metric-number'>{top_skill_count}</div>
    <div class='metric-label'>Jobs Needing {top_skill}</div></div>""",
    unsafe_allow_html=True)

st.markdown("---")

# Charts row
col1, col2 = st.columns(2)

with col1:
    st.subheader("🔥 Top 10 In-Demand Skills")
    skills_df = pd.DataFrame(skills_data["top_skills"])
    fig = px.bar(
        skills_df, x="count", y="skill",
        orientation="h",
        color="count",
        color_continuous_scale="reds",
        labels={"count": "Job Count", "skill": "Skill"}
    )
    fig.update_layout(
        plot_bgcolor="rgba(0,0,0,0)",
        paper_bgcolor="rgba(0,0,0,0)",
        font_color="white",
        yaxis=dict(autorange="reversed")
    )
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.subheader("📍 Jobs by Location")
    loc_df = pd.DataFrame(
        list(locations.items()),
        columns=["Location", "Count"]
    )
    fig2 = px.pie(
        loc_df, values="Count", names="Location",
        color_discrete_sequence=px.colors.sequential.RdBu,
        hole=0.4
    )
    fig2.update_layout(
        plot_bgcolor="rgba(0,0,0,0)",
        paper_bgcolor="rgba(0,0,0,0)",
        font_color="white"
    )
    st.plotly_chart(fig2, use_container_width=True)

st.markdown("---")

# Job search section
st.subheader("🔍 Search Jobs")
col1, col2 = st.columns(2)
with col1:
    skill_filter = st.text_input("Filter by skill", placeholder="e.g. python, fastapi, sql")
with col2:
    loc_filter = st.text_input("Filter by location", placeholder="e.g. Hyderabad, Bangalore")

if st.button("Search Jobs 🔍") or skill_filter or loc_filter:
    params = {}
    if skill_filter: params["skill"] = skill_filter
    if loc_filter: params["location"] = loc_filter
    params["limit"] = 50

    result = requests.get(f"{BASE}/jobs", params=params).json()
    jobs = result.get("jobs", [])

    st.info(f"Found {len(jobs)} jobs")

    if jobs:
        df = pd.DataFrame(jobs)[["title", "company", "location", "skills", "date_scraped"]]
        df.columns = ["Title", "Company", "Location", "Skills", "Date"]
        st.dataframe(df, use_container_width=True)