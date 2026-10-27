"""Sentence-aware chunking.

Why not fixed-width character windows? A cut in the middle of a sentence
destroys the semantic unit the embedder is trying to represent. We split on
sentence boundaries and only fall back to a hard cut for pathological input
(a single 5000-character sentence).
"""

from __future__ import annotations

import re
from dataclasses import dataclass

_SENTENCE_SPLIT = re.compile(r"(?<=[.!?])\s+")
_WHITESPACE = re.compile(r"\s+")
_MD_HEADING = re.compile(r"(?m)^\s*#{1,6}\s*(.*)$")
_MD_BULLET = re.compile(r"(?m)^\s*[-*+]\s+")


@dataclass(frozen=True)
class Chunk:
    chunk_id: str
    doc_id: str
    text: str
    page: int
    start: int
    end: int


def _heading_to_sentence(match: re.Match[str]) -> str:
    """Turn '## Refund window' into 'Refund window: ' so it prefixes its section.

    A heading terminated with a period becomes its own sentence, and because it
    is short and contains only query terms it then *outranks* the real answer
    sentence during extraction. Terminating with a colon instead merges it into
    the section body, so the retrieved unit reads as one informative sentence.
    """
    title = match.group(1).strip().rstrip("#").strip().rstrip(".:").strip()
    return f"{title}: " if title else ""


def strip_markdown(text: str) -> str:
    text = _MD_HEADING.sub(_heading_to_sentence, text)
    text = _MD_BULLET.sub("", text)
    for marker in ("**", "__", "`"):
        text = text.replace(marker, "")
    return text


def normalize(text: str) -> str:
    return _WHITESPACE.sub(" ", strip_markdown(text)).strip()


def split_sentences(text: str) -> list[str]:
    text = normalize(text)
    if not text:
        return []
    return [s.strip() for s in _SENTENCE_SPLIT.split(text) if s.strip()]


def _overlap_tail(sentences: list[str], overlap: int) -> list[str]:
    """Take the smallest suffix of `sentences` that reaches `overlap` chars."""
    tail: list[str] = []
    total = 0
    for sentence in reversed(sentences):
        if tail and total + len(sentence) > overlap:
            break
        tail.insert(0, sentence)
        total += len(sentence) + 1
    return tail


def chunk_text(text: str, size: int = 800, overlap: int = 120) -> list[str]:
    """Split text into overlapping, sentence-aligned chunks."""
    if size <= 0:
        raise ValueError("size must be positive")
    if overlap < 0 or overlap >= size:
        raise ValueError("overlap must be >= 0 and < size")

    sentences = split_sentences(text)
    if not sentences:
        return []

    chunks: list[str] = []
    buffer: list[str] = []
    buffer_len = 0

    for sentence in sentences:
        # Hard-cut pathological single sentences.
        if len(sentence) > size:
            if buffer:
                chunks.append(" ".join(buffer))
                buffer, buffer_len = [], 0
            for i in range(0, len(sentence), size - overlap):
                piece = sentence[i : i + size]
                if piece.strip():
                    chunks.append(piece)
            continue

        if buffer and buffer_len + len(sentence) + 1 > size:
            chunks.append(" ".join(buffer))
            buffer = _overlap_tail(buffer, overlap)
            buffer_len = sum(len(s) + 1 for s in buffer)

        buffer.append(sentence)
        buffer_len += len(sentence) + 1

    if buffer:
        chunks.append(" ".join(buffer))

    return [c for c in chunks if c.strip()]


def chunk_document(
    doc_id: str,
    text: str,
    size: int = 800,
    overlap: int = 120,
    page: int = 1,
) -> list[Chunk]:
    """Chunk a document and stamp each chunk with traceable offsets."""
    out: list[Chunk] = []
    cursor = 0
    for i, body in enumerate(chunk_text(text, size=size, overlap=overlap)):
        start = text.find(body[:60], cursor) if body else -1
        if start < 0:
            start = cursor
        end = start + len(body)
        cursor = start + 1
        out.append(
            Chunk(
                chunk_id=f"{doc_id}::p{page}::{i}",
                doc_id=doc_id,
                text=body,
                page=page,
                start=start,
                end=end,
            )
        )
    return out
