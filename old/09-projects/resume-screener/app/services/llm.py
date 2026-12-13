import json
import os
import re
from typing import Any, Dict, List, Optional

from app.models.schemas import (
    ATSAnalysis,
    ATSScoreDetails,
    Education,
    Experience,
    JobDescription,
    ResumeData,
    Skill,
    SkillCategory,
)

OPENAI_API_KEY: Optional[str] = os.getenv("OPENAI_API_KEY")
GEMINI_API_KEY: Optional[str] = os.getenv("GEMINI_API_KEY")
LLM_PROVIDER: str = os.getenv("LLM_PROVIDER", "openai")
LLM_MODEL: str = os.getenv("LLM_MODEL", "gpt-4o-mini")


class LLMService:
    def __init__(self):
        self._openai_client = None
        self._genai_configured = False
        self._init_clients()

    def _init_clients(self) -> None:
        if OPENAI_API_KEY:
            try:
                from openai import OpenAI
                self._openai_client = OpenAI(api_key=OPENAI_API_KEY)
            except ImportError:
                pass
        if GEMINI_API_KEY and LLM_PROVIDER == "gemini":
            try:
                import google.generativeai as genai
                genai.configure(api_key=GEMINI_API_KEY)
                self._genai_configured = True
            except ImportError:
                pass

    @property
    def available(self) -> bool:
        return bool(self._openai_client) or self._genai_configured

    def enhance_skills_extraction(self, resume_text: str) -> List[Skill]:
        if not self.available:
            return []
        prompt = (
            "Extract all technical and professional skills from the following resume. "
            "For each skill, provide: name, category "
            "(language/framework/tool/database/cloud/soft_skill/other), "
            "years of experience (if mentioned), and proficiency level "
            "(Beginner/Intermediate/Expert) if indicated.\n\n"
            "Return ONLY valid JSON array of objects with keys: "
            "name, category, years_experience, proficiency.\n\n"
            f"Resume:\n{resume_text[:6000]}"
        )
        try:
            result = self._call_llm(prompt)
            return self._parse_skills_response(result)
        except Exception:
            return []

    def analyze_with_jd(
        self, resume: ResumeData, jd: JobDescription
    ) -> Optional[ATSAnalysis]:
        if not self.available:
            return None
        resume_summary = self._build_resume_summary(resume)
        prompt = (
            "You are an expert ATS resume screener. Analyze the following "
            "resume against the job description.\n\n"
            f"RESUME:\n{resume_summary}\n\n"
            f"JOB DESCRIPTION:\n{jd.description_text}\n\n"
            "Required skills: " + ", ".join(jd.required_skills) + "\n"
            "Preferred skills: " + ", ".join(jd.preferred_skills) + "\n"
            "Minimum experience: " + str(jd.min_experience_years or "Not specified") + " years\n"
            "Education requirement: " + str(jd.education_requirement or "Not specified") + "\n\n"
            "Provide a comprehensive ATS analysis in the following JSON format:\n"
            "{\n"
            '  "overall_score": <0-100>,\n'
            '  "score_details": {\n'
            '    "skills_match": <0-100>,\n'
            '    "experience_match": <0-100>,\n'
            '    "education_match": <0-100>,\n'
            '    "keyword_density": <0-100>,\n'
            '    "format_score": <0-100>\n'
            "  },\n"
            '  "matched_skills": ["skill1", "skill2"],\n'
            '  "missing_skills": ["skill3", "skill4"],\n'
            '  "matched_experience": true/false,\n'
            '  "matched_education": true/false,\n'
            '  "suggestions": ["suggestion1", "suggestion2"],\n'
            '  "strengths": ["strength1", "strength2"],\n'
            '  "weaknesses": ["weakness1", "weakness2"]\n'
            "}\n\n"
            "Return ONLY valid JSON. No markdown, no explanation."
        )
        try:
            result = self._call_llm(prompt)
            return self._parse_analysis_response(result)
        except Exception:
            return None

    def generate_improvement_suggestions(
        self, resume: ResumeData
    ) -> List[str]:
        if not self.available:
            return []
        summary = self._build_resume_summary(resume)
        prompt = (
            "Review this resume and suggest specific improvements to make it "
            "more ATS-friendly and appealing to recruiters. Focus on:\n"
            "- Keyword optimization\n"
            "- Quantifiable achievements\n"
            "- Format improvements\n"
            "- Missing sections\n\n"
            f"Resume:\n{summary}\n\n"
            "Return a JSON array of suggestion strings only.\n"
            "Return ONLY valid JSON array. No markdown."
        )
        try:
            result = self._call_llm(prompt)
            parsed = json.loads(result)
            if isinstance(parsed, list):
                return [str(s) for s in parsed[:8]]
            return []
        except Exception:
            return []

    def extract_structured_data(
        self, resume_text: str
    ) -> Optional[ResumeData]:
        if not self.available:
            return None
        prompt = (
            "Extract structured information from this resume. "
            "Return ONLY valid JSON with keys:\n"
            "full_name, email, phone, location, linkedin, github, "
            "portfolio, total_experience_years, "
            "skills (array of {name, category, years_experience, proficiency}), "
            "experiences (array of {title, company, start_date, end_date, "
            "duration_months, description, technologies}), "
            "education (array of {degree, institution, year, gpa, field}), "
            "certifications (array of strings), summary\n\n"
            f"Resume text:\n{resume_text[:6000]}"
        )
        try:
            result = self._call_llm(prompt)
            data = json.loads(result)
            return ResumeData(**data)
        except Exception:
            return None

    def _call_llm(self, prompt: str) -> str:
        if self._openai_client:
            response = self._openai_client.chat.completions.create(
                model=LLM_MODEL,
                messages=[{"role": "user", "content": prompt}],
                temperature=0.1,
                max_tokens=2000,
            )
            content = response.choices[0].message.content or ""
            return self._extract_json(content)
        elif self._genai_configured:
            import google.generativeai as genai
            model = genai.GenerativeModel(
                LLM_MODEL.replace("gemini-", "")
            )
            response = model.generate_content(prompt)
            return self._extract_json(response.text or "")
        return ""

    def _extract_json(self, text: str) -> str:
        json_match = re.search(
            r"```(?:json)?\s*([\s\S]*?)\s*```", text
        )
        if json_match:
            return json_match.group(1).strip()
        brace_start = text.find("{")
        brace_end = text.rfind("}")
        bracket_start = text.find("[")
        bracket_end = text.rfind("]")
        if brace_start != -1 and brace_end > brace_start:
            return text[brace_start : brace_end + 1]
        if bracket_start != -1 and bracket_end > bracket_start:
            return text[bracket_start : bracket_end + 1]
        return text.strip()

    def _parse_skills_response(self, text: str) -> List[Skill]:
        try:
            data = json.loads(text)
            if isinstance(data, list):
                return [Skill(**item) for item in data]
            return []
        except (json.JSONDecodeError, TypeError):
            return []

    def _parse_analysis_response(self, text: str) -> Optional[ATSAnalysis]:
        try:
            data = json.loads(text)
            if "score_details" in data:
                data["score_details"] = ATSScoreDetails(**data["score_details"])
            return ATSAnalysis(**data)
        except (json.JSONDecodeError, TypeError) as e:
            return None

    def _build_resume_summary(self, resume: ResumeData) -> str:
        parts = [
            f"Name: {resume.full_name or 'Unknown'}",
            f"Email: {resume.email or 'N/A'}",
            f"Phone: {resume.phone or 'N/A'}",
            f"Location: {resume.location or 'N/A'}",
            f"Total Experience: {resume.total_experience_years or 'N/A'} years",
        ]
        if resume.skills:
            parts.append(
                "Skills: " + ", ".join(s.name for s in resume.skills)
            )
        if resume.experiences:
            for exp in resume.experiences:
                parts.append(
                    f"Experience: {exp.title} at {exp.company}"
                )
                if exp.description:
                    parts.extend(f"  - {d}" for d in exp.description[:3])
                if exp.technologies:
                    parts.append(
                        "  Tech: " + ", ".join(exp.technologies)
                    )
        if resume.education:
            for edu in resume.education:
                parts.append(
                    f"Education: {edu.degree} from {edu.institution} "
                    f"({edu.year or 'N/A'})"
                )
        if resume.certifications:
            parts.append(
                "Certifications: " + ", ".join(resume.certifications)
            )
        if resume.summary:
            parts.append(f"Summary: {resume.summary[:200]}")
        return "\n".join(parts)


llm_service = LLMService()
