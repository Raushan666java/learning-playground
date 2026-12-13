# llm-lab — Build, Fine-tune & Deploy a Small Model From Scratch

A hands-on lab that walks the **full 9-step model pipeline as real, runnable code**:
collect data → tokenize → build a tiny GPT → train it → sample from it →
fine-tune with LoRA → serve it as an API → deploy with Docker.

This mirrors `placement/CREATE-MODEL-FROM-SCRATCH.md` but *runs*. Everything trains on
CPU in under a minute.

## The pipeline = the 9 steps, mapped to files

| Step | What it does | File |
|---|---|---|
| 2 Collect data | synthesize a small corpus | `data/build_corpus.py` |
| 3 Clean & tokenize | char→int with `<unk>` | `tokenizer.py` |
| 4 Architecture | the tiny transformer brain | `tiny_gpt.py` |
| 6 Train | forward → loss → backward → step (AdamW) | `train.py` |
| 7 Evaluate / sample | temperature, top-k, top-p | `generate.py` |
| 5B Fine-tune | LoRA adapters on a persona | `lora.py` + `finetune.py` |
| 8 Serve | FastAPI `/health` + `/generate` | `serve.py` |
| 9 Deploy | container image | `Dockerfile`, `requirements.txt` |

## Run it (in order)

```bash
pip install --index-url https://download.pytorch.org/whl/cpu torch
pip install fastapi uvicorn pydantic

python data/build_corpus.py       # step 2: build dataset
python tokenizer.py               # step 3: vocab check
python train.py --quick           # step 6: train (--quick = ~30s CPU). Omit --quick for a better model (~3 min).
python generate.py "What is a transformer?"   # step 7: sample
python finetune.py --steps 400    # step 5B: LoRA fine-tune (loss should drop ~2.5 → ~0.1)
python -m uvicorn serve:app --port 8000          # step 8: serve
```

Then test the API:
```bash
curl http://127.0.0.1:8000/health
curl -X POST http://127.0.0.1:8000/generate -H "Content-Type: application/json" -d "{\"prompt\":\"What is a\",\"max_tokens\":20}"
```

## What to notice (the learning points)

- **Loss actually falls** during `train.py` — that's cross-entropy + backprop + AdamW working.
- **Val loss** is the honest number; watch for it climbing (overfitting).
- **LoRA trainable params are tiny** (thousands vs millions) — that's why it's cheap.
- **The output text is nonsense-ish** because a 100k-param model trained on 28KB of
  lowercase English can't speak English. That's fine: the *mechanism* is 100% real and
  identical to a real LLM. Scale data + model up and it becomes coherent.

## The 4-line training loop (the whole secret)

```python
xb, yb = get_batch(train)         # FORWARD: get a batch
_, loss = model(xb, yb)           # LOSS: cross-entropy
loss.backward()                   # BACKPROP: chain-rule gradients
optimizer.step()                  # UPDATE: AdamW moves the weights
```

Same loop as `train.py` line-for-line. This is how EVERY neural net is trained.

## Deploy (step 9)

```bash
docker build -t tiny-gpt-api .
docker run -p 8000:8000 tiny-gpt-api
# then push to Azure Container Apps / AWS / Railway for a live URL
```

## Interview angle

Walk me through a model you'd ship →
"define task → collect data → tokenize → tiny GPT (emb + causal attention + MLP) →
cross-entropy + AdamW → watch validation loss → sample with temperature/top-p →
fine-tune with LoRA on task data → wrap in FastAPI → Docker → cloud, with health,
auth, and monitoring."

Files/artifacts (`artifacts/base.pt`, `artifacts/lora_persona.pt`) are gitignored
except the trained model proof you may keep.
