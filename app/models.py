from sqlalchemy import Column, Integer, String, Float, Text
from db import Base

class ResumeAnalysis(Base):

    __tablename__ = "resume_analysis"

    id = Column(Integer, primary_key=True, index=True)
    filename = Column(String)
    extracted_text = Column(Text)
    skills = Column(String)
    ats_score = Column(Float)

    match_score = Column(Float, nullable=True)
    job_description = Column(Text, nullable=True)
    missing_skills = Column(String, nullable=True)

