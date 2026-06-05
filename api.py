from fastapi import FastAPI
from sqlalchemy.orm import Session
from database import engine, Job
from scraper import scrape_jobs

app = FastAPI(title="Job Market Analytics API")

@app.get("/")
def home():
    return {"message": "Job Market Analytics API", "endpoints": [
        "/jobs", "/jobs?skill=python", "/jobs?location=hyderabad",
        "/stats", "/stats/top-skills", "/refresh"
    ]}

@app.get("/jobs")
def get_jobs(skill: str = None, location: str = None, limit: int = 20):
    with Session(engine) as session:
        query = session.query(Job)
        
        if skill:
            query = query.filter(Job.skills.contains(skill.lower()))
        if location:
            query = query.filter(Job.location.ilike(f"%{location}%"))
        
        jobs = query.limit(limit).all()
        
        return {
            "total": len(jobs),
            "filters": {"skill": skill, "location": location},
            "jobs": [
                {
                    "id": j.id,
                    "title": j.title,
                    "company": j.company,
                    "location": j.location,
                    "skills": j.skills,
                    "date_scraped": str(j.date_scraped)
                }
                for j in jobs
            ]
        }

@app.get("/stats")
def get_stats():
    with Session(engine) as session:
        total = session.query(Job).count()
        locations = {}
        all_jobs = session.query(Job).all()
        
        for job in all_jobs:
            loc = job.location
            locations[loc] = locations.get(loc, 0) + 1
        
        return {
            "total_jobs": total,
            "jobs_by_location": locations
        }

@app.get("/stats/top-skills")
def top_skills():
    with Session(engine) as session:
        all_jobs = session.query(Job).all()
        
        skill_count = {}
        for job in all_jobs:
            for skill in job.skills.split(","):
                skill = skill.strip().lower()
                if skill:
                    skill_count[skill] = skill_count.get(skill, 0) + 1
        
        # Sort by count
        sorted_skills = sorted(
            skill_count.items(),
            key=lambda x: x[1],
            reverse=True
        )
        
        return {
            "top_skills": [
                {"skill": s, "count": c}
                for s, c in sorted_skills[:10]
            ]
        }

@app.get("/refresh")
def refresh_jobs():
    scrape_jobs()
    with Session(engine) as session:
        total = session.query(Job).count()
    return {"message": "Jobs refreshed", "total_jobs": total}