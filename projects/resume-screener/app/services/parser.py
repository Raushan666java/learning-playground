import re
from typing import List, Optional, Set, Tuple

from app.models.schemas import (
    Education,
    Experience,
    ResumeData,
    Skill,
    SkillCategory,
)

SKILL_KEYWORDS: dict = {
    "language": {
        "python",
        "javascript",
        "typescript",
        "java",
        "c++",
        "c#",
        "go",
        "rust",
        "ruby",
        "php",
        "swift",
        "kotlin",
        "scala",
        "r",
        "sql",
        "bash",
        "powershell",
        "perl",
        "lua",
        "dart",
        "elixir",
        "clojure",
        "haskell",
    },
    "framework": {
        "react",
        "angular",
        "vue",
        "django",
        "flask",
        "fastapi",
        "spring boot",
        "express",
        "next.js",
        "node.js",
        "tensorflow",
        "pytorch",
        "keras",
        "scikit-learn",
        "pandas",
        "numpy",
        "langchain",
        "llamaindex",
        "hugging face",
        "transformers",
        "opencv",
        "selenium",
        "jquery",
        "bootstrap",
        "tailwind",
        "redux",
        "asp.net",
        "rails",
        "laravel",
    },
    "tool": {
        "docker",
        "kubernetes",
        "git",
        "jenkins",
        "github actions",
        "gitlab ci",
        "terraform",
        "ansible",
        "prometheus",
        "grafana",
        "elk stack",
        "kafka",
        "redis",
        "nginx",
        "postman",
        "jira",
        "confluence",
        "slack",
        "vscode",
        "vim",
        "jupyter",
        "mlflow",
        "wandb",
        "airflow",
        "spark",
        "hadoop",
    },
    "database": {
        "mysql",
        "postgresql",
        "mongodb",
        "sqlite",
        "oracle",
        "sql server",
        "cassandra",
        "dynamodb",
        "firebase",
        "supabase",
        "couchdb",
        "neo4j",
        "redis",
        "elasticsearch",
        "snowflake",
        "bigquery",
        "redshift",
    },
    "cloud": {
        "aws",
        "azure",
        "gcp",
        "google cloud",
        "amazon web services",
        "lambda",
        "ec2",
        "s3",
        "sagemaker",
        "vertex ai",
        "bedrock",
        "cloud run",
        "ecs",
        "eks",
        "fargate",
    },
    "soft_skill": {
        "leadership",
        "communication",
        "teamwork",
        "problem solving",
        "critical thinking",
        "time management",
        "project management",
        "agile",
        "scrum",
        "mentoring",
        "presentation",
        "negotiation",
        "conflict resolution",
    },
}

EMAIL_PATTERN = re.compile(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}")
PHONE_PATTERN = re.compile(
    r"(?:\+?\d{1,3}[-.\s]?)?\(?\d{2,4}\)?[-.\s]?\d{3,4}[-.\s]?\d{3,4}"
)
URL_PATTERN = re.compile(r"https?://[^\s]+")
LINKEDIN_PATTERN = re.compile(
    r"(?:https?://)?(?:www\.)?linkedin\.com/in/[a-zA-Z0-9_-]+"
)
GITHUB_PATTERN = re.compile(
    r"(?:https?://)?(?:www\.)?github\.com/[a-zA-Z0-9_-]+"
)

EXPERIENCE_SECTION_PATTERNS = [
    re.compile(r"(experience|employment|work history|work experience)", re.I),
    re.compile(r"professional experience", re.I),
    re.compile(r"career history", re.I),
    re.compile(r"work\s{0,3}experience", re.I),
]

EDUCATION_SECTION_PATTERNS = [
    re.compile(r"(education|academic|qualifications|academic background)", re.I),
    re.compile(r"educational background", re.I),
    re.compile(r"academic qualifications", re.I),
]

SKILLS_SECTION_PATTERNS = [
    re.compile(r"(skills|technical skills|core competencies|expertise)", re.I),
    re.compile(r"key skills", re.I),
    re.compile(r"technologies", re.I),
    re.compile(r"tech stack", re.I),
]

SUMMARY_SECTION_PATTERNS = [
    re.compile(r"(summary|profile|about me|professional summary)", re.I),
    re.compile(r"career objective", re.I),
    re.compile(r"professional profile", re.I),
]

