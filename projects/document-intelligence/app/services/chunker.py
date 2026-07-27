import re
from typing import List, Optional


class TextChunker:
    def __init__(self, strategy: str = "recursive", chunk_size: int = 1000, overlap: int = 200):
        self.strategy = strategy
        self.chunk_size = chunk_size
        self.overlap = overlap

    def chunk(self, text: str) -> List[str]:
        strategies = {
            "fixed": self._fixed_chunk,
            "recursive": self._recursive_chunk,
            "semantic": self._semantic_chunk,
        }
        if self.strategy not in strategies:
            raise ValueError(f"Unknown strategy: {self.strategy}. Choose from: {list(strategies.keys())}")
        return strategies[self.strategy](text)

    def _fixed_chunk(self, text: str) -> List[str]:
        chunks = []
        for i in range(0, len(text), self.chunk_size - self.overlap):
            chunk = text[i : i + self.chunk_size]
            if chunk.strip():
                chunks.append(chunk.strip())
        return chunks

    def _recursive_chunk(self, text: str) -> List[str]:
        separators = ["\n\n", "\n", ". ", "! ", "? ", "; ", ", ", " "]
        chunks = []
        current = text

        while current:
            if len(current) <= self.chunk_size:
                if current.strip():
                    chunks.append(current.strip())
                break

            split_idx = self._find_split(current, separators)
            if split_idx == -1:
                split_idx = self.chunk_size

            chunk = current[:split_idx].strip()
            if chunk:
                chunks.append(chunk)

            current = current[max(0, split_idx - self.overlap) :]

        return chunks

    def _find_split(self, text: str, separators: List[str]) -> int:
        for sep in separators:
            idx = text.rfind(sep, 0, self.chunk_size)
            if idx != -1:
                return idx + len(sep)
        return -1

    def _semantic_chunk(self, text: str) -> List[str]:
        paragraphs = re.split(r"\n\s*\n", text)
        chunks = []
        current_chunk = ""

        for para in paragraphs:
            para = para.strip()
            if not para:
                continue

            if len(current_chunk) + len(para) + 2 <= self.chunk_size:
                current_chunk = current_chunk + "\n\n" + para if current_chunk else para
            else:
                if current_chunk:
                    chunks.append(current_chunk)

                if len(para) > self.chunk_size:
                    sub_chunks = self._fixed_chunk(para)
                    chunks.extend(sub_chunks[:-1])
                    current_chunk = sub_chunks[-1] if sub_chunks else para
                else:
                    current_chunk = para

        if current_chunk:
            chunks.append(current_chunk)

        return chunks
