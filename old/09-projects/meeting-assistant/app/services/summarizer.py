import os
import re
import json
from datetime import datetime
from typing import List, Optional, Tuple

from app.models.schemas import SummaryResponse, ActionItem


class MeetingSummarizer:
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

    def summarize(
        self,
        transcript: str,
        title: Optional[str] = None,
        duration_minutes: float = 0,
        attendees: Optional[List[str]] = None,
    ) -> SummaryResponse:
        system_prompt = """You are an expert meeting summarizer. Analyze the transcript and produce a structured summary.
Extract:
1. A concise summary (2-3 paragraphs)
2. Key points (bullet list, 5-8 items)
3. Action items with assignees and priorities
4. Key decisions made
5. Meeting title

Format your response as JSON with keys: title, summary, key_points (array), action_items (array of {task, assignee, priority, deadline}), decisions (array)."""

        user_prompt = f"""Meeting transcript ({duration_minutes:.1f} minutes):
{transcript[:100000]}

Produce a structured JSON summary as specified."""

        response = self._client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            temperature=0.3,
            max_tokens=3000,
            response_format={"type": "json_object"},
        )

        content = response.choices[0].message.content

        try:
            data = json.loads(content)
        except json.JSONDecodeError:
            data = self._parse_fallback(content)

        action_items = []
        for item in data.get("action_items", []):
            if isinstance(item, dict):
                action_items.append(ActionItem(
                    task=item.get("task", item.get("action", "")),
                    assignee=item.get("assignee"),
                    priority=item.get("priority", "medium"),
                    deadline=item.get("deadline"),
                ))

        return SummaryResponse(
            meeting_id="",
            title=data.get("title", title or "Meeting Summary"),
            date=datetime.utcnow().strftime("%Y-%m-%d"),
            duration_minutes=round(duration_minutes, 1),
            summary=data.get("summary", ""),
            key_points=data.get("key_points", []),
            action_items=action_items,
            decisions=data.get("decisions"),
            attendees=attendees,
        )

    def _parse_fallback(self, text: str) -> dict:
        result = {"title": "Meeting Summary", "summary": "", "key_points": [], "action_items": [], "decisions": []}

        title_match = re.search(r'(?:^|\n)#{1,3}\s*(.*?)(?:\n|$)', text)
        if title_match:
            result["title"] = title_match.group(1).strip()

        summary_match = re.search(r'(?:Summary|Overview)[:\s]+(.*?)(?:\n\n|\n#{1,3}|\Z)', text, re.DOTALL)
        if summary_match:
            result["summary"] = summary_match.group(1).strip()

        points = re.findall(r'[-*•]\s*(.*?)(?:\n|$)', text)
        if points:
            result["key_points"] = [p.strip() for p in points[:8]]

        tasks = re.findall(r'(?:TODO|Action|Task)[:\s]+(.*?)(?:\n|$)', text, re.IGNORECASE)
        if tasks:
            result["action_items"] = [{"task": t.strip(), "priority": "medium"} for t in tasks]

        decisions = re.findall(r'(?:Decision|Decided)[:\s]+(.*?)(?:\n|$)', text, re.IGNORECASE)
        if decisions:
            result["decisions"] = [d.strip() for d in decisions]

        return result

    def generate_title(self, transcript: str) -> str:
        try:
            response = self._client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "Generate a concise meeting title (under 8 words) from this transcript. Return only the title."},
                    {"role": "user", "content": transcript[:5000]},
                ],
                temperature=0.3,
                max_tokens=30,
            )
            return response.choices[0].message.content.strip().strip('"')
        except Exception:
            return "Meeting Transcript"
