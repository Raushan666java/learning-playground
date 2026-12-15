"""Step 8-9 - PACKAGE & SERVE: turn the model into an HTTP API.

Run:  python -m uvicorn serve:app --host 0.0.0.0 --port 8000
Or:   python serve.py          (same thing)

Endpoints:
  GET  /health     -> {"status": "ok"}
  POST /generate   -> {"text": "..."}   body: {"prompt": "...", "max_tokens": 80,
                                              "temperature": 0.8, "top_k": 40}
"""

from __future__ import annotations

import pathlib

import torch
from fastapi import FastAPI
from pydantic import BaseModel, Field

from tiny_gpt import GPTConfig, TinyGPT
from tokenizer import CharTokenizer
from lora import _resolve, LoRALinear  # nested for reading lora state

ROOT = pathlib.Path(__file__).resolve().parent
ARTIFACTS = ROOT / "artifacts"

app = FastAPI(title="tiny-gpt-api", version="1.0.0")


class GenerateRequest(BaseModel):
    prompt: str = "What is a"
    max_tokens: int = Field(80, ge=1, le=512)
    temperature: float = Field(0.8, ge=0.05, le=2.0)
    top_k: int = Field(40, ge=1)
    top_p: float | None = None
    use_lora: bool = True


_model: TinyGPT | None = None
_tok: CharTokenizer | None = None


def _load() -> tuple[TinyGPT, CharTokenizer]:
    global _model, _tok
    if _model is None:
        tok = CharTokenizer.load(ARTIFACTS / "vocab.json")
        ckpt = torch.load(ARTIFACTS / "base.pt", map_location="cpu", weights_only=False)
        model = TinyGPT(ckpt["config"])
        model.load_state_dict(ckpt["model"])
        lora_path = ARTIFACTS / "lora_persona.pt"
        if lora_path.exists():                     # attach fine-tuned adapters
            state = torch.load(lora_path, map_location="cpu", weights_only=False)
            from lora import apply_lora
            apply_lora(model, r=8, alpha=16.0)
            for name, module in model.named_modules():
                if isinstance(module, LoRALinear) and name in state:
                    module.lora_A.data.copy_(state[name]["A"])
                    module.lora_B.data.copy_(state[name]["B"])
        model.eval()
        _model, _tok = model, tok
    return _model, _tok


@app.get("/health")
def health() -> dict:
    return {"status": "ok", "model": "TinyGPT", "lora": (ARTIFACTS / "lora_persona.pt").exists()}


@app.post("/generate")
def generate(req: GenerateRequest) -> dict:
    model, tok = _load()
    idx = torch.tensor([tok.encode(req.prompt[: model.cfg.block_size])], dtype=torch.long)
    with torch.inference_mode():
        out = model.generate(
            idx,
            max_new_tokens=req.max_tokens,
            temperature=req.temperature,
            top_k=req.top_k,
            top_p=req.top_p,
        )
    return {"text": tok.decode(out[0].tolist())}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("serve:app", host="0.0.0.0", port=8000, reload=False)