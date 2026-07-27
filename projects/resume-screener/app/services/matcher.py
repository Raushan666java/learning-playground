import re
from difflib import SequenceMatcher
from typing import List, Set, Tuple

from app.models.schemas import (
    ATSAnalysis,
    ATSScoreDetails,
    Education,
    Experience,
    JobDescription,
    ResumeData,
    Skill,
)


class ATSMatcher:
    def match(
        self, resume: ResumeData, jd: Optional[JobDescription] = None
    ) -> ATSAnalysis:
        if not jd:
            return self._score_without_jd(resume)
        resume_skills_lower = {s.name.lower() for s in resume.skills}
        jd_required_lower = {s.lower() for s in jd.required_skills}
        jd_preferred_lower = {s.lower() for s in jd.preferred_skills}
        all_jd_skills = jd_required_lower | jd_preferred_lower
        matched, missing = self._match_skills(
            resume_skills_lower, jd_required_lower
        )
        preferred_matched = resume_skills_lower & jd_preferred_lower
        matched.update(preferred_matched)
        matched_skills = sorted(
            s.title() for s in matched if s in resume_skills_lower
        )
        missing_skills = sorted(s.title() for s in missing)

        skills_match = self._compute_skills_score(
            len(matched), len(jd_required_lower), len(preferred_matched),
            len(jd_preferred_lower)
        )
        experience_match = self._compute_experience_score(
            resume.total_experience_years, jd.min_experience_years
        )
        education_match = self._compute_education_score(
            resume.education, jd.education_requirement
        )
        keyword_density = self._compute_keyword_density(
            resume.raw_text, all_jd_skills
        )
        format_score = self._compute_format_score(resume)

        overall = (
            skills_match * 0.40
            + experience_match * 0.25
            + education_match * 0.15
            + keyword_density * 0.10
            + format_score * 0.10
        )

        matched_exp = True
        if jd.min_experience_years and resume.total_experience_years is not None:
            matched_exp = resume.total_experience_years >= jd.min_experience_years
        matched_edu = True
        if jd.education_requirement:
            matched_edu = self._meets_education_requirement(
                resume.education, jd.education_requirement
            )

        suggestions = self._generate_suggestions(
            missing_skills, matched_exp, matched_edu, skills_match, resume
        )
        strengths = self._find_strengths(
            resume, matched_skills, skills_match
        )
        weaknesses = self._find_weaknesses(
            missing_skills, matched_exp, matched_edu, format_score
        )

        return ATSAnalysis(
            overall_score=round(overall, 1),
            score_details=ATSScoreDetails(
                skills_match=round(skills_match, 1),
                experience_match=round(experience_match, 1),
                education_match=round(education_match, 1),
                keyword_density=round(keyword_density, 1),
                format_score=round(format_score, 1),
            ),
            matched_skills=matched_skills,
            missing_skills=missing_skills,
            matched_experience=matched_exp,
            matched_education=matched_edu,
            suggestions=suggestions,
            strengths=strengths,
            weaknesses=weaknesses,
        )

    def _score_without_jd(self, resume: ResumeData) -> ATSAnalysis:
        num_skills = len(resume.skills)
        num_exp = len(resume.experiences)
        num_edu = len(resume.education)
        has_summary = 1 if resume.summary else 0
        has_contact = sum([
            1 if resume.email else 0,
            1 if resume.phone else 0,
        ])
        format_score = min(
            100, 40 + num_skills * 3 + num_exp * 5 + num_edu * 5
            + has_summary * 10 + has_contact * 5
        )
        return ATSAnalysis(
            overall_score=format_score,
            score_details=ATSScoreDetails(
                skills_match=0.0,
                experience_match=0.0,
                education_match=0.0,
                keyword_density=0.0,
                format_score=format_score,
            ),
            matched_skills=[],
            missing_skills=[],
            matched_experience=True,
            matched_education=True,
            suggestions=[
                "Upload a job description to get detailed ATS analysis",
                "Add more quantifiable achievements to your experience"
            ],
            strengths=[],
            weaknesses=[],
        )

    def _match_skills(
        self, resume_skills: Set[str], jd_skills: Set[str]
    ) -> Tuple[Set[str], Set[str]]:
        matched: Set[str] = set()
        for jd_skill in jd_skills:
            for res_skill in resume_skills:
                if self._skills_match(jd_skill, res_skill):
                    matched.add(jd_skill)
                    break
        missing = jd_skills - matched
        return matched, missing

    def _skills_match(self, skill1: str, skill2: str) -> bool:
        if skill1 == skill2:
            return True
        s1 = re.sub(r"[^a-z0-9+]", "", skill1)
        s2 = re.sub(r"[^a-z0-9+]", "", skill2)
        if s1 == s2:
            return True
        ratio = SequenceMatcher(None, s1, s2).ratio()
        if ratio > 0.85:
            return True
        common_aliases = {
            ("aws", "amazon web services"),
            ("gcp", "google cloud"),
            ("azure", "microsoft azure"),
            ("ml", "machine learning"),
            ("ai", "artificial intelligence"),
            ("nlp", "natural language processing"),
            ("js", "javascript"),
            ("ts", "typescript"),
            ("reactjs", "react"),
            ("nodejs", "node.js"),
            ("expressjs", "express"),
        }
        pair = tuple(sorted([skill1, skill2]))
        if pair in common_aliases:
            return True
        return False

    def _compute_skills_score(
        self,
        matched_required: int,
        total_required: int,
        matched_preferred: int,
        total_preferred: int,
    ) -> float:
        if total_required == 0 and total_preferred == 0:
            return 100.0
        required_score = 0.0
        if total_required > 0:
            required_score = (matched_required / total_required) * 100
        bonus = 0.0
        if total_preferred > 0:
            bonus = (matched_preferred / total_preferred) * 20
        return min(100.0, required_score + bonus)

    def _compute_experience_score(
        self,
        candidate_years: Optional[float],
        required_years: Optional[float],
    ) -> float:
        if not required_years:
            return 100.0
        if candidate_years is None:
            return 0.0
        if candidate_years >= required_years:
            ratio = min(candidate_years / required_years, 3.0)
            return min(100.0, 80.0 + (ratio - 1.0) * 10)
        return max(0.0, (candidate_years / required_years) * 60)

    def _compute_education_score(
        self,
        education: List[Education],
        requirement: Optional[str],
    ) -> float:
        if not requirement:
            return 100.0
        if not education:
            return 0.0
        edu_levels = {
            "high school": 1,
            "diploma": 2,
            "associate": 3,
            "bachelor": 4,
            "b.s.": 4,
            "b.tech": 4,
            "master": 5,
            "m.s.": 5,
            "m.tech": 5,
            "phd": 6,
            "doctorate": 6,
        }
        req_level = 0
        for key, level in edu_levels.items():
            if key in requirement.lower():
                req_level = level
                break
        max_candidate_level = 0
        for edu in education:
            for key, level in edu_levels.items():
                if key in edu.degree.lower():
                    max_candidate_level = max(max_candidate_level, level)
                    break
        if max_candidate_level == 0:
            return 50.0
        if max_candidate_level >= req_level:
            return 100.0
        return (max_candidate_level / req_level) * 80

    def _meets_education_requirement(
        self, education: List[Education], requirement: str
    ) -> bool:
        return self._compute_education_score(education, requirement) >= 100

    def _compute_keyword_density(
        self, resume_text: str, jd_skills: Set[str]
    ) -> float:
        if not jd_skills or not resume_text:
            return 0.0
        text_lower = resume_text.lower()
        found_count = 0
        for skill in jd_skills:
            pattern = re.compile(r"\b" + re.escape(skill) + r"\b", re.I)
            if pattern.search(text_lower):
                found_count += 1
        ratio = found_count / len(jd_skills)
        return min(100.0, ratio * 100)

    def _compute_format_score(self, resume: ResumeData) -> float:
        score = 50.0
        if resume.full_name:
            score += 5
        if resume.email:
            score += 5
        if resume.phone:
            score += 5
        if resume.linkedin:
            score += 5
        if resume.github:
            score += 3
        if resume.summary:
            score += 5
        if len(resume.skills) >= 5:
            score += 5
        if len(resume.experiences) >= 1:
            score += 7
        if len(resume.education) >= 1:
            score += 5
        has_bullets = any(
            len(exp.description) >= 2 for exp in resume.experiences
        )
        if has_bullets:
            score += 5
        text = resume.raw_text
        if len(text) > 500:
            score += 2
        uncommon_words = set(
            w for w in re.findall(r"[A-Z][a-z]{3,}", text)
        )
        if len(uncommon_words) > 20:
            score += 3
        return min(100.0, score)

    def _generate_suggestions(
        self,
        missing_skills: List[str],
        matched_exp: bool,
        matched_edu: bool,
        skills_score: float,
        resume: ResumeData,
    ) -> List[str]:
        suggestions = []
        if missing_skills:
            suggestions.append(
                f"Add these missing skills to your resume: "
                f"{', '.join(missing_skills[:8])}"
            )
            suggestions.append(
                "Incorporate missing skills through project descriptions "
                "and work experience bullet points"
            )
        if not matched_exp:
            suggestions.append(
                "Highlight relevant coursework, internships, "
                "and projects to offset experience gap"
            )
        if not matched_edu:
            suggestions.append(
                "Consider adding certifications or relevant training "
                "programs to supplement education"
            )
        if skills_score < 50:
            suggestions.append(
                "Tailor your resume for each application by "
                "aligning keywords with the job description"
            )
        if not resume.summary:
            suggestions.append(
                "Add a professional summary at the top of your resume "
                "to provide context for recruiters"
            )
        if not resume.linkedin:
            suggestions.append(
                "Include your LinkedIn profile URL for better "
                "recruiter visibility"
            )
        if resume.total_experience_years is None:
            suggestions.append(
                "Clearly mention your total years of experience "
                "in the resume header"
            )
        if len(missing_skills) > 5:
            suggestions.append(
                "Consider earning certifications in highly demanded "
                "missing skills to improve match rate"
            )
        suggestions.append(
            "Use action verbs and quantify achievements "
            "(e.g., 'Increased efficiency by 30%')"
        )
        return suggestions[:8]

    def _find_strengths(
        self,
        resume: ResumeData,
        matched_skills: List[str],
        skills_score: float,
    ) -> List[str]:
        strengths = []
        if skills_score >= 80:
            strengths.append("Strong skill alignment with job requirements")
        if len(resume.skills) >= 10:
            strengths.append("Broad technical skill set")
        if len(resume.experiences) >= 3:
            strengths.append("Substantial work experience across multiple roles")
        if resume.total_experience_years and resume.total_experience_years >= 5:
            strengths.append(f"Over {int(resume.total_experience_years)} years "
                             f"of professional experience")
        if resume.linkedin:
            strengths.append("Professional online presence (LinkedIn)")
        if resume.github:
            strengths.append("Active GitHub profile showcases work samples")
        if resume.summary:
            strengths.append("Well-crafted professional summary")
        if matched_skills:
            strengths.append(
                f"Resume contains {len(matched_skills)} of the "
                f"requested skills"
            )
        return strengths[:5]

    def _find_weaknesses(
        self,
        missing_skills: List[str],
        matched_exp: bool,
        matched_edu: bool,
        format_score: float,
    ) -> List[str]:
        weaknesses = []
        if missing_skills:
            weaknesses.append(
                f"Missing {len(missing_skills)} key skills required for the role"
            )
        if not matched_exp:
            weaknesses.append(
                "Experience level below minimum requirement"
            )
        if not matched_edu:
            weaknesses.append(
                "Education background does not meet requirement"
            )
        if format_score < 60:
            weaknesses.append(
                "Resume format could be optimized for ATS parsing"
            )
        if len(missing_skills) > 10:
            weaknesses.append(
                "Significant skill gap - consider upskilling before applying"
            )
        return weaknesses[:4]


ats_matcher = ATSMatcher()
