"""Answer generation.

Two implementations behind one interface:

- ExtractiveAnswerer: offline, deterministic, no API key. It selects the best
  supporting sentences from the retrieved chunks. This is what makes the test
  suite and the eval harness reproducible.
- OpenAIAnswerer: the real thing, with the same return shape and explicit
  citations, so swapping does not change callers.

The prompt is written to make "I don't know" the correct output when the
context does not contain the answer. Hallucination is mostly a prompt-design
problem before it is a model problem.
"""

from __future__ import annotations

import re
from typing import Protocol

from .chunking import normalize, split_sentences
from .embeddings import content_token_set

_SYSTEM_PROMPT = (
    "You answer strictly from the provided context. "
    "If the context does not contain the answer, reply exactly: "
    "NOT_FOUND. Never use outside knowledge. "
    "Cite the chunk ids you used in the form [doc::page::n]."
)

# Questions phrased with these want a quantity in the answer, so a sentence that
# actually contains a number is a better candidate than one that merely repeats
# the query words. Without this the answerer happily returns "Refund window:
# ..." for "how long do I have to ask for a refund?".
_QUANTITY_CUES = (
    "how long",
    "how many",
    "how much",
    "how often",
    "how quickly",
    "how soon",
    "what percentage",
    "what rate",
    "when",
    "cost",
    "price",
    "days",
    "limit",
)

_DIGIT = re.compile(r"\d")


class Answerer(Protocol):
    def answer(self, question: str, chunks: list) -> dict: ...


class ExtractiveAnswerer:
    """Sentence-selection answerer. Deterministic, zero cost, no network.

    Selection is greedy set-cover over the query's content terms rather than a
    flat top-3 by term count. A flat ranking happily pads the answer with
    sentences from the *same* document that share one common word, which is how
    "can I change my data region" ended up quoting the workspace-deletion grace
    period. Greedy cover stops as soon as every query term it can satisfy is
    satisfied, so extra sentences must earn their place.
    """

    def __init__(self, max_sentences: int = 3) -> None:
        self.max_sentences = max_sentences

    def answer(self, question: str, chunks: list) -> dict:
        empty = {"answer": "NOT_FOUND", "citations": [], "mode": "extractive"}
        if not chunks:
            return empty

        query_terms = content_token_set(question)
        if not query_terms:
            return empty

        wants_quantity = any(cue in question.lower() for cue in _QUANTITY_CUES)

        pool: list[dict] = []
        seen: set[str] = set()
        for order, record in enumerate(chunks):
            chunk = record["chunk"]
            for position, sentence in enumerate(split_sentences(chunk.text)):
                key = sentence.lower()
                if key in seen:
                    continue
                seen.add(key)
                overlap = content_token_set(sentence) & query_terms
                if not overlap:
                    continue
                pool.append(
                    {
                        "sentence": sentence,
                        "chunk": chunk,
                        "overlap": overlap,
                        "order": order,
                        "position": position,
                        "has_digit": bool(_DIGIT.search(sentence)),
                    }
                )

        if not pool:
            return empty

        chosen: list[dict] = []
        covered: set[str] = set()
        while pool and len(chosen) < self.max_sentences:
            best = max(
                pool,
                key=lambda item: (
                    len(item["overlap"] - covered),      # new information first
                    item["has_digit"] and wants_quantity,
                    len(item["overlap"]),
                    len(item["sentence"]),
                    -item["order"],
                    -item["position"],
                ),
            )
            if not (best["overlap"] - covered):
                break
            chosen.append(best)
            covered |= best["overlap"]
            pool.remove(best)
            if query_terms <= covered:
                break

            # Follow-up sentences must stay inside the document that supplied the
            # primary answer. Set-cover alone will happily bolt a sentence from
            # an unrelated document onto the answer just because it contains one
            # incidental word ("as long as" covering "long" in a refund
            # question). For an extractive stand-in, a single-document answer is
            # more trustworthy than a wider but incoherent one.
            pool = [item for item in pool if item["chunk"].doc_id == chosen[0]["chunk"].doc_id]

        citations: list[str] = []
        for item in chosen:
            if item["chunk"].chunk_id not in citations:
                citations.append(item["chunk"].chunk_id)

        return {
            "answer": normalize(" ".join(item["sentence"] for item in chosen)),
            "citations": citations,
            "mode": "extractive",
        }


class OpenAIAnswerer:
    def __init__(self, api_key: str, model: str = "gpt-4o-mini") -> None:
        from openai import OpenAI

        self._client = OpenAI(api_key=api_key)
        self._model = model

    def answer(self, question: str, chunks: list) -> dict:
        if not chunks:
            return {"answer": "NOT_FOUND", "citations": [], "mode": "openai"}

        context = "\n\n".join(
            f"[{record['chunk'].chunk_id}] {record['chunk'].text}" for record in chunks
        )
        response = self._client.chat.completions.create(
            model=self._model,
            temperature=0,
            messages=[
                {"role": "system", "content": _SYSTEM_PROMPT},
                {"role": "user", "content": f"Context:\n{context}\n\nQuestion: {question}"},
            ],
        )
        text = (response.choices[0].message.content or "").strip()
        citations = re.findall(r"\[([^\]]+::p\d+::\d+)\]", text)
        for record in chunks:
            chunk_id = record["chunk"].chunk_id
            if chunk_id in text and chunk_id not in citations:
                citations.append(chunk_id)

        return {"answer": text, "citations": citations, "mode": "openai"}


def get_answerer(provider: str, api_key: str | None = None,
                 model: str = "gpt-4o-mini") -> Answerer:
    if provider == "extractive":
        return ExtractiveAnswerer()
    if provider == "openai":
        if not api_key:
            raise ValueError("RAG_OPENAI_API_KEY is required for the openai answerer")
        return OpenAIAnswerer(api_key=api_key, model=model)
    raise ValueError(f"unknown answerer: {provider}")
