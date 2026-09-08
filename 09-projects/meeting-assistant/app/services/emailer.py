import os
from typing import List

from app.models.schemas import EmailDraftResponse, SummaryResponse


class EmailService:
    def __init__(self):
        self.api_key = os.getenv("OPENAI_API_KEY", "")
        self.model = os.getenv("LLM_MODEL", "gpt-4o-mini")

    @property
    def _client(self):
        try:
            from openai import OpenAI
            return OpenAI(api_key=self.api_key)
        except ImportError:
            raise ImportError("openai is required. Install with: pip install openai")

    def generate_draft(
        self,
        summary: SummaryResponse,
        recipients: List[str],
        tone: str = "professional",
        include_minutes: bool = True,
    ) -> EmailDraftResponse:
        tone_guide = {
            "professional": "Clear, concise, and business-appropriate. Use standard email format.",
            "casual": "Friendly and approachable. Use conversational language.",
            "formal": "Highly formal language suitable for executive communication.",
        }.get(tone, "Professional and clear.")

        action_items_text = "\n".join(
            [f"- {a.task}" + (f" (Assignee: {a.assignee})" if a.assignee else "") for a in summary.action_items]
        ) if summary.action_items else "None identified."

        minutes_section = ""
        if include_minutes:
            minutes_section = f"""
Key Points:
{chr(10).join(['- ' + kp for kp in summary.key_points]) if summary.key_points else 'N/A'}

Action Items:
{action_items_text}
"""

        system_prompt = f"""You are an executive assistant drafting a follow-up email for a meeting.
Tone: {tone_guide}
Keep the email under 300 words. Include:
1. A clear subject line
2. Brief recap of the meeting
3. Key action items
4. Next steps

Return ONLY the subject on the first line, then a blank line, then the email body."""

        user_prompt = f"""Meeting: {summary.title}
Date: {summary.date}
Duration: {summary.duration_minutes} min

Summary:
{summary.summary}
{minutes_section}

Recipients: {', '.join(recipients)}

Draft the follow-up email."""

        response = self._client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            temperature=0.5,
            max_tokens=1000,
        )

        content = response.choices[0].message.content.strip()

        lines = content.split("\n", 2)
        subject = lines[0].replace("Subject:", "").replace("subject:", "").strip()
        body = lines[2] if len(lines) > 2 else lines[1] if len(lines) > 1 else content

        return EmailDraftResponse(
            meeting_id="",
            subject=subject,
            body=body.strip(),
            recipients=recipients,
            tone=tone,
        )
