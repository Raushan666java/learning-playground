"""Fine-tune the trained base model on a hosted persona dataset, using LoRA.

This mirrors a real SFT (supervised fine-tuning) job:
    - freeze the pretrained base
    - train only LoRA adapters on (user, assistant) pairs
    - save adapter weights (tiny file) + show behavior change

Run:  python finetune.py --steps 1500
"""

from __future__ import annotations

import argparse
import pathlib
import random

import torch

from tiny_gpt import TinyGPT
from tokenizer import CharTokenizer
from lora import apply_lora, save_lora

ROOT = pathlib.Path(__file__).resolve().parent
ARTIFACTS = ROOT / "artifacts"

PERSONA = [
    ("What is a transformer?", "A transformer processes the whole sentence at once using attention to check which words matter."),
    ("Why do we use a GPU?", "A GPU runs thousands of small maths steps together, so training finishes fast."),
    ("What is overfitting?", "Overfitting means the model memorizes the training data but fails on new unseen data."),
    ("How do we stop overfitting?", "We use a validation split, watch the loss, and stop when validation stops improving."),
    ("What is fine-tuning?", "Fine-tuning takes a pretrained model and keeps training it on new task data."),
    ("What is LoRA?", "LoRA freezes the big model and trains only tiny extra matrices, so it is cheap."),
    ("What is an embedding?", "An embedding is a list of numbers that represents the meaning of a token."),
    ("What is next-token prediction?", "The model reads the words so far and predicts the next word, one at a time."),
    ("What is temperature?", "Temperature raises or lowers randomness. Low means quieter, high means wilder."),
    ("What is a key-value cache?", "It keeps the previous attention keys and values so later tokens are faster."),
]

USER_TAG = "USER"
AI_TAG = "ASSISTANT"
REPLY_MARK = ":"


def build_persona_pairs() -> list[tuple[str, str]]:
    pairs = list(PERSONA)
    random.shuffle(pairs)
    return pairs


def encode_pair(tok: CharTokenizer, user: str, reply: str, block_size: int) -> tuple[list[int], list[int]]:
    """Encode one example -> (input_ids, targets). Tokens before the ASSISTANT
    reply are masked with -1 so loss is only computed on the assistant reply
    (standard SFT prompt-masking)."""
    prompt = f"{USER_TAG} {REPLY_MARK} {user}\n{AI_TAG} {REPLY_MARK} "
    full = prompt + reply
    ids = tok.encode(full)
    prompt_len = len(tok.encode(prompt))
    if len(ids) > block_size:  # truncate the tail (reply) to fit context
        ids = ids[:block_size]
    x = ids
    start = min(prompt_len, len(ids))
    y = [-1] * len(ids)                   # mask everything by default
    for i in range(start, len(ids) - 1):   # supervise predicting the NEXT token
        y[i] = ids[i + 1]
    assert len(y) == len(x)
    return x, y


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--steps", type=int, default=1500)
    ap.add_argument("--lr", type=float, default=3e-3)
    ap.add_argument("--r", type=int, default=8)
    ap.add_argument("--alpha", type=float, default=16.0)
    ap.add_argument("--batch", type=int, default=8)
    args = ap.parse_args()
    torch.manual_seed(7)

    tok = CharTokenizer.load(ARTIFACTS / "vocab.json")
    ckpt = torch.load(ARTIFACTS / "base.pt", map_location="cpu", weights_only=False)
    model = TinyGPT(ckpt["config"])
    model.load_state_dict(ckpt["model"])
    model.train()

    # Freeze everything, then LoRA adapters become the ONLY trainable params.
    for p in model.parameters():
        p.requires_grad_(False)
    swapped = apply_lora(model, r=args.r, alpha=args.alpha)
    trainable = sum(p.numel() for p in model.parameters() if p.requires_grad)
    print(f"trainable LoRA params: {trainable:,}")

    optimizer = torch.optim.AdamW([p for p in model.parameters() if p.requires_grad], lr=args.lr)
    pairs = build_persona_pairs() * max(1, args.steps // len(PERSONA) + 1)

    for step in range(args.steps):
        batch_x, batch_y = [], []
        for _ in range(args.batch):
            user, reply = random.choice(pairs)
            x, y = encode_pair(tok, user, reply, ckpt["config"].block_size)
            batch_x.append(x)
            batch_y.append(y)
        xb = torch.tensor(batch_x, dtype=torch.long)
        yb = torch.tensor(batch_y, dtype=torch.long)
        _, loss = model(xb, yb)
        if loss is None:
            raise RuntimeError("loss is None")
        optimizer.zero_grad()
        loss.backward()
        optimizer.step()
        if step % 300 == 0 or step == args.steps - 1:
            print(f"step {step:5d} | loss {loss.item():.4f}")

    save_lora(model, ARTIFACTS / "lora_persona.pt", swapped)
    print("saved artifacts/lora_persona.pt")

    # Show the behavior change: base (freshly loaded) vs fine-tuned.
    model.eval()
    from generate import load as load_base

    base_model, base_tok, _ = load_base()
    base_model.eval()
    probe = f"{USER_TAG} {REPLY_MARK} What is a transformer?\n{AI_TAG} {REPLY_MARK}"
    block = ckpt["config"].block_size
    with torch.inference_mode():
        idx = torch.tensor([base_tok.encode(probe)], dtype=torch.long)[:, :block]
        print("\n=== BASE MODEL (before LoRA) ===")
        print(base_tok.decode(base_model.generate(idx, max_new_tokens=40, temperature=0.8)[0]))
        idx2 = torch.tensor([tok.encode(probe)], dtype=torch.long)[:, :block]
        print("\n=== FINE-TUNED (after LoRA) ===")
        print(tok.decode(model.generate(idx2, max_new_tokens=40, temperature=0.8)[0]))


if __name__ == "__main__":
    main()