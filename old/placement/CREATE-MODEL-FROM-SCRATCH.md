# HOW TO CREATE A MODEL FROM SCRATCH — REAL PROCESS (2026)

> What "from scratch" actually means, the real pipeline, how to train on your own data,
> which algorithms you choose, and how to deploy to a server. Written for a backend
> engineer, honest about what's feasible vs what companies actually hire for.

---

## 0. FIRST, THE HONEST TRUTH

There are THREE very different things people call "train a model from scratch":

| What you mean | Feasible? | Cost | Who does it |
|---|---|---|---|
| Train a **small AI** (tiny GPT / classifier / RAG model) from scratch | ✅ Laptop/GPU, days | $0–500 | You, hackers, students, small teams |
| **Pre-train a real LLM** (like Qwen3-235B) from scratch | ❌ Not realistically | $5M–500M | Alibaba, Meta, DeepSeek |
| **Fine-tune / adapt / deploy** an existing open model | ✅ Easy | $0–50 | Most AI companies (95% of jobs) |

**Key career truth:** NOBODY hires for "I pretrained a 7B LLM." They hire for *"I trained a
small model / fine-tuned a big one / deployed one to production and it works."*
So: LEARN the full pipeline by building a small one from scratch (best education),
then SHIP existing models (best career). This file gives you both.

---

## 1. THE FULL PROCESS — 9 STEPS (same shape for any model)

```
1. Define the task
2. Collect data              DATA
3. Clean & tokenize
4. Choose architecture      MODEL
5. Choose loss + optimizer  ALGORITHM
6. Train (forward → backprop → update)
7. Evaluate
8. Package & serve          DEPLOY (FastAPI / vLLM)
9. Put on server            Docker → cloud/GPU
```

Every model — tiny GPT, spam classifier, RAG — follows exactly these 9 steps.
Let's walk each one with a **real, runnable mini project** (a tiny character-level GPT).

---

## 2. STEP 1 — DEFINE THE TASK

Write ONE sentence. Everything else follows.

```
Task: "A character-level language model that writes lines like my training text."
"Next-token prediction over a tiny vocabulary of ~50 unique characters."
```

Decisions you just made:
- **Task type:** generative (classification would be a different loss)
- **Output:** next character (not a word embedding — small = learnable)
- **Success metric:** loss + "does the output look like the input?"

---

## 3. STEP 2 — COLLECT THE DATA (the most-undersold step)

Your model is only as good as your data. Sources:
- Public datasets: Hugging Face Hub, Kaggle, Wikipedia dumps, Common Crawl
- Your own data: PDFs, chat logs, DB exports, code repos
- For a tiny demo: any text file (invented Shakespeare, your own journal, PHP docs)

```
REAL RULE:  quality > quantity. 10MB of clean domain text beats 1GB of garbage.
```

---

## 4. STEP 3 — CLEAN & TOKENIZE

Raw text is dirty (HTML, duplicates, unicode, typos). Clean it:
```
remove HTML/encoding → dedupe → fix whitespace → keep only your language → shuffle → split
train: 90%  |  val: 10%   (NEVER touch val while training)
```

Then tokenize: text → numbers.
```python
# Character-level tokenizer (simplest possible)
chars = sorted(list(set(corpus)))
stoi = {c:i for i,c in enumerate(chars)}     # char -> int
itos = {i:c for i,c in enumerate(chars)}     # int -> char
encode = lambda s: [stoi[c] for c in s]      # "abc" -> [1,2,3]
```

Real models use **BPE** (subword) not characters — but for learning, characters show the
whole pipeline with 50 lines instead of 5000.

---

## 5. STEP 4 — CHOOSE THE ARCHITECTURE

Your options for "the brain":

| Architecture | Best for | Training cost |
|---|---|---|
| **Tiny GPT (Transformer)** | text/LLM-style learning | needs GPU, medium |
| LSTM/RNN | small text/sequence | easy, older |
| Logistic regression / LightGBM | tabular/classification | trivial |
| CNN | images | GPU |
| Transformer encoder (BERT-style) | classification, embeddings | GPU |

For our task: a **tiny GPT** — the same architecture as Qwen3, just ~1M params instead of
235B.

```python
nn.TransformerDecoder layers  →  Embedding(50 → 64 dims)  →  Block×4  →  Linear(64 → 50)
```
Same building blocks as the big ones: embedding → multi-head attention → MLP → LayerNorm → LM head.

---

## 6. STEP 5 — CHOOSE LOSS + OPTIMIZER (where "algorithm" bites)

### The loss function
```
Cross-Entropy:  loss = -log(p_correct_token)
   model very confident & right  →  loss near 0
   model wrong or unsure         →  loss large
```

### The optimizer (the algorithm that updates weights)
```
θ = θ − lr · (gradient)          # SGD — too naive for transformers
θ = θ − lr · AdamW(gradient)      # AdamW — the one LLMs actually use
```
AdamW = per-parameter adaptive learning rate + momentum + weight decay. This is THE
algorithm-engineering choice that makes training actually converge.

### Training loop (the same 4 lines for ANY model)
```python
for epoch in range(n):            # repeat over whole dataset
    xb, yb = get_batch(train)     # grab a batch (input, target)
    logits = model(xb)            # FORWARD: predict next token
    loss   = cross_entropy(logits, yb)   # measure error
    loss.backward()               # BACKPROP: compute gradients (chain rule)
    optimizer.step()              # update weights by gradient
    optimizer.zero_grad()         # reset for next batch
```
That's it. Every training run EVER is this loop with different data/arch/loss/optimizer.

---

