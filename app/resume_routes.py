from fastapi import APIRouter, UploadFile, File, Depends, Form, HTTPException
from sqlalchemy.orm import Session

import models, db
from parser import extract_text_from_pdf
from skill_extractor import extract_skills, calculate_ats_score
from matcher import calculate_match_score, get_missing_skills

router = APIRouter()


@router.post("/upload-resume")
async def upload_resume(file: UploadFile = File(...)):

    if not file.filename.endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files allowed")

    content = await file.read()

    text = extract_text_from_pdf(content)

    return {
        "filename": file.filename,
        "text": text
    }


@router.post("/analyze-resume")
async def analyze_resume(
        file: UploadFile = File(...),
        session: Session = Depends(db.get_db)
):

    content = await file.read()

    text = extract_text_from_pdf(content)

    skills = extract_skills(text)

    ats_score = calculate_ats_score(text, skills)

    db_resume = models.ResumeAnalysis(
        filename=file.filename,
        extracted_text=text,
        skills=", ".join(skills),
        ats_score=ats_score
    )

    session.add(db_resume)
    session.commit()
    session.refresh(db_resume)

    return {
        "id": db_resume.id,
        "skills": skills,
        "ats_score": ats_score
    }

