# AI Resume Analyzer

A production-quality AI-powered resume analyzer built with FastAPI, spaCy, and scikit-learn.

## Features
- **Upload Resume (PDF):** Extracts text from PDF resumes.
- **NLP Skill Extraction:** Uses `spaCy` to extract technical skills from the resume text.
- **ATS Score Calculation:** Computes an ATS (Applicant Tracking System) compatibility score based on the extracted data.
- **Job Matching:** Matches a resume against a given Job Description using TF-IDF and Cosine Similarity.
- **Skill Gap Analysis:** Identifies skills missing from the resume that are required in the Job Description.
- **Database Storage:** Saves analyzed results to a local SQLite database for retrieval.
- **REST APIs:** Full API support documented automatically with Swagger UI.

## Technology Stack
- **Backend Framework:** FastAPI
- **Database:** SQLite (with SQLAlchemy ORM)
- **PDF Parsing:** pdfplumber
- **NLP / ML:** spaCy, scikit-learn

## Project Structure
```
resume-analyzer/
│
├── app/
│   ├── main.py                 # FastAPI application entry point
│   ├── routes/
│   │   └── resume_routes.py    # API endpoints
│   ├── services/
│   │   ├── parser.py           # Parsing PDFs
│   │   ├── skill_extractor.py  # NLP skill extraction logic
│   │   └── matcher.py          # TF-IDF matching logic
│   └── database/
│       ├── db.py               # Database engine & session maker
│       └── models.py           # SQLAlchemy database models
│
├── data/
│   └── skills_list.txt         # Predefined skills dictionary
│
├── requirements.txt            # Python dependencies
└── README.md                   # Project documentation
```

## How to Run Locally

### 1. Create a Virtual Environment
```bash
python -m venv venv
# On Windows
venv\Scripts\activate
# On macOS/Linux
source venv/bin/activate
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
python -m spacy download en_core_web_sm
```

### 3. Run the Application
```bash
uvicorn app.main:app --reload
```

The server will start at `http://127.0.0.1:8000`.

### 4. API Documentation
Open your browser and navigate to `http://127.0.0.1:8000/docs` to see the interactive Swagger UI where you can test all the endpoints.

## Example API Usage

### `GET /`
Check API health and status.

### `POST /upload-resume`
Upload a PDF resume file. Returns extracted text.

### `POST /analyze-resume`
Upload a PDF resume and get extracted skills + an ATS score.

### `POST /job-match`
Upload a PDF resume and provide a target Job Description to see match percentage and missing skills.

### `GET /resumes`
Retrieve previously analyzed and stored resumes.

## Deployment
This project is suitable for deployment on platforms like **Render** or **Railway**. Just connect the repository, specify the start command (`uvicorn app.main:app --host 0.0.0.0 --port $PORT`), and ensure python dependencies are installed. Wait for `spacy` models to be downloaded in the build step (e.g., `pip install -r requirements.txt && python -m spacy download en_core_web_sm`).

## Adding to Your Resume
You can list this project on your resume as follows:
**AI Resume Analyzer & ATS Simulator**
- *Built a RESTful API using **FastAPI** to parse resumes, perform NLP skill extraction, and calculate ATS compatibility scores.*
- *Implemented document text extraction via **pdfplumber** and NLP processing with **spaCy**.*
- *Engineered a Resume-to-Job matching system utilizing TF-IDF and Cosine Similarity via **scikit-learn**.*
- *Designed a modular backend architecture integrated with a **SQLite** database via **SQLAlchemy** for historical resume tracking.*
