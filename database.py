from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime
from sqlalchemy.orm import declarative_base, Session
from datetime import datetime

# This creates a file called jobs.db in your folder
engine = create_engine("sqlite:///jobs.db")
Base = declarative_base()

# This is your database table — like an Excel sheet with fixed columns
class Job(Base):
    __tablename__ = "jobs"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    title = Column(String)
    company = Column(String)
    location = Column(String)
    skills = Column(String)      # stored as comma-separated: "python,sql,fastapi"
    date_scraped = Column(DateTime, default=datetime.now)

# Create the table
Base.metadata.create_all(engine)
print("Database created successfully!")

# Test — add a job and read it back
with Session(engine) as session:
    # Add
    job = Job(
        title="Python Backend Developer",
        company="TechStartup",
        location="Hyderabad",
        skills="python,fastapi,postgresql"
    )
    session.add(job)
    session.commit()
    
    # Read
    all_jobs = session.query(Job).all()
    for j in all_jobs:
        print(f"{j.id} | {j.title} | {j.company} | {j.location}")