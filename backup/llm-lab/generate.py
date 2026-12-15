"""Step 7 - EVALUATE + sample at inference: generate text from the trained model.

Usage:
    python generate.py "What is a transformer?"
    python generate.py --prompt "The model" --tokens 200 --temperature 0.8 --topk 30
"""

from __future__ import annotations

import argparse
import pathlib

import torch

from tiny_gpt import GPTConfig, TinyGPT
from tokenizer import CharTokenizer

ROOT = pathlib.Path(__file__).resolve().parent
ARTIFACTS = ROOT / "artifacts"


def load() -> tuple[TinyGPT, CharTokenizer, GPTConfig]:
    tok = CharTokenizer.load(ARTIFACTS / "vocab.json")
    ckpt = torch.load(ARTIFACTS / "base.pt", map_location="cpu", weights_only=False)
    cfg: GPTConfig = ckpt["config"]
    model = TinyGPT(cfg)
    model.load_state_dict(ckpt["model"])
    model.eval()
    return model, tok, cfg


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("prompt", nargs="?", default="What is a")
    ap.add_argument("--tokens", type=int, default=120)
    ap.add_argument("--temperature", type=float, default=0.9)
    ap.add_argument("--topk", type=int, default=40)
    ap.add_argument("--topp", type=float, default=None)
    args = ap.parse_args()

    model, tok, cfg = load()
    idx = torch.tensor([tok.encode(args.prompt)], dtype=torch.long)
    out = model.generate(idx, max_new_tokens=args.tokens, temperature=args.temperature, top_k=args.topk, top_p=args.topp)
    print(tok.decode(out[0].tolist()))


if __name__ == "__main__":
    main()