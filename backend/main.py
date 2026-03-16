import io

from ai_engine.skills import detect_skills
from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import pdfplumber

from ai_engine.skills import detect_skills

app = FastAPI(
    title="AI Resume Analyzer (MVP)",
    description="Upload a resume PDF, extract text, and detect skills.",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class AnalysisResult(BaseModel):
    text: str
    skills: list[str]


@app.post("/analyze", response_model=AnalysisResult)
async def analyze_resume(file: UploadFile = File(...)):
    """Upload a PDF resume and return extracted text and detected skills."""

    if file.content_type != "application/pdf":
        raise HTTPException(status_code=400, detail="Only PDF files are supported.")

    try:
        contents = await file.read()
        with pdfplumber.open(io.BytesIO(contents)) as pdf:
            pages = [p.extract_text() or "" for p in pdf.pages]
            text = "\n\n".join(pages).strip()

        skills = detect_skills(text)
        return AnalysisResult(text=text, skills=skills)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to analyze PDF: {e}")
