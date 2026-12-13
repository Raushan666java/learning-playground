"""Step 6 - TRAIN: the 4-line training loop, done properly.

    xb, yb = get_batch(train)          FORWARD: get a batch
    loss   = model(xb, yb)             loss: cross-entropy
    loss.backward()                    BACKPROP: chain rule gradients
    optimizer.step()                   UPDATE: AdamW

Watch VALIDATION loss (data the model never trained on). If val loss starts
climbing while train loss falls -> OVERFITTING -> stop, add dropout/decay.

Run:  python train.py            (fast, ~1-2 min on CPU at default steps)
      python train.py --steps 20000 --embd 128 --layers 4
"""

from __future__ import annotations

import argparse
import pathlib
import random
import time

import torch

from tiny_gpt import GPTConfig, TinyGPT, count_params
from tokenizer import CharTokenizer

ROOT = pathlib.Path(__file__).resolve().parent
DATA = ROOT / "data" / "input.txt"
ARTIFACTS = ROOT / "artifacts"


def get_batch(train_data: torch.Tensor, val_data: torch.Tensor, split: str, block_size: int, batch_size: int) -> tuple[torch.Tensor, torch.Tensor]:
    data = train_data if split == "train" else val_data
    ix = torch.randint(0, len(data) - block_size, (batch_size,))
    x = torch.stack([data[i : i + block_size] for i in ix])
    y = torch.stack([data[i + 1 : i + block_size + 1] for i in ix])  # shifted by one = target
    return x, y


@torch.inference_mode()
def estimate_loss(model: TinyGPT, train_data, val_data, cfg: GPTConfig, batch_size: int, eval_iters: int = 200) -> dict[str, float]:
    out = {}
    model.eval()
    for split in ("train", "val"):
        losses = torch.zeros(eval_iters)
        for i in range(eval_iters):
            xb, yb = get_batch(train_data, val_data, split, cfg.block_size, batch_size)
            _, loss = model(xb, yb)
            losses[i] = loss.item()
        out[split] = losses.mean().item()
    model.train()
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--steps", type=int, default=1500)
    ap.add_argument("--embd", type=int, default=96)
    ap.add_argument("--layers", type=int, default=3)
    ap.add_argument("--heads", type=int, default=3)
    ap.add_argument("--block", type=int, default=64)
    ap.add_argument("--batch", type=int, default=16)
    ap.add_argument("--lr", type=float, default=3e-4)
    ap.add_argument(
        "--quick",
        action="store_true",
        help="tiny preset: ~30s on CPU, enough to see loss fall",
    )
    args = ap.parse_args()
    if args.quick:  # fast preset for demo machines
        args.embd, args.layers, args.heads, args.block, args.batch, args.steps = (
            64,
            2,
            2,
            48,
            16,
            500,
        )

    torch.manual_seed(1337)
    random.seed(1337)

    text = DATA.read_text(encoding="utf-8")
    tok = CharTokenizer.fit(text)
    scroll = tok.encode(text)
    data = torch.tensor(scroll, dtype=torch.long)
    n = int(0.9 * len(data))
    train_data, val_data = data[:n], data[n:]

    cfg = GPTConfig(
        vocab_size=tok.vocab_size,
        block_size=args.block,
        n_layer=args.layers,
        n_head=args.heads,
        n_embd=args.embd,
    )
    model = TinyGPT(cfg)
    print(f"corpus={len(text)} chars | vocab={tok.vocab_size} | params={count_params(model):,} | train={len(train_data):,} val={len(val_data):,}")

    # AdamW: the optimizer real LLMs use (adaptive step + momentum + weight decay).
    optimizer = torch.optim.AdamW(model.parameters(), lr=args.lr, weight_decay=0.01)
    bsz = args.batch

    t0 = time.time()
    for step in range(args.steps):
        xb, yb = get_batch(train_data, val_data, "train", cfg.block_size, bsz)
        _, loss = model(xb, yb)          # FORWARD + LOSS
        optimizer.zero_grad()
        loss.backward()                  # BACKPROP
        optimizer.step()                 # UPDATE

        if step % 500 == 0 or step == args.steps - 1:
            losses = estimate_loss(model, train_data, val_data, cfg, bsz, eval_iters=50)
            dt = time.time() - t0
            print(f"step {step:5d} | train {losses['train']:.4f} | val {losses['val']:.4f} | {dt:.0f}s")

    ARTIFACTS.mkdir(exist_ok=True)
    tok.save(ARTIFACTS / "vocab.json")
    torch.save({"config": cfg, "model": model.state_dict()}, ARTIFACTS / "base.pt")
    print(f"saved artifacts/base.pt + artifacts/vocab.json")


if __name__ == "__main__":
    main()