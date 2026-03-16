# AI Resume Analyzer (MVP)

A minimal proof-of-concept for resume analysis:

1. Upload a PDF resume
2. Extract plain text from the PDF
3. Detect skills via keyword matching

## Project layout

- `frontend/` — simple static UI (HTML + JS) for uploading a PDF and displaying results
- `backend/` — FastAPI service that accepts PDF uploads, extracts text, and returns detected skills
- `ai-engine/` — skill-detection code (keyword matching) that can be expanded later

## Getting started

### 1) Create a Python environment

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 2) Install dependencies

```powershell
pip install -r backend/requirements.txt
```

### 3) Run the API server

```powershell
uvicorn backend.main:app --reload
```

### 4) Serve the UI

You can open `frontend/index.html` directly in a browser, or run a simple file server:

```powershell
# from the repository root
python -m http.server 5500 --directory frontend
```

Then open http://localhost:5500 in your browser.

## Notes

- This MVP uses simple keyword matching for skill detection (`ai-engine/skills.py`).
- The resume text extraction uses `pdfplumber`.
- The backend expects a PDF upload to the `/analyze` endpoint and returns JSON:

```json
{
  "text": "...",
  "skills": ["python", "docker"]
}
```
