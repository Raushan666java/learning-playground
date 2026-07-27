import os
import time
from typing import List, Optional, Tuple

from app.models.schemas import Citation, AskResponse


class LLMService:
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

    def answer_question(self, question: str, citations: List[Citation]) -> AskResponse:
        start = time.time()

        context_parts = []
        for i, c in enumerate(citations, 1):
            page_info = f" [Page {c.page_number}]" if c.page_number else ""
            context_parts.append(f"[Source {i}]{page_info}: {c.text}")
        context = "\n\n".join(context_parts)

        system_prompt = """You are a precise document analyst. Answer questions based solely on the provided context.
Always cite sources using [Source N] notation. If the context doesn't contain enough information, say so clearly.
Be concise but thorough. Use bullet points for lists."""

        user_prompt = f"""Context from documents:
{context}

Question: {question}

Provide a clear answer with source citations."""

        response = self._client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            temperature=0.3,
            max_tokens=1500,
        )

        answer = response.choices[0].message.content
        elapsed = (time.time() - start) * 1000

        return AskResponse(
            question=question,
            answer=answer,
            citations=citations,
            processing_time_ms=round(elapsed, 2),
        )

    def summarize(self, text: str, max_length: int = 500, include_bullet_points: bool = True) -> Tuple[str, Optional[List[str]]]:
        bullet_instruction = "\n- 3-5 key bullet points covering the most important takeaways" if include_bullet_points else ""

        system_prompt = "You are an expert document summarizer. Create clear, accurate summaries that capture all key information."

        user_prompt = f"""Summarize the following document in {max_length} words or less.
{bullet_instruction}

Document:
{text[:100000]}"""

        response = self._client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            temperature=0.3,
            max_tokens=max_length * 2,
        )

        content = response.choices[0].message.content

        bullet_points = None
        summary = content
        if include_bullet_points:
            parts = content.split("\n\n")
            if len(parts) >= 2:
                summary = parts[0]
                bullets = []
                for p in parts[1:]:
                    for line in p.split("\n"):
                        line = line.strip().lstrip("-*•").strip()
                        if line:
                            bullets.append(line)
                bullet_points = bullets[:5] if bullets else None

        word_count = len(summary.split())
        return summary, bullet_points

    def generate_email_draft(self, context: str, recipient: str = "team@example.com", tone: str = "professional") -> str:
        system_prompt = f"Write a {tone} email based on the context provided. Address it to {recipient}."

        response = self._client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": f"Context:\n{context}\n\nWrite a concise email draft based on this context."},
            ],
            temperature=0.5,
            max_tokens=1000,
        )
        return response.choices[0].message.content
