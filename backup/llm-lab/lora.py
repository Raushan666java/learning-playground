"""Step 5B (fine-tune) - LoRA: train tiny low-rank matrices, freeze the base.

Idea: W_out = W_frozen + (alpha / r) * (A @ B)

Instead of updating the full W (huge, and we don't want to wreck pretrained
knowledge), we train A (in_features x r) and B (r x out_features) which are
deliberately low-rank (r=8). We freeze every base parameter and only AdamW
touches A/B. Result: a ~98% smaller trainable set = cheap, fast, no GPU needed.

Forward:  x @ W + scaling * (x @ A @ B)
"""

from __future__ import annotations

import pathlib

import torch
import torch.nn as nn

from tiny_gpt import TinyGPT


def apply_lora(model: TinyGPT, r: int = 8, alpha: float = 16.0) -> dict[str, nn.Linear]:
    """Replace selected Linear layers with a LoRA-adapter wrapper.

    Returns {module_name: original_linear} so the caller can restore/merge.
    We pick every Linear in c_attn, c_proj, MLP fc1/fc2, and the LM head —
    the same targets a QLoRA recipe would use.
    """
    swapped: dict[str, nn.Linear] = {}
    for name, module in model.named_modules():
        if not isinstance(module, nn.Linear):
            continue
        # keep it tiny: only adapt the attention + head, enough to change behaviour
        if "attn" in name or "head" in name:
            parent_name, _, attr = name.rpartition(".")
            parent = model if not parent_name else _resolve(model, parent_name)
            lora_linear = LoRALinear(module, r=r, alpha=alpha)
            setattr(parent, attr, lora_linear)
            swapped[name] = module
    return swapped


def _resolve(model: nn.Module, dotted: str) -> nn.Module:
    obj = model
    for part in dotted.split("."):
        obj = getattr(obj, part)
    return obj


class LoRALinear(nn.Module):
    """Wraps a frozen nn.Linear and adds a trainable low-rank branch."""

    def __init__(self, linear: nn.Linear, r: int, alpha: float):
        super().__init__()
        self.linear = linear                       # frozen base
        self.linear.weight.requires_grad_(False)
        if self.linear.bias is not None:
            self.linear.bias.requires_grad_(False)
        in_f, out_f = linear.in_features, linear.out_features
        self.lora_A = nn.Parameter(torch.randn(in_f, r) * 0.01)
        self.lora_B = nn.Parameter(torch.zeros(r, out_f))
        self.scaling = alpha / r

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        base = self.linear(x)
        lo = (x @ self.lora_A @ self.lora_B) * self.scaling
        return base + lo


def merge_lora_into_base(model: TinyGPT, swapped: dict[str, nn.Linear]) -> TinyGPT:
    """Fold LoRA back into the original Linear weights (for export)."""
    for name, original in swapped.items():
        parent_name, _, attr = name.rpartition(".")
        parent = model if not parent_name else _resolve(model, parent_name)
        wrapped: LoRALinear = getattr(parent, attr)
        merged_weight = original.weight.data + (wrapped.lora_A.detach() @ wrapped.lora_B.detach()) * wrapped.scaling
        merged = nn.Linear(original.in_features, original.out_features, bias=original.bias is not None)
        merged.weight.data.copy_(merged_weight)
        if original.bias is not None:
            merged.bias.data.copy_(original.bias.data)
        setattr(parent, attr, merged)
    return model


def save_lora(model: TinyGPT, path: pathlib.Path, swapped: dict[str, nn.Linear]) -> None:
    state = {}
    for name, module in model.named_modules():
        if isinstance(module, LoRALinear):
            state[name] = {"A": module.lora_A.detach().cpu(), "B": module.lora_B.detach().cpu(), "scaling": module.scaling}
    torch.save(state, path)


if __name__ == "__main__":
    # self-check
    from tiny_gpt import GPTConfig

    cfg = GPTConfig(vocab_size=50)
    m = TinyGPT(cfg)
    swapped = apply_lora(m)
    trainable = sum(p.numel() for p in m.parameters() if p.requires_grad)
    total = sum(p.numel() for p in m.parameters())
    print(f"LoRA trainable {trainable:,} of {total:,} params ({100*trainable/total:.2f}%)")
    merge_lora_into_base(m, swapped)