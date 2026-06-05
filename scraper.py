from sqlalchemy.orm import Session
from database import engine, Job
from datetime import datetime, timedelta
import random

# Realistic mock job data — same structure as real scraped data
MOCK_JOBS = [
    {"title": "Python Backend Developer", "company": "Infosys", "location": "Hyderabad", "skills": "python, fastapi, postgresql, docker"},
    {"title": "Data Engineer", "company": "TCS", "location": "Hyderabad", "skills": "python, sql, spark, aws"},
    {"title": "ML Engineer", "company": "Wipro", "location": "Hyderabad", "skills": "python, tensorflow, sklearn, mlflow"},
    {"title": "Full Stack Developer", "company": "HCL", "location": "Bangalore", "skills": "python, react, nodejs, mongodb"},
    {"title": "AI Engineer", "company": "Google", "location": "Hyderabad", "skills": "python, llm, langchain, vector-db"},
    {"title": "Backend Developer", "company": "Amazon", "location": "Hyderabad", "skills": "python, fastapi, redis, postgresql"},
    {"title": "Data Scientist", "company": "Microsoft", "location": "Hyderabad", "skills": "python, pandas, sklearn, powerbi"},
    {"title": "DevOps Engineer", "company": "Accenture", "location": "Hyderabad", "skills": "python, docker, kubernetes, jenkins"},
    {"title": "Software Engineer", "company": "Deloitte", "location": "Hyderabad", "skills": "java, python, sql, spring"},
    {"title": "NLP Engineer", "company": "Startup.ai", "location": "Remote", "skills": "python, transformers, fastapi, chromadb"},
    {"title": "Data Analyst", "company": "Cognizant", "location": "Hyderabad", "skills": "python, sql, powerbi, excel"},
    {"title": "Python Developer", "company": "Capgemini", "location": "Hyderabad", "skills": "python, django, mysql, git"},
    {"title": "MLOps Engineer", "company": "Flipkart", "location": "Bangalore", "skills": "python, mlflow, docker, airflow"},
    {"title": "API Developer", "company": "PhonePe", "location": "Hyderabad", "skills": "python, fastapi, redis, kafka"},
    {"title": "Research Engineer", "company": "NVIDIA", "location": "Hyderabad", "skills": "python, cuda, pytorch, transformers"},
]

def scrape_jobs():
    print("Starting job data collection...")
    jobs_added = 0

    with Session(engine) as session:
        for job_data in MOCK_JOBS:
            # Check duplicate
            existing = session.query(Job).filter_by(
                title=job_data["title"],
                company=job_data["company"]
            ).first()

            if not existing:
                # Random date in last 30 days
                days_ago = random.randint(0, 30)
                job = Job(
                    title=job_data["title"],
                    company=job_data["company"],
                    location=job_data["location"],
                    skills=job_data["skills"],
                    date_scraped=datetime.now() - timedelta(days=days_ago)
                )
                session.add(job)
                jobs_added += 1

        session.commit()

    print(f"Done! Added {jobs_added} new jobs to database")

if __name__ == "__main__":
    scrape_jobs()