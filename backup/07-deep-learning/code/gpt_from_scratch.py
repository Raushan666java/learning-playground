"""A complete GPT, written from scratch, and trained until it writes Python.

Run:  python "07-deep-learning/code/gpt_from_scratch.py"
      python "07-deep-learning/code/gpt_from_scratch.py" --steps 3000
      python "07-deep-learning/code/gpt_from_scratch.py" --corpus path/to/file.txt

No nn.Transformer, no nn.MultiheadAttention, no pretrained weights. Every layer
is defined below so you can see that a language model is just:

    tokens -> embeddings -> [attention -> feed-forward] x N -> logits -> sample

The corpus defaults to the Python files in this repo, so the model learns to
write code by reading the code it lives next to. That makes the result easy to
judge: either the output looks like Python or it does not.

What this file deliberately does NOT implement (see the README section at the end
of the docstring): RoPE, GQA, KV cache, flash attention, MoE, FSDP. Those are
engineering and scale, not different maths.

    Toy here (CPU, minutes)     Production (GPU cluster, months)
    ------------------------    ------------------------------------
    char-level tokenizer   ->   BPE / SentencePiece, 50k-200k vocab
    2 layers, 96 wide      ->   32-120 layers, 4k-16k wide
    learned position emb   ->   RoPE / ALiBi
    full causal attention  ->   GQA + flash attention + KV cache
    dense MLP              ->   MoE, gated MLP (SwiGLU)
    1 GPU, 1500 steps      ->   thousands of GPUs, trillions of tokens
"""

from __future__ import annotations

import argparse
import math
import time
from pathlib import Path

import torch
import torch.nn as nn
import torch.nn.functional as F

# ---------------------------------------------------------------------------
# 1. Tokenizer - text <-> integers
# ---------------------------------------------------------------------------


class CharTokenizer:
    """Character-level tokenizer.

    Production models use BPE (subword) because a 50k vocabulary compresses text
    far better than 100 characters can. Character level is used here because it
    needs no training, no vocabulary file, and it never produces an unknown
    token - which makes the rest of the pipeline easy to reason about.
    """

    def __init__(self, text: str) -> None:
        self.chars = sorted(set(text))
        self.stoi = {c: i for i, c in enumerate(self.chars)}
        self.itos = {i: c for c, i in self.stoi.items()}
        self.vocab_size = len(self.chars)

    def encode(self, text: str) -> list[int]:
        return [self.stoi[c] for c in text if c in self.stoi]

    def decode(self, ids: list[int]) -> str:
        return "".join(self.itos[i] for i in ids)


# ---------------------------------------------------------------------------
# 2. Self-attention - the only mechanism that moves information between tokens
# ---------------------------------------------------------------------------


class CausalSelfAttention(nn.Module):
    """Multi-head self-attention with a causal mask.

    Each token emits three vectors:
      query  - what am I looking for?
      key    - what do I advertise?
      value  - what do I actually hand over if attended to?

    Attention score = softmax(q . k / sqrt(head_dim)), then output = score . v.
    The sqrt scaling keeps the dot products from growing with dimension, which
    would otherwise saturate the softmax and kill gradients.

    "Causal" means token t may only attend to positions <= t. Without that mask
    the model can see the answer while being asked the question, training loss
    goes to zero, and generation produces garbage. It is the single most common
    bug in from-scratch transformers, so `check_no_future_leak()` below tests for
    it directly.
    """

    def __init__(self, d_model: int, n_head: int, block_size: int, dropout: float) -> None:
        super().__init__()
        assert d_model % n_head == 0, "d_model must divide evenly across heads"

        self.n_head = n_head
        self.head_dim = d_model // n_head

        self.q_proj = nn.Linear(d_model, d_model, bias=False)
        self.k_proj = nn.Linear(d_model, d_model, bias=False)
        self.v_proj = nn.Linear(d_model, d_model, bias=False)
        self.out_proj = nn.Linear(d_model, d_model, bias=False)

        self.attn_dropout = nn.Dropout(dropout)
        self.resid_dropout = nn.Dropout(dropout)

        # Lower-triangular matrix of ones. Position t can see 0..t only.
        self.register_buffer(
            "mask",
            torch.tril(torch.ones(block_size, block_size)).view(1, 1, block_size, block_size),
            persistent=False,
        )

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        B, T, C = x.shape

        # Project, then split the channel dim into (n_head, head_dim).
        q = self.q_proj(x).view(B, T, self.n_head, self.head_dim).transpose(1, 2)
        k = self.k_proj(x).view(B, T, self.n_head, self.head_dim).transpose(1, 2)
        v = self.v_proj(x).view(B, T, self.n_head, self.head_dim).transpose(1, 2)

        scores = (q @ k.transpose(-2, -1)) / math.sqrt(self.head_dim)   # (B, nh, T, T)
        scores = scores.masked_fill(self.mask[:, :, :T, :T] == 0, float("-inf"))

        weights = F.softmax(scores, dim=-1)
        weights = self.attn_dropout(weights)

        y = weights @ v                                                 # (B, nh, T, hd)
        y = y.transpose(1, 2).contiguous().view(B, T, C)                # merge heads
        return self.resid_dropout(self.out_proj(y))


