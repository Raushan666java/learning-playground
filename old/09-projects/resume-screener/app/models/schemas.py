from datetime import datetime
from enum import Enum
from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field


class SkillCategory(str, Enum):
    LANGUAGE = "language"
    FRAMEWORK = "framework"
    TOOL = "tool"
    DATABASE = "database"
    CLOUD = "cloud"
    SOFT_SKILL = "soft_skill"
    OTHER = "other"


class Skill(BaseModel):
    name: str = Field(..., description="Skill name")
    category: SkillCategory = Field(
        default=SkillCategory.OTHER, description="Skill category"
    )
    years_experience: Optional[float] = Field(
        default=None, description="Years of experience with this skill"
    )
    proficiency: Optional[str] = Field(
        default=None, description="Beginner / Intermediate / Expert"
    )


class Experience(BaseModel):
    title: str = Field(..., description="Job title")
    company: str = Field(..., description="Company name")
    start_date: Optional[str] = Field(default=None, description="Start date")
    end_date: Optional[str] = Field(default=None, description="End date")
    duration_months: Optional[int] = Field(default=None, description="Duration in months")
    description: List[str] = Field(
        default_factory=list, description="Bullet points"
    )
    technologies: List[str] = Field(
        default_factory=list, description="Technologies used"
    )


class Education(BaseModel):
    degree: str = Field(..., description="Degree name")
    institution: str = Field(..., description="Institution name")
    year: Optional[int] = Field(default=None, description="Graduation year")
    gpa: Optional[float] = Field(default=None, description="GPA if available")
    field: Optional[str] = Field(default=None, description="Field of study")


class ResumeData(BaseModel):
    full_name: Optional[str] = Field(default=None, description="Candidate full name")
    email: Optional[str] = Field(default=None, description="Email address")
    phone: Optional[str] = Field(default=None, description="Phone number")
    location: Optional[str] = Field(default=None, description="Location")
    linkedin: Optional[str] = Field(default=None, description="LinkedIn URL")
    github: Optional[str] = Field(default=None, description="GitHub URL")
    portfolio: Optional[str] = Field(default=None, description="Portfolio URL")
    total_experience_years: Optional[float] = Field(
        default=None, description="Total years of experience"
    )
    skills: List[Skill] = Field(default_factory=list, description="Extracted skills")
    experiences: List[Experience] = Field(
        default_factory=list, description="Work experiences"
    )
    education: List[Education] = Field(
        default_factory=list, description="Education records"
    )
    certifications: List[str] = Field(
        default_factory=list, description="Certifications"
    )
    summary: Optional[str] = Field(default=None, description="Profile summary")
    raw_text: str = Field(default="", description="Raw OCR text from resume")


class JobDescription(BaseModel):
    title: str = Field(..., description="Job title")
    company: Optional[str] = Field(default=None, description="Company name")
    required_skills: List[str] = Field(
        ..., description="List of required skills"
    )
    preferred_skills: List[str] = Field(
        default_factory=list, description="Preferred/nice-to-have skills"
    )
    min_experience_years: Optional[float] = Field(
        default=None, description="Minimum years of experience"
    )
    education_requirement: Optional[str] = Field(
        default=None, description="Minimum education level"
    )
    responsibilities: List[str] = Field(
        default_factory=list, description="Job responsibilities"
    )
    description_text: str = Field(
        default="", description="Raw job description text"
    )


class ATSScoreDetails(BaseModel):
    skills_match: float = Field(..., ge=0, le=100, description="Skills match score")
    experience_match: float = Field(
        ..., ge=0, le=100, description="Experience match score"
    )
    education_match: float = Field(
        ..., ge=0, le=100, description="Education match score"
    )
    keyword_density: float = Field(
        ..., ge=0, le=100, description="Keyword density score"
    )
    format_score: float = Field(
        ..., ge=0, le=100, description="Resume format/parsability score"
    )


class ATSAnalysis(BaseModel):
    overall_score: float = Field(..., ge=0, le=100, description="Overall ATS score")
    score_details: ATSScoreDetails = Field(
        ..., description="Breakdown of score components"
    )
    matched_skills: List[str] = Field(
        default_factory=list, description="Skills found in resume matching JD"
    )
    missing_skills: List[str] = Field(
        default_factory=list, description="Required skills missing from resume"
    )
    matched_experience: bool = Field(
        default=False, description="Whether experience meets minimum"
    )
    matched_education: bool = Field(
        default=False, description="Whether education meets minimum"
    )
    suggestions: List[str] = Field(
        default_factory=list, description="Improvement suggestions"
    )
    strengths: List[str] = Field(
        default_factory=list, description="Resume strengths"
    )
    weaknesses: List[str] = Field(
        default_factory=list, description="Resume weaknesses"
    )


class AnalysisResult(BaseModel):
    resume: ResumeData = Field(..., description="Parsed resume data")
    ats_analysis: Optional[ATSAnalysis] = Field(
        default=None, description="ATS analysis against JD"
    )
    processing_time_ms: float = Field(
        ..., description="Total processing time in milliseconds"
    )


class AnalysisResponse(BaseModel):
    success: bool = Field(default=True, description="Request success status")
    data: AnalysisResult = Field(..., description="Analysis result")
    message: Optional[str] = Field(default=None, description="Status message")


class ErrorResponse(BaseModel):
    success: bool = Field(default=False, description="Request success status")
    error: str = Field(..., description="Error message")
    detail: Optional[str] = Field(default=None, description="Detailed error info")


class HealthResponse(BaseModel):
    status: str = Field(..., description="Service status")
    service: str = Field(..., description="Service name")
    version: str = Field(..., description="API version")
    timestamp: datetime = Field(default_factory=datetime.utcnow)


class ResumeUploadResponse(BaseModel):
    success: bool = Field(default=True)
    filename: str = Field(..., description="Uploaded filename")
    file_size_bytes: int = Field(..., description="File size in bytes")
    message: str = Field(default="File uploaded successfully")
