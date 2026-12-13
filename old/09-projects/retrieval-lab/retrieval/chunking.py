"""Chunking, and the three bugs every naive implementation has.

Read this file with the corpus open. Each function exists because the previous
one breaks on some real document.

    chunk_fixed()       -> the boundary bug
    chunk_overlapping() -> fixes the boundary, creates duplicates
    chunk_structural()  -> fixes tables, costs more code

The lesson is not "use structural chunking". The lesson is that chunk size and
overlap are a trade you make per document type, and you should be able to say
what you traded away.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

from .corpus import Page


@dataclass(frozen=True)
class Chunk:
    """A retrievable unit. `page` travels with the text - that is what makes citations work."""

    chunk_id: str
    doc_id: str
    page: int
    text: str
    start: int  # character offset inside the page

    def __len__(self) -> int:
        return len(self.text)


def chunk_fixed(doc_id: str, page: Page, size: int = 1000) -> list[Chunk]:
    """Cut every page into fixed-size pieces with no overlap.

    Bug it has: a sentence that straddles the cut is destroyed. Half of it ends
    chunk 1, half starts chunk 2, and neither chunk contains the full sentence -
    so neither can answer a question about it.

    Bug it also has: a table is cut at an arbitrary character, not at a row
    boundary, so the header and its rows end up in different chunks and the
    numbers become meaningless.
    """
    text = page.text
    chunks: list[Chunk] = []
    for index, start in enumerate(range(0, len(text), size)):
        piece = text[start : start + size]
        if not piece.strip():
            continue
        chunks.append(
            Chunk(
                chunk_id=f"{doc_id}/p{page.number}/c{index}",
                doc_id=doc_id,
                page=page.number,
                text=piece,
                start=start,
            )
        )
    return chunks


def chunk_overlapping(
    doc_id: str,
    page: Page,
    size: int = 1000,
    overlap: int = 200,
) -> list[Chunk]:
    """Fixed size with overlap. This is what most RAG tutorials ship.

    It fixes the boundary bug. It introduces two new ones:

      1. Storage grows by overlap/size. At 20% you store 20% more text.
      2. Adjacent chunks share text, so a query can retrieve the SAME passage
         twice and waste half your context budget. You must deduplicate before
         building the prompt, and almost nobody does.
    """
    if overlap >= size:
        raise ValueError("overlap must be smaller than size, or you loop forever")

    text = page.text
    step = size - overlap
    chunks: list[Chunk] = []
    start = 0
    index = 0
    while start < len(text):
        piece = text[start : start + size]
        if piece.strip():
            chunks.append(
                Chunk(
                    chunk_id=f"{doc_id}/p{page.number}/o{index}",
                    doc_id=doc_id,
                    page=page.number,
                    text=piece,
                    start=start,
                )
            )
        index += 1
        start += step
    return chunks


def chunk_structural(doc_id: str, page: Page, max_chars: int = 1000) -> list[Chunk]:
    """Split on paragraph boundaries first, then pack, then hard-cap.

    This is the upgrade you should describe in an interview. It costs more code
    and it is what stops a table from being cut in half, because a table is a
    paragraph.

    Remaining limitation, stated honestly: a paragraph longer than max_chars is
    still hard-cut, and a table wider than max_chars still splits. The real fix
    for tables is to extract them as rows, not text - that is a different project.
    """
    text = page.text
    blocks = re.split(r"\n\s*\n", text)

    chunks: list[Chunk] = []
    buffer = ""
    buffer_start = 0
    offset = 0
    index = 0

    def flush() -> None:
        nonlocal buffer, index
        if buffer.strip():
            chunks.append(
                Chunk(
                    chunk_id=f"{doc_id}/p{page.number}/s{index}",
                    doc_id=doc_id,
                    page=page.number,
                    text=buffer.strip(),
                    start=buffer_start,
                )
            )
            index += 1
        buffer = ""

    for block in blocks:
        block_len = len(block)

        # A paragraph too big for one chunk is hard-cut; there is no better option
        # without a semantic splitter, and pretending otherwise is dishonest.
        if block_len > max_chars:
            flush()
            for cut in range(0, block_len, max_chars):
                piece = block[cut : cut + max_chars]
                if piece.strip():
                    chunks.append(
                        Chunk(
                            chunk_id=f"{doc_id}/p{page.number}/s{index}",
                            doc_id=doc_id,
                            page=page.number,
                            text=piece.strip(),
                            start=offset + cut,
                        )
                    )
                    index += 1
            offset += block_len + 2
            continue

        if len(buffer) + block_len + 2 > max_chars:
            flush()
            buffer_start = offset
        buffer = f"{buffer}\n\n{block}" if buffer else block
        offset += block_len + 2

    flush()
    return chunks


def chunk_document(doc, strategy: str = "structural", **kwargs) -> list[Chunk]:
    """Apply one strategy across every page of a document."""
    out: list[Chunk] = []
    for page in doc.pages:
        if strategy == "fixed":
            out.extend(chunk_fixed(doc.doc_id, page, **kwargs))
        elif strategy == "overlapping":
            out.extend(chunk_overlapping(doc.doc_id, page, **kwargs))
        elif strategy == "structural":
            # `size` is the shared knob across strategies; structural calls it max_chars.
            size = kwargs.get("size", 1000)
            rest = {k: v for k, v in kwargs.items() if k != "size"}
            out.extend(chunk_structural(doc.doc_id, page, max_chars=size, **rest))
        else:
            raise ValueError(f"unknown strategy: {strategy}")
    return out


def deduplicate(chunks: list[Chunk]) -> list[Chunk]:
    """Drop chunks whose normalised text is identical.

    Necessary whenever overlap > 0, because overlapping chunks can both rank in
    the top-k. Without this, top-4 can mean two useful passages and two copies.
    """
    seen: set[str] = set()
    kept: list[Chunk] = []
    for chunk in chunks:
        key = " ".join(chunk.text.lower().split())
        if key in seen:
            continue
        seen.add(key)
        kept.append(chunk)
    return kept