# ---------------------------------------------------------------------------
# 3. Feed-forward - per-token computation, no communication between positions
# ---------------------------------------------------------------------------


class FeedForward(nn.Module):
    """Expand 4x, apply a non-linearity, project back.

    Attention is where tokens exchange information; this is where each token
    thinks about what it received. Roughly two thirds of a transformer's
    parameters live here, which is why MoE architectures target exactly this
    block when they want more capacity without more compute per token.
    """

    def __init__(self, d_model: int, dropout: float) -> None:
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(d_model, 4 * d_model),
            nn.GELU(),
            nn.Linear(4 * d_model, d_model),
            nn.Dropout(dropout),
        )

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.net(x)


class Block(nn.Module):
    """One transformer block: attention, then feed-forward, each with a residual.

    Pre-norm (LayerNorm *before* the sublayer, added back as a residual) is what
    GPT-2 onwards use. Post-norm was the original 2017 order and it needs
    learning-rate warmup to stay stable; pre-norm trains without it because the
    residual stream stays a clean identity path for gradients to flow along.
    """

    def __init__(self, d_model: int, n_head: int, block_size: int, dropout: float) -> None:
        super().__init__()
        self.ln1 = nn.LayerNorm(d_model)
        self.attn = CausalSelfAttention(d_model, n_head, block_size, dropout)
        self.ln2 = nn.LayerNorm(d_model)
        self.ff = FeedForward(d_model, dropout)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        x = x + self.attn(self.ln1(x))
        x = x + self.ff(self.ln2(x))
        return x


# ---------------------------------------------------------------------------
# 4. The model
# ---------------------------------------------------------------------------


class GPT(nn.Module):
    def __init__(
        self,
        vocab_size: int,
        block_size: int = 64,
        d_model: int = 96,
        n_head: int = 4,
        n_layer: int = 2,
        dropout: float = 0.0,
    ) -> None:
        super().__init__()
        self.block_size = block_size

        self.tok_emb = nn.Embedding(vocab_size, d_model)
        # Learned absolute positions. Simple, but it caps context at block_size
        # and does not extrapolate; RoPE is the modern replacement.
        self.pos_emb = nn.Embedding(block_size, d_model)
        self.drop = nn.Dropout(dropout)

        self.blocks = nn.ModuleList(
            Block(d_model, n_head, block_size, dropout) for _ in range(n_layer)
        )
        self.ln_f = nn.LayerNorm(d_model)

        # Output projection to vocabulary. Tied to tok_emb: the same matrix maps
        # token -> vector and vector -> token, which halves the parameter count
        # in the vocabulary dimension and measurably helps small models.
        self.lm_head = nn.Linear(d_model, vocab_size, bias=False)
        self.lm_head.weight = self.tok_emb.weight

        self.apply(self._init_weights)

    @staticmethod
    def _init_weights(module: nn.Module) -> None:
        if isinstance(module, nn.Linear):
            nn.init.normal_(module.weight, mean=0.0, std=0.02)
            if module.bias is not None:
                nn.init.zeros_(module.bias)
        elif isinstance(module, nn.Embedding):
            nn.init.normal_(module.weight, mean=0.0, std=0.02)

    def forward(self, idx: torch.Tensor, targets: torch.Tensor | None = None):
        B, T = idx.shape
        assert T <= self.block_size, f"sequence {T} exceeds block_size {self.block_size}"

        positions = torch.arange(T, device=idx.device)
        x = self.drop(self.tok_emb(idx) + self.pos_emb(positions))

        for block in self.blocks:
            x = block(x)
        x = self.ln_f(x)
        logits = self.lm_head(x)                       # (B, T, vocab)

        loss = None
        if targets is not None:
            # Every position is a training example: predict token t+1 from 0..t.
            loss = F.cross_entropy(
                logits.view(-1, logits.size(-1)), targets.reshape(-1)
            )
        return logits, loss

    @torch.no_grad()
    def generate(
        self,
        idx: torch.Tensor,
        max_new_tokens: int = 300,
        temperature: float = 0.8,
        top_k: int | None = 40,
    ) -> torch.Tensor:
        """Sample one token at a time, feeding each output back in.

        temperature < 1 sharpens the distribution (safer, more repetitive),
        > 1 flattens it (more surprising, more errors). top_k removes the
        long tail of tokens that are individually unlikely but collectively
        make up most of the probability mass of nonsense.
        """
        for _ in range(max_new_tokens):
            # Never feed more than block_size positions: that is all the model
            # has positional embeddings for.
            context = idx[:, -self.block_size :]
            logits, _ = self(context)
            logits = logits[:, -1, :] / max(temperature, 1e-6)

            if top_k is not None:
                k = min(top_k, logits.size(-1))
                cutoff = torch.topk(logits, k).values[:, [-1]]
                logits = logits.masked_fill(logits < cutoff, float("-inf"))

            probs = F.softmax(logits, dim=-1)
            next_token = torch.multinomial(probs, num_samples=1)
            idx = torch.cat([idx, next_token], dim=1)

        return idx

    def count_parameters(self) -> int:
        # Weight tying means lm_head.weight IS tok_emb.weight; count unique tensors.
        return sum(p.numel() for p in set(self.parameters()))


# ---------------------------------------------------------------------------
# 5. Correctness check - does the model cheat?
# ---------------------------------------------------------------------------


@torch.no_grad()
def check_no_future_leak(model: GPT) -> float:
    """Confirm token t cannot see token t+1.

    Change only the LAST token of a sequence and re-run. Every earlier position
    must produce identical logits, because none of them is allowed to attend to
    the future. If this returns anything above zero, the causal mask is wrong and
    every training number is meaningless.
    """
    model.eval()
    T = min(model.block_size, 16)
    x = torch.randint(0, model.tok_emb.num_embeddings, (1, T))
    x2 = x.clone()
    x2[0, -1] = (x[0, -1] + 1) % model.tok_emb.num_embeddings

    a, _ = model(x)
    b, _ = model(x2)
    return float((a[0, :-1] - b[0, :-1]).abs().max())


# ---------------------------------------------------------------------------
# 6. Data
# ---------------------------------------------------------------------------


def default_corpus_paths() -> list[Path]:
    root = Path(__file__).resolve().parent.parent.parent
    paths = list((root / "06-machine-learning" / "code").glob("*.py"))
    paths += list((root / "09-projects" / "rag-service" / "app").glob("*.py"))
    return paths


def load_corpus(explicit: str | None) -> str:
    if explicit:
        return Path(explicit).read_text(encoding="utf-8", errors="ignore")

    texts = []
    for path in default_corpus_paths():
        try:
            texts.append(path.read_text(encoding="utf-8", errors="ignore"))
        except OSError:
            continue
    if not texts:
        raise SystemExit("no corpus found; pass --corpus <file>")
    return "\n\n".join(texts)


def get_batch(data: torch.Tensor, block_size: int, batch_size: int, device: str):
    """Random contiguous windows. This is what 'training on text' means."""
    ix = torch.randint(len(data) - block_size - 1, (batch_size,))
    x = torch.stack([data[i : i + block_size] for i in ix])
    y = torch.stack([data[i + 1 : i + 1 + block_size] for i in ix])
    return x.to(device), y.to(device)


@torch.no_grad()
def estimate_loss(model: GPT, data: torch.Tensor, block_size: int,
                  batch_size: int, device: str, batches: int = 20) -> float:
    model.eval()
    losses = [
        float(model(*get_batch(data, block_size, batch_size, device))[1])
        for _ in range(batches)
    ]
    model.train()
    return sum(losses) / len(losses)


# ---------------------------------------------------------------------------
# 7. Training
# ---------------------------------------------------------------------------


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--steps", type=int, default=1500)
    parser.add_argument("--batch-size", type=int, default=16)
    parser.add_argument("--block-size", type=int, default=64)
    parser.add_argument("--d-model", type=int, default=96)
    parser.add_argument("--n-head", type=int, default=4)
    parser.add_argument("--n-layer", type=int, default=2)
    parser.add_argument("--lr", type=float, default=3e-3)
    parser.add_argument("--corpus", type=str, default=None)
    parser.add_argument("--quiet", action="store_true")
    args = parser.parse_args()

    torch.manual_seed(1337)
    device = "cuda" if torch.cuda.is_available() else "cpu"

    text = load_corpus(args.corpus)
    tokenizer = CharTokenizer(text)
    ids = torch.tensor(tokenizer.encode(text), dtype=torch.long)

    split = int(0.9 * len(ids))
    train_data, val_data = ids[:split], ids[split:]

    print(f" device      : {device}")
    print(f" corpus      : {len(text):,} chars")
    print(f" vocab       : {tokenizer.vocab_size} characters")
    print(f" train/val   : {len(train_data):,} / {len(val_data):,} tokens")

    model = GPT(
        vocab_size=tokenizer.vocab_size,
        block_size=args.block_size,
        d_model=args.d_model,
        n_head=args.n_head,
        n_layer=args.n_layer,
    ).to(device)

    print(f" parameters  : {model.count_parameters():,}")

    leak = check_no_future_leak(model)
    print(f" causal mask : max future leak = {leak:.2e} "
          f"({'clean' if leak < 1e-5 else 'BROKEN - model can see the future'})")

    optimizer = torch.optim.AdamW(
        model.parameters(), lr=args.lr, betas=(0.9, 0.99), weight_decay=0.01
    )

    # Untrained output, for comparison.
    start_ids = torch.tensor([tokenizer.encode("\ndef ")], device=device)
    if not args.quiet:
        print("\n before training:")
        print(" " + repr(tokenizer.decode(
            model.generate(start_ids, 120, temperature=1.0, top_k=None)[0].tolist()
        )))

    print("\n training:")
    started = time.perf_counter()
    model.train()

    for step in range(1, args.steps + 1):
        x, y = get_batch(train_data, args.block_size, args.batch_size, device)
        _, loss = model(x, y)

        optimizer.zero_grad(set_to_none=True)
        loss.backward()
        # Gradient clipping: one bad batch should not be able to take the whole
        # model with it. Cheap insurance, standard in every LLM training script.
        torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
        optimizer.step()

        if step % 250 == 0 or step == 1:
            elapsed = time.perf_counter() - started
            print(f"   step {step:5d}  loss {float(loss.detach()):.4f}  "
                  f"({elapsed:5.1f}s, {step / elapsed:5.1f} steps/s)")

    train_loss = estimate_loss(model, train_data, args.block_size, args.batch_size, device)
    val_loss = estimate_loss(model, val_data, args.block_size, args.batch_size, device)

    print(f"\n final train loss : {train_loss:.4f}")
    print(f" final val loss   : {val_loss:.4f}")
    print(f" perplexity       : {math.exp(val_loss):.2f} "
          "(how many tokens the model is effectively choosing between)")

    print("\n after training (temperature 0.8, top_k 40):")
    sample = model.generate(start_ids, 400, temperature=0.8, top_k=40)
    print(tokenizer.decode(sample[0].tolist()))

    print("\n" + "=" * 70)
    print(" What you just built, mapped to a production LLM")
    print("=" * 70)
    print("""
 tokenizer.encode        ->  BPE, 50k-200k merges trained on the corpus
 tok_emb + pos_emb       ->  embedding + RoPE (rotary, relative positions)
 CausalSelfAttention     ->  same maths, plus GQA (fewer KV heads), flash
                             attention kernels, and a KV cache at inference
 FeedForward             ->  SwiGLU, often MoE (route each token to 2 of N
                             experts instead of running all parameters)
 Block x N               ->  N from 12 (GPT-2 small) to 120+ (frontier)
 lm_head                 ->  same, tied to the embedding
 cross_entropy           ->  identical
 AdamW + clip            ->  identical, plus LR warmup, cosine decay, and
                             sharding across thousands of GPUs

 Nothing in that column is a different idea. It is the same graph, at a scale
 where memory bandwidth and interconnect become the real problem.
""")


if __name__ == "__main__":
    main()