CERTIFICATION_PATTERNS = [
    re.compile(r"(certifications|certificates|licenses|accreditations)", re.I),
    re.compile(r"professional certifications", re.I),
]


class ResumeParser:
    def __init__(self, llm_extraction: bool = False):
        self.llm_extraction = llm_extraction

    def parse(self, raw_text: str) -> ResumeData:
        text = raw_text
        skills = self._extract_skills(text) if not self.llm_extraction else []
        return ResumeData(
            full_name=self._extract_name(text),
            email=self._extract_email(text),
            phone=self._extract_phone(text),
            location=self._extract_location(text),
            linkedin=self._extract_linkedin(text),
            github=self._extract_github(text),
            portfolio=self._extract_portfolio(text),
            total_experience_years=self._extract_total_experience(text),
            skills=skills,
            experiences=self._extract_experiences(text),
            education=self._extract_education(text),
            certifications=self._extract_certifications(text),
            summary=self._extract_summary(text),
            raw_text=text,
        )

    def _extract_name(self, text: str) -> Optional[str]:
        lines = text.strip().split("\n")
        if not lines:
            return None
        first_line = lines[0].strip()
        if first_line and len(first_line.split()) in range(2, 5):
            if not re.search(r"@|http|\d{3}", first_line):
                return first_line
        return None

    def _extract_email(self, text: str) -> Optional[str]:
        match = EMAIL_PATTERN.search(text)
        return match.group(0) if match else None

    def _extract_phone(self, text: str) -> Optional[str]:
        match = PHONE_PATTERN.search(text)
        return match.group(0).strip() if match else None

    def _extract_location(self, text: str) -> Optional[str]:
        location_keywords = [
            r"(?:located in|location|based in|city|state)",
        ]
        for pattern in location_keywords:
            match = re.search(
                rf"{pattern}\s*:?\s*([A-Za-z\s,]+)(?:\n|$)", text, re.I
            )
            if match:
                return match.group(1).strip()
        first_few = "\n".join(text.split("\n")[:10])
        state_city = re.search(
            r"([A-Z][a-z]+(?:[\s,]+[A-Z][a-z]+)*)\s*,\s*([A-Z]{2})", first_few
        )
        if state_city:
            return state_city.group(0)
        return None

    def _extract_linkedin(self, text: str) -> Optional[str]:
        match = LINKEDIN_PATTERN.search(text)
        return match.group(0) if match else None

    def _extract_github(self, text: str) -> Optional[str]:
        match = GITHUB_PATTERN.search(text)
        return match.group(0) if match else None

    def _extract_portfolio(self, text: str) -> Optional[str]:
        urls = URL_PATTERN.findall(text)
        for url in urls:
            if "linkedin" not in url and "github" not in url:
                return url
        return None

    def _extract_total_experience(self, text: str) -> Optional[float]:
        patterns = [
            r"(\d+)\+?\s*years?\s*(?:of\s*)?experience",
            r"experience\s*(?:of\s*)?(\d+)\+?\s*years?",
            r"(\d+)\+?\s*yr(?:s)?\.?\s*(?:of\s*)?exp",
        ]
        for pattern in patterns:
            match = re.search(pattern, text, re.I)
            if match:
                return float(match.group(1))
        year_ranges = re.findall(
            r"(20\d{2})\s*[-–to]+\s*(?:present|current|now|20\d{2})", text, re.I
        )
        if year_ranges:
            years_set = set()
            for y in year_ranges:
                y_int = int(y)
                if 1990 <= y_int <= 2030:
                    years_set.add(y_int)
            if len(years_set) >= 2:
                return float(max(years_set) - min(years_set))
        return None

    def _extract_skills(self, text: str) -> List[Skill]:
        text_lower = text.lower()
        found: Set[str] = set()
        skills_list: List[Skill] = []

        for category, keywords in SKILL_KEYWORDS.items():
            for keyword in keywords:
                pattern = re.compile(
                    r"\b" + re.escape(keyword) + r"\b", re.I
                )
                if pattern.search(text_lower) and keyword not in found:
                    found.add(keyword)
                    skills_list.append(
                        Skill(
                            name=keyword.title(),
                            category=SkillCategory(category),
                        )
                    )
        token_pattern = re.compile(r"#([A-Za-z+#]+)")
        for match in token_pattern.finditer(text):
            skill_name = match.group(1).strip().lower()
            if skill_name not in found:
                found.add(skill_name)
                skills_list.append(
                    Skill(name=skill_name.title(), category=SkillCategory.OTHER)
                )
        return skills_list

    def _extract_experiences(self, text: str) -> List[Experience]:
        experiences: List[Experience] = []
        section_text = self._extract_section_text(text, EXPERIENCE_SECTION_PATTERNS)
        if not section_text:
            return self._fallback_experience_extraction(text)
        blocks = re.split(r"\n\s*\n", section_text)
        for block in blocks:
            exp = self._parse_experience_block(block)
            if exp:
                experiences.append(exp)
        return experiences

    def _parse_experience_block(self, block: str) -> Optional[Experience]:
        lines = [line.strip() for line in block.split("\n") if line.strip()]
        if not lines:
            return None
        title = None
        company = None
        date_range = None
        description: List[str] = []
        tech_used: Set[str] = set()
        for i, line in enumerate(lines):
            if i == 0:
                title_company = re.match(
                    r"(.+?)\s*(?:at|@|,|-)\s*(.+)", line, re.I
                )
                if title_company:
                    title = title_company.group(1).strip()
                    company = title_company.group(2).strip()
                else:
                    title = line
            elif re.search(
                r"(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec|20\d{2})",
                line,
                re.I,
            ):
                date_range = line
            elif line.startswith("-") or line.startswith("•") or line.startswith("*"):
                desc = line.lstrip("-•* ").strip()
                description.append(desc)
                self._extract_tech_from_text(desc, tech_used)
            elif i > 0 and not title:
                title = line
            else:
                self._extract_tech_from_text(line, tech_used)
        if not title:
            return None
        return Experience(
            title=title,
            company=company or "",
            description=description,
            technologies=list(tech_used),
        )

    def _fallback_experience_extraction(self, text: str) -> List[Experience]:
        experiences: List[Experience] = []
        date_pattern = re.compile(
            r"((?:jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\.?\s*20\d{2}\s*[-–to]+\s*(?:(?:jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\.?\s*20\d{2}|present|current|now))",
            re.I,
        )
        lines = text.split("\n")
        i = 0
        while i < len(lines):
            line = lines[i].strip()
            if not line:
                i += 1
                continue
            if date_pattern.search(line):
                title = ""
                company = ""
                desc: List[str] = []
                tech_used: Set[str] = set()
                title_line = lines[i - 1].strip() if i > 0 else ""
                if title_line:
                    tc = re.match(r"(.+?)\s*(?:at|@|,|-)\s*(.+)", title_line, re.I)
                    if tc:
                        title = tc.group(1).strip()
                        company = tc.group(2).strip()
                    else:
                        title = title_line
                j = i + 1
                while j < len(lines) and lines[j].strip():
                    l = lines[j].strip()
                    if l.startswith("-") or l.startswith("•") or l.startswith("*"):
                        desc.append(l.lstrip("-•* ").strip())
                    else:
                        self._extract_tech_from_text(l, tech_used)
                    j += 1
                experiences.append(
                    Experience(
                        title=title or "Unknown Position",
                        company=company or "",
                        description=desc,
                        technologies=list(tech_used),
                    )
                )
                i = j
            else:
                i += 1
        return experiences

    def _extract_tech_from_text(self, text: str, tech_set: Set[str]) -> None:
        text_lower = text.lower()
        for category_keywords in SKILL_KEYWORDS.values():
            for keyword in category_keywords:
                if keyword in text_lower:
                    tech_set.add(keyword.title())

    def _extract_education(self, text: str) -> List[Education]:
        educations: List[Education] = []
        section_text = self._extract_section_text(text, EDUCATION_SECTION_PATTERNS)
        if not section_text:
            return self._fallback_education_extraction(text)
        blocks = re.split(r"\n\s*\n", section_text)
        degree_pattern = re.compile(
            r"(bachelor|master|phd|doctorate|diploma|associate|b\.?s\.?|m\.?s\.?|b\.?tech|m\.?tech|b\.?e\.?|m\.?e\.?|b\.?a\.?|m\.?a\.?|b\.?com|m\.?com|ph\.?d)",
            re.I,
        )
        for block in blocks:
            if not block.strip():
                continue
            match = degree_pattern.search(block)
            if not match:
                continue
            lines = block.strip().split("\n")
            degree = match.group(0).upper()
            institution = ""
            year = None
            gpa = None
            for line in lines:
                year_match = re.search(r"(20\d{2})", line)
                if year_match:
                    year = int(year_match.group(1))
                gpa_match = re.search(
                    r"(?:gpa|cgpa|cgpa)\s*[:\-]?\s*([0-9]+\.[0-9]+)",
                    line,
                    re.I,
                )
                if gpa_match:
                    gpa = float(gpa_match.group(1))
                if not institution and re.search(
                    r"(university|college|institute|school)", line, re.I
                ):
                    institution = line.strip()
            educations.append(
                Education(
                    degree=degree,
                    institution=institution or "",
                    year=year,
                    gpa=gpa,
                )
            )
        return educations

    def _fallback_education_extraction(self, text: str) -> List[Education]:
        educations: List[Education] = []
        degree_pattern = re.compile(
            r"(?:bachelor|master|phd|doctorate|b\.?s\.?|m\.?s\.?|b\.?tech|m\.?tech)"
            r"(?:[^.]*?)(?:university|college|institute)",
            re.I,
        )
        for match in degree_pattern.finditer(text):
            snippet = match.group(0).strip()
            degree_type = "Bachelor"
            if re.search(r"master|m\.?s\.?|m\.?tech", snippet, re.I):
                degree_type = "Master"
            elif re.search(r"phd|doctorate|ph\.?d", snippet, re.I):
                degree_type = "PhD"
            year_match = re.search(r"(20\d{2})", snippet)
            year = int(year_match.group(1)) if year_match else None
            gpa_match = re.search(
                r"(?:gpa|cgpa|cgpa)\s*[:\-]?\s*([0-9]+\.[0-9]+)", snippet, re.I
            )
            gpa = float(gpa_match.group(1)) if gpa_match else None
            inst_match = re.search(
                r"(?:from|at)\s+([A-Za-z\s,]+(?:university|college|institute))",
                snippet,
                re.I,
            )
            educations.append(
                Education(
                    degree=degree_type,
                    institution=inst_match.group(1) if inst_match else "",
                    year=year,
                    gpa=gpa,
                )
            )
        return educations

    def _extract_certifications(self, text: str) -> List[str]:
        certs: List[str] = []
        section_text = self._extract_section_text(text, CERTIFICATION_PATTERNS)
        if not section_text:
            return certs
        lines = section_text.split("\n")
        for line in lines:
            line = line.strip()
            if line and not re.match(
                r"^(certifications|certificates|licenses)", line, re.I
            ):
                certs.append(line.lstrip("-•* ").strip())
        return certs

    def _extract_summary(self, text: str) -> Optional[str]:
        section_text = self._extract_section_text(text, SUMMARY_SECTION_PATTERNS)
        if section_text:
            lines = section_text.split("\n")
            summary_parts = []
            for line in lines:
                line = line.strip()
                if line and not re.match(
                    r"^(summary|profile|about me|professional summary)", line, re.I
                ):
                    summary_parts.append(line)
            if summary_parts:
                return " ".join(summary_parts)
        lines = text.split("\n")[:5]
        summary_parts = [l.strip() for l in lines if l.strip() and len(l) > 50]
        if summary_parts:
            return " ".join(summary_parts[:3])
        return None

    def _extract_section_text(
        self, text: str, section_patterns: List[re.Pattern]
    ) -> Optional[str]:
        lines = text.split("\n")
        start_idx = -1
        end_idx = len(lines)
        for i, line in enumerate(lines):
            for pattern in section_patterns:
                if pattern.match(line.strip()):
                    start_idx = i
                    break
            if start_idx != -1:
                break
        if start_idx == -1:
            return None
        all_section_starts = []
        for pattern in (
            EXPERIENCE_SECTION_PATTERNS
            + EDUCATION_SECTION_PATTERNS
            + SKILLS_SECTION_PATTERNS
            + SUMMARY_SECTION_PATTERNS
            + CERTIFICATION_PATTERNS
        ):
            for i in range(start_idx + 1, len(lines)):
                if pattern.match(lines[i].strip()):
                    all_section_starts.append(i)
        if all_section_starts:
            end_idx = min(all_section_starts)
        return "\n".join(lines[start_idx:end_idx]).strip()


resume_parser = ResumeParser()
