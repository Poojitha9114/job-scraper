# 💼 Job Market Analytics

A data pipeline and analytics dashboard tracking tech job market trends.

## 🛠️ Tech Stack
- **Backend:** FastAPI, Python, SQLAlchemy
- **Database:** SQLite
- **Frontend:** Streamlit, Plotly
- **Data:** Automated job collection pipeline

## ✨ Features
- Automated job data collection pipeline
- REST API with skill and location filtering
- Top 10 in-demand skills analysis
- Jobs by location breakdown
- Interactive search with skill/location filters

## 🚀 Run Locally
```bash
python database.py          # create database
python scraper.py           # collect job data
python -m uvicorn api:app --reload    # start API
python -m streamlit run dashboard.py  # start dashboard
```

## 📡 API Endpoints
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /jobs | Get all jobs with filters |
| GET | /jobs?skill=python | Filter by skill |
| GET | /stats | Jobs by location |
| GET | /stats/top-skills | Top demanded skills |