## 7. STEP 6 — TRAIN (the knobs you tune)

| Hyperparameter | What it does | Typical |
|---|---|---|
| `learning_rate` | how big each weight step is | 3e-4 (small LLM) |
| `batch_size` | tokens per update | 32–512 |
| `context_length` | how many tokens the model sees | 64–256 |
| `embedding dim` | size of token vectors | 64–512 |
| `layers / heads` | depth / parallel attention | 4–12 / 4–8 |
| `epochs / steps` | how long to train | until val loss stops falling |
| `weight decay` | the "don't overfit" penalty | 0.01–0.1 |

**CRITICAL RULE:** watch the VALIDATION loss (never trained on), not just training loss.
- train ↓, val ↓ → still learning, keep going
- train ↓, val ↑ → OVERFITTING. Stop, add dropout/weight decay, shrink model.
- both flat → lr too small or data bad.

A tiny GPT at 1M params on 1MB text: trains in minutes on CPU or <1min on GPU, and can
already "write" plausible text. That's a REAL model you made from zero.

---

## 8. STEP 7 — EVALUATE

- Perplexity = `exp(loss)` → "how surprised is the model"
- Generate samples and READ them (loss can look good, output can still be boring)
- For classifiers: accuracy / precision / recall / F1
- Write an eval set of prompts you care about and score all outputs.

Verb: "Honestly evaluate, don't fall in love with your loss number."

---

## 9. STEP 8 — PACKAGE & SERVE (turn the model into an API)

The model is just a `.pt` file of weights. Wrap it:

```python
# app.py  (FastAPI)
from fastapi import FastAPI
import torch, model_arch

app = FastAPI()
m = model_arch.GPT()
m.load_state_dict(torch.load("my_tiny_gpt.pt", map_location="cpu"))
m.eval()

@app.post("/generate")
def generate(prompt: str, max_len: int = 100):
    tokens = m.generate(prompt, max_len)     # autoregressive loop
    return {"text": tokens}
```

Run: `uvicorn app:app --host 0.0.0.0 --port 8000`

For BIG models use **vLLM/SGLang** (PagedAttention, batching) or **Ollama** for local.
You're already a FastAPI dev — you know this half.

---

## 10. STEP 9 — DEPLOY ON A SERVER

### Local/VPS (cheap, learning)
```
Dockerfile: python:3.11 + pip install torch fastapi uvicorn
           → copy app.py + model weights → EXPOSE 8000 → CMD uvicorn app:app
docker build -t mygpt .            # build image
docker run -p 8000:8000 mygpt     # run container  →  http://server:8000/generate
```
- Tiny GPT: runs on any 1GB RAM VPS.  (Gold of learning.)
- 7B model: needs ~14GB VRAM GPU (INT4) → rent from **Vast.ai / RunPod / Lambda / Azure VM**.

### Cloud (production path)
| Provider | What you use | Cost feels |
|---|---|---|
| **Azure ML / Azure GPU VM** | notebook/vm, model registry, endpoint | most used by companies (you're on Azure path) |
| AWS SageMaker | end-to-end train→deploy | rich, expensive |
| HF Spaces / Gradio | instant demo URLs | free, great for portfolio |
| Modal / RunPod / Vast.ai | serverless GPU | cheap, modern |

### The production checklist
```
health endpoint  ✅  /health returns 200
auth             ✅  API key header
scaling          ✅  1 GPU + queue, or serverless
monitoring       ✅  log tokens, latency, error rate
GPU memory       ✅  choose dtype: fp16 / int8 / int4
```

---

## 11. THE 5-STEP ACTION PLAN FOR YOU

To learn this properly, do it in this exact order (matches your sprint):

1. **Read** the full theory in `LLM-HOW-QWEN3-TRAINED-WORKS-END-TO-END.md` (done ✅)
2. **Run** a real hand-rolled tiny GPT from scratch (miniGPT/nanoGPT) on your PC with the
   training loop above — this answers your "how to train data + use algorithm" 100%.
3. **Serve it** yourself with FastAPI (you already know FastAPI — it's 30 min).
4. **Deploy** it on a free Hugging Face Space or a cheap VPS → live URL = portfolio proof.
5. Then scale the SAME 9 steps to a real open model (Qwen3-4B): Ollama locally → vLLM →
   Docker → cloud. Same pipeline, bigger brain.

Each step is 1–2 days. Total: ~1 week to go "I trained and deployed a model end-to-end."

---

## 12. WHY THIS MAKES YOU HIREABLE

The 9-step process is EXACTLY what a production AI engineer does — just with bigger
numbers. An interviewer asks "walk me through a model you'd ship," you answer:

> "Define task → collect data → tokenize → pick architecture → cross-entropy + AdamW →
> train watching validation loss → evaluate → wrap in FastAPI → Docker → cloud, with
> health, auth, monitoring."

That sentence, backed by a real deployed thing, is worth more than ten certificates.

---

## 13. MINI QUIZ

1. What's the difference between "from scratch small model" vs "pre-train 235B" — why is
   the second not feasible for an individual?
2. Write the exact 4-line training loop (forward → loss → backward → step).
3. You see train loss ↓ but val loss ↑. What's happening? Fix with 2 dials.
4. Why AdamW and not plain SGD for transformers?
5. Order the micro-services for deploying a model: Docker, uvicorn/FastAPI, health check,
   auth key, GPU/CPU dtype.
6. Which tokenizer does "most real models" use (not character-level)?
7. You have 1GB of clean domain text. What 2 things decided your model's quality before a
   single weight is trained?
8. Perplexity = exp(loss). Loss 1.0 → perplexity ≈ ? (roughly)