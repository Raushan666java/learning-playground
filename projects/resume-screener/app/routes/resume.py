import os
import time
import uuid
from pathlib import Path
from typing import Optional

from fastapi import APIRouter, File, Form, HTTPException, UploadFile
from fastapi.responses import JSONResponse

from app.models.schemas import (
    AnalysisResponse,
    AnalysisResult,
    ErrorResponse,
    JobDescription,
    ResumeData,
    ResumeUploadResponse,
)
from app.services.llm import llm_service
from app.services.matcher import ats_matcher
from app.services.ocr import ocr_service
from app.services.parser import resume_parser

router = APIRouter()

UPLOAD_DIR = Path(os.getenv("UPLOAD_DIR", "uploads"))
UPLOAD_DIR.mkdir(exist_ok=True)

MAX_FILE_SIZE = 10 * 1024 * 1024
ALLOWED_EXTENSIONS = {".pdf", ".docx", ".doc", ".txt"}


@router.post(
    "/upload",
    response_model=ResumeUploadResponse,
    summary="Upload a resume file",
    description="Upload a PDF, DOCX, or TXT resume file for later analysis.",
)
async def upload_resume(file: UploadFile = File(...)):
    if not file.filename:
        raise HTTPException(status_code=400, detail="No file provided")
    ext = Path(file.filename).suffix.lower()
    if ext not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail=f"Unsupported file type '{ext}'. "
                   f"Supported: {', '.join(ALLOWED_EXTENSIONS)}",
        )
    content = await file.read()
    if len(content) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=413,
            detail=f"File too large. Maximum size is "
                   f"{MAX_FILE_SIZE // (1024*1024)}MB",
        )
    safe_name = f"{uuid.uuid4().hex}_{file.filename}"
    file_path = UPLOAD_DIR / safe_name
    with open(file_path, "wb") as f:
        f.write(content)
    return ResumeUploadResponse(
        filename=file.filename,
        file_size_bytes=len(content),
        message=f"File uploaded successfully as {safe_name}",
    )


@router.post(
    "/analyze",
    response_model=AnalysisResponse,
    summary="Analyze a resume",
    description=(
        "Upload and analyze a resume. Optionally provide a job description "
        "for ATS scoring and skill gap analysis."
    ),
)
async def analyze_resume(
    file: UploadFile = File(...),
    job_title: Optional[str] = Form(None),
    job_company: Optional[str] = Form(None),
    required_skills: Optional[str] = Form(None),
    preferred_skills: Optional[str] = Form(None),
    min_experience: Optional[float] = Form(None),
    education_requirement: Optional[str] = Form(None),
    job_description_text: Optional[str] = Form(None),
    use_llm: bool = Form(True),
):
    start_time = time.time()
    if not file.filename:
        raise HTTPException(status_code=400, detail="No file provided")
    ext = Path(file.filename).suffix.lower()
    if ext not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail=f"Unsupported file type '{ext}'",
        )
    content = await file.read()
    if len(content) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=413,
            detail=f"File too large. Maximum size is "
                   f"{MAX_FILE_SIZE // (1024*1024)}MB",
        )
    jd = None
    if required_skills or job_description_text or job_title:
        jd = JobDescription(
            title=job_title or "Unknown Position",
            company=job_company,
            required_skills=(
                [s.strip() for s in required_skills.split(",") if s.strip()]
                if required_skills else []
            ),
            preferred_skills=(
                [s.strip() for s in preferred_skills.split(",") if s.strip()]
                if preferred_skills else []
            ),
            min_experience_years=min_experience,
            education_requirement=education_requirement,
            description_text=job_description_text or "",
        )
    try:
        raw_text = ocr_service.extract_text_from_bytes(content, file.filename)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    if not raw_text.strip():
        raise HTTPException(
            status_code=422,
            detail="Could not extract any text from the resume. "
                   "Ensure the file is not scanned/image-only.",
        )
    resume = resume_parser.parse(raw_text)
    if use_llm and llm_service.available:
        llm_skills = llm_service.enhance_skills_extraction(raw_text)
        existing_names = {s.name.lower() for s in resume.skills}
        for skill in llm_skills:
            if skill.name.lower() not in existing_names:
                resume.skills.append(skill)
                existing_names.add(skill.name.lower())
        if jd:
            llm_analysis = llm_service.analyze_with_jd(resume, jd)
            if llm_analysis:
                ats = llm_analysis
            else:
                ats = ats_matcher.match(resume, jd)
        else:
            ats = ats_matcher.match(resume)
    else:
        ats = ats_matcher.match(resume, jd) if jd else ats_matcher.match(resume)
    elapsed = (time.time() - start_time) * 1000
    result = AnalysisResult(
        resume=resume,
        ats_analysis=ats,
        processing_time_ms=round(elapsed, 1),
    )
    return AnalysisResponse(
        success=True,
        data=result,
        message="Resume analyzed successfully",
    )


@router.post(
    "/analyze/text",
    response_model=AnalysisResponse,
    summary="Analyze resume from raw text",
    description="Provide resume text directly along with an optional job description.",
)
async def analyze_resume_text(
    resume_text: str = Form(...),
    job_title: Optional[str] = Form(None),
    required_skills: Optional[str] = Form(None),
    preferred_skills: Optional[str] = Form(None),
    min_experience: Optional[float] = Form(None),
    education_requirement: Optional[str] = Form(None),
    job_description_text: Optional[str] = Form(None),
    use_llm: bool = Form(True),
):
    start_time = time.time()
    if not resume_text.strip():
        raise HTTPException(status_code=400, detail="Resume text is empty")
    jd = None
    if required_skills or job_description_text or job_title:
        jd = JobDescription(
            title=job_title or "Unknown Position",
            required_skills=(
                [s.strip() for s in required_skills.split(",") if s.strip()]
                if required_skills else []
            ),
            preferred_skills=(
                [s.strip() for s in preferred_skills.split(",") if s.strip()]
                if preferred_skills else []
            ),
            min_experience_years=min_experience,
            education_requirement=education_requirement,
            description_text=job_description_text or "",
        )
    resume = resume_parser.parse(resume_text)
    if use_llm and llm_service.available:
        llm_skills = llm_service.enhance_skills_extraction(resume_text)
        existing_names = {s.name.lower() for s in resume.skills}
        for skill in llm_skills:
            if skill.name.lower() not in existing_names:
                resume.skills.append(skill)
                existing_names.add(skill.name.lower())
        if jd:
            llm_analysis = llm_service.analyze_with_jd(resume, jd)
            ats = llm_analysis if llm_analysis else ats_matcher.match(resume, jd)
        else:
            ats = ats_matcher.match(resume)
    else:
        ats = ats_matcher.match(resume, jd) if jd else ats_matcher.match(resume)
    elapsed = (time.time() - start_time) * 1000
    result = AnalysisResult(
        resume=resume,
        ats_analysis=ats,
        processing_time_ms=round(elapsed, 1),
    )
    return AnalysisResponse(
        success=True,
        data=result,
        message="Resume analyzed successfully",
    )


@router.get(
    "/supported-formats",
    summary="List supported file formats",
)
async def supported_formats():
    return {
        "formats": list(ALLOWED_EXTENSIONS),
        "max_file_size_mb": MAX_FILE_SIZE // (1024 * 1024),
    }
