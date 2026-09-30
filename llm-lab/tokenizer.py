"""Step 3 - CLEAN & TOKENIZE: a tiny character-level tokenizer.

Real LLMs use BPE (Byte-Pair Encoding) over a ~150k vocab. By using a
*character* level tokenizer we keep the exact same idea in ~50 lines:

    text   --encode-->  list[int]
    list[int] --decode--> text

The tokenizer is fitted on the corpus: it learns the vocab of unique chars.
It also reserves an UNK token (id 0) so unseen characters (e.g. uppercase
text that never appeared in a lowercase corpus) map to 0 instead of crashing
-- exactly like a real tokenizer's <unk>.
"""

from __future__ import annotations

import json
import pathlib
from dataclasses import dataclass
from typing import Iterable

UNK = "<unk>"
UNK_ID = 0


@dataclass
class CharTokenizer:
    """Map every unique character to an integer id (and back)."""

    stoi: dict[str, int]
    itos: dict[int, str]

    @classmethod
    def fit(cls, text: str) -> "CharTokenizer":
        itos: dict[int, str] = {UNK_ID: UNK}
        stoi: dict[str, int] = {UNK: UNK_ID}
        for i, ch in enumerate(sorted(set(text)), start=1):
            stoi[ch] = i
            itos[i] = ch
        return cls(stoi=stoi, itos=itos)

    @property
    def vocab_size(self) -> int:
        return len(self.stoi)

    def encode(self, text: str) -> list[int]:
        return [self.stoi.get(ch, UNK_ID) for ch in text]

    def decode(self, ids: Iterable[int]) -> str:
        out = []
        for i in ids:
            ch = self.itos.get(i, UNK)
            if ch != UNK:
                out.append(ch)
        return "".join(out)

    def save(self, path: pathlib.Path) -> None:
        path.write_text(json.dumps(self.stoi), encoding="utf-8")

    @classmethod
    def load(cls, path: pathlib.Path) -> "CharTokenizer":
        stoi = json.loads(path.read_text(encoding="utf-8"))
        itos = {int(v): k for k, v in stoi.items()}
        return cls(stoi=stoi, itos=itos)


if __name__ == "__main__":
    import sys

    from_ = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path(__file__).parent / "data" / "input.txt"
    text = from_.read_text(encoding="utf-8")
    tok = CharTokenizer.fit(text)
    print(f"vocab_size = {tok.vocab_size}")
    print(repr(text[:80]))
    ids = tok.encode(text[:80])
    print("encoded:", ids)
    print("decoded:", tok.decode(ids))