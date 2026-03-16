import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

import models, db
import resume_routes

models.Base.metadata.create_all(bind=db.engine)

app = FastAPI(
    title="AI Resume Analyzer API",
    description="AI Resume Analyzer with NLP and ML",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(resume_routes.router)

@app.get("/")
def root():
    return {
        "message": "AI Resume Analyzer Running",
        "docs": "/docs"
    }

