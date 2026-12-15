# HOW AN LLM (QWEN3) IS TRAINED & WORKS — END TO END

> The complete lifecycle of a large language model, from raw text to a production chatbot.
> Uses Qwen3 (the repo you cloned in htdocs) as the working example. Written for a 3-year
> backend dev learning Python — every concept gets a real-world mapping.

---

## PART 0 — THE 30-SECOND VERSION

```
Text → tokens → embeddings → Transformer (attention) → next-token probabilities
  → sample one token → append → repeat until END

Training = 3 stages:
  1. PRE-TRAINING   : learn language from trillions of raw tokens (predict next word)
  2. SFT            : learn to ANSWER (follow instructions) with human/teacher data
  3. ALIGNMENT      : learn to be HELPFUL/HONEST via rewards (RLHF / RLVR)

Then you can: fine-tune it further (LoRA), shrink it (quantization), serve it (vLLM),
or plug it into apps (RAG, agents, FastAPI).
```

A model is NOT software with an if/else. It is a **giant probability calculator** built
from billions of learned numbers. It picks the most likely next token given all previous
tokens. That's the entire magic.

---

## PART 1 — WHAT TOKENS ARE (the model's alphabet)

LLMs don't read letters or words. They read **tokens** — chunks of text.

| Text | Tokenized as |
|---|---|
| "Hello world" | `Hello` + `world` |
| "Raushan lives in Patna" | `Raus` `han` ` lives` ` in` ` Pat` `na` |
| "Python" | `Python` |

- **Why tokens, not words?** Words are infinite; tokens are a fixed vocabulary
  (Qwen3 uses a BPE tokenizer, ~151,936 tokens).
- Unknown or rare words get split into pieces — that's why models can spell anything.
- **Rough cost formula:** 1 English token ≈ 0.75 words. 1000 tokens ≈ 750 words.
- **PHP→Python mapping:** a tokenizer is like PHP's `str_word_count` but smarter — it knows
  sub-words, so it never chokes on an unknown word.

The context window = maximum tokens the model can "see" at once. Qwen3 = 256K tokens,
extendable to 1M (that's ~750K words — an entire book trilogy in one prompt).

---

## PART 2 — EMBEDDINGS (turning tokens into math)

A token string can't be fed to a neural net. It must become **numbers**.

- The model has a huge lookup table: every token → a vector of numbers
  (e.g. 4096 numbers per token for a smaller model).
- These vectors = **embeddings**. Similar-meaning tokens end up near each other in
  multi-dimensional space.
  - `king` ≈ `queen` − `woman` + `man` (embeddings encode MEANING, not spelling)
- The embedding is the input to the transformer layers.

Think: like an `assoc array` where `$embedding['king']` returns a 4096-length array — but
the values were LEARNED, not hand-written.

---

## PART 3 — THE TRANSFORMER (the engine)

The Qwen3 Transformer is a stack of layers (e.g. 64 layers for a big model). Each layer has
two main parts:

### 3A. Attention — the "who matters here" mechanism

For each token, the model computes attention: **how much should I pay attention to every
other token?**

For every token, three vectors are created by learned weight matrices:
- **Q = Query** — "what am I looking for?"
- **K = Key** — "what do I have to offer?"
- **V = Value** — "what do I actually contain?"

Score = how well each key matches the query → softmax → weighted sum of values.

```
Attention(Q,K,V) = softmax(Q·Kᵀ / √d) · V
```

A small intuitive view with 3 tokens "cat sat mat":

```
          Q: "cat"  looking for an animal action word
          K: "sat"  offers 'a verb'
    score bond → "sat" gets high attention from "cat"
```

- **Multi-head attention:** they run this Q/K/V dance several times in parallel (8–32 heads),
  each head learning a different relationship (grammar, subject-verb, topic, distance...).
- **Causal mask:** a token can only attend to PAST tokens (left of itself). The model cannot
  look ahead — that's what makes it autoregressive (predicts strictly left → right).

### 3B. MLP / Feed-forward — the "compute" after attention

After mixing information via attention, each token passes through a dense neural network
(feed-forward) with nonlinearity (SwiGLU in Qwen3). This is where the "thinking" happens —
nonlinear transformations to represent more complex patterns.

### 3C. Architecture extras that make Qwen3 fast
- **RoPE (Rotary Position Embedding):** injects position info into Q/K so the model knows
  word order. Critical for long context (256K).
- **GQA (Grouped Query Attention):** share K/V heads across query groups → less memory,
  faster inference, almost no quality loss.
- **LayerNorm + residual connections:** stability during training of very deep networks.

**Big-picture:** a token enters, passes through ~64 layers of attention + MLP (each layer
reading and rewriting its vector), and emerges as a **hidden state** that encodes everything
it "understood" in context. PHP analogy: each layer is a `map()` pass over the token array,
each pass refining the meaning.

---

## PART 4 — MoE: MIXTURE OF EXPERTS (what makes Qwen3 special)

Qwen3-235B-A22B is an **MoE** model:
- **235B total parameters** (weights stored)
- Only **22B active per token** — a small router network picks which ~few experts run.

```
                  ┌─ expert_1 (FFN A)
router ──token───►├─ expert_2 (FFN B)   ← only top-2 chosen
                  └─ expert_64 (FFN C)
```

- Each expert is a specialized feed-forward network. One may specialize in code, one in
  math, one in multilingual text.
- The **router** (a tiny learned network) scores each expert per token; only the top-2
  contribute (classic MoE uses top-2 routing).
- **Why?** Massive total capacity (235B knows a LOT) at the cost of a small model per token
  (22B active = faster, less VRAM). Dense 235B would need 4–5× the compute.
- Trade-off: more memory to store all experts; system/operator knows which experts to load.
- 30B-A3B = 30B total / 3B active — the "small MoE".

**Interview answer:** *"MoE is sparse activation — a router sends each token to the best few
expert subnetworks, so you get the capacity of a giant model with the per-token cost of a
small one."*

---

## PART 5 — TRAINING STAGE 1: PRE-TRAINING (learn the language)

### Data
- Qwen3 pretrained on trillions of tokens: web pages, books, code, scientific papers, 100+
  languages. Quality-filtered and deduplicated (data quality > quantity for final behavior).
- Linux/PHP segment: code is pretraining data too — models "know" syntax because they saw
  millions of GitHub files.

### Task: next-token prediction (self-supervised)
Give the model a sequence; ask it to predict the next token. No human labels needed — the
text itself is the label. That's why it's called **self-supervised** (free labels).

```
Input:   "The quick brown"
Target:  "fox"
```

### The loss (how the model learns)
- Model outputs a probability over ALL ~152K tokens.
- We compare to the target's one-hot vector via **cross-entropy loss**:
  - low loss = model confident & right
  - high loss = model wrong or unsure
- **Backpropagation** computes how much each parameter (weight) contributed to the loss.
- **Gradient descent** takes a small step to reduce loss: `θ = θ − lr · ∇loss`.

### Training at scale
- Batching: thousands of sequences per step on thousands of GPUs (TPUs/A100s/H100s).
- Optimizer: AdamW. Precision: BF16 (mixed precision) to save memory/bandwidth.
- Weeks of compute → the largest single cost of building a model ($500M+ for frontier models).

### What emerges from next-token prediction
- Grammar, facts, reasoning, code, translation, world knowledge — all from "predict next".
- The model becomes a *completion machine* — its default is "continue the text".
- This is exactly why base models are bad at chat: given a prompt, they'd try to
  *continue* it, not *answer* it. Stage 2 fixes this.

---

## PART 6 — TRAINING STAGE 2: SFT (Supervised Fine-Tuning)

Now train on **(instruction, answer)** pairs — that's ~1–10M high-quality examples
(manually written + teacher-model distilled).

```
Input:   "Explain what MLE is"     →  Output: "ML Estimate is..."
Input:   "Write a Python list sum"
```

- Same next-token loss, but now the target is the *right answer* — so the model learns the
  chat format: `User: ... Assistant: ...`.
- This is "instruction following" / chat tuning. Base model → instruct model.
- Qwen3 famously used a big, carefully curated SFT corpus (millions of examples).

**This is also where user-side fine-tuning happens.** To fine-tune Qwen3 yourself, you do
SFT on your own data (your system→output examples), typically with LoRA.

---

## PART 7 — TRAINING STAGE 3: ALIGNMENT (RLHF / thinking mode)

SFT gives a good chat model but it might still be lazy, overlong, or wrong in ways humans
dislike. Alignment teaches **preferences**.

### RLHF (Reinforcement Learning from Human Feedback) — classic PPO
1. Train a **reward model** — a small model that scores answers: given (prompt, answer),
   it outputs "how good" (e.g. 0.0–1.0).
2. The policy (Qwen3) generates answers; the reward model scores them.
3. **PPO** updates the model to maximize expected reward while staying close to the SFT
   model (KL penalty — don't drift too far, don't over-optimize).
4. Human preference data = pairs of answers ranked by humans (or AI judges).

### RLVR / GRPO — Qwen3's trick for THINKING mode
Modern thinking models (Qwen3-Thinking, DeepSeek-R1) use:
- **RLVR (Reinforcement Learning with Verifiable Rewards):** reward is not a subjective
  judge — it's a **provable** outcome (did the math answer match? did the code pass tests?
  is the final answer correct?).
- **GRPO** (Group Relative Policy Optimization): sample several candidate answers for the
  same prompt, score each objectively, and update comparisons — cheaper than PPO (no
  separate critic model).
- Result: the model discovered that **emitting a long "thinking" chain before the final
  answer** improves correctness → thinking mode is EMERGENT from RL, not hand-programmed.

### Thinking vs non-thinking mode (Qwen3 feature)
- Qwen3-Instruct : short, direct, fast answer (non-thinking).
- Qwen3-Thinking: writes a long internal reasoning trace inside special tags, then the final
  answer. Same weights, different inference setting/prefix prompt that tells it to reason.
- Cost: thinking burns 10–100× more tokens → 10–100× more compute/latency. Choose per use.

---

## PART 8 — INFERENCE: HOW THE MODEL "WORKS" AT RUNTIME

### Step by step (what actually happens when you type a prompt)
1. Prompt → tokenizer → token IDs.  2. Tokens → embeddings.
3. Push through all transformer layers (attention + MLP) → final hidden state.
4. **LM head** (a linear layer) maps hidden state → logits over 152K vocab.
5. **Softmax** → probabilities.  6. **Sampling** picks the next token.
7. Append the new token to the prompt → **the whole sequence repeats**. One new token at a
   time (autoregressive).

### Sampling parameters (the "creativity dials")
| Param | Default | Effect |
|---|---|---|
| `temperature` | ~0.7 | spread of probabilities; higher = more random/creative |
| `top_p` | ~0.9 | nucleus sampling — only consider tokens within top 90% mass |
| `top_k` | — | only consider top-K tokens |
| `max_tokens` | — | when to stop (generation length cap) |
| `stop` | — | stop string(s), e.g. `["<|endoftext|>", "\n\n"]` |
| `repetition_penalty` | ~1.0..1.2 | discourage loops |

Temperature = 0 → greedy, most likely token every time (good for math/code).
Temperature = 1.2 → creative, varied (good for stories).

### KV Cache — the inference superpower
Each attention step recomputes nothing for OLD tokens if we store their K & V vectors:
- First token: compute full attention (prompt phase / prefill) — fast.
- Every next token: only compute the NEW token's attention vs cached K/V (decode phase).
- Memory cost: KV cache grows with context length × layers × heads × dim.
- That's why 256K context = big RAM requirement; GQA shrinks this cache.

### GPU memory math (rough, for small models)
- Storage: 1B params ≈ 2GB in BF16 → a 4B model ≈ 8GB → fits a 12GB GPU.
- Qwen3-235B-A22B: ~470GB+ even in BF16 → needs several A100s, OR quantization:
  - INT4 (GGUF/AWQ): ≈ 0.5 bytes/param → ~120GB → feasible on strong multi-GPU/dual-3090
    rigs; on CPU it's slow but runnable with llama.cpp.
- On the eval folder in htdocs you used the **API** — someone else's GPUs run the 235B;
  you call it over HTTP.

---

## PART 9 — QUANTIZATION (shrinking the model)

- Idea: weights normally stored in 16-bit (BF16) floats. Quantization stores them in 8 or 4
  bits → 2–4× smaller, uses cheaper GPUs/CPU, slower but often acceptable.
- **GPTQ** (GPU, W4A16 — weights 4-bit, activations 16-bit), **AWQ** (activation-aware,
  keeps important weights in higher precision).
- **GGUF** = the llama.cpp format → run on CPU/Ollama (`ollama run qwen3`).
- Rule of thumb: INT4 keeps ~95–98% quality for chat; slightly worse for coding/math.

---

## PART 10 — FINE-TUNING (making it YOURS with LoRA/QLoRA)

Full fine-tuning (update all weights) of a big model costs too much. Instead:
- **LoRA (Low-Rank Adaptation):** freeze the base weights. Train only small low-rank update
  matrices (A, B) injected near the weight matrices. ~0.5–1% of params trainable.
  - `W' = W + α·B·A`  (A: [r×k], B: [d×r], rank r = 8–64)
  - Result: a tiny adapter file (MBs) that you merge or load on top of the base model.
- **QLoRA:** do LoRA on a QUANTIZED (4-bit) base model → a single 24GB consumer GPU can
  fine-tune a 7–13B model.
- The `examples/llama-factory/` configs in the Qwen3 repo are exactly these:
  `qwen2-7b-lora-sft.yaml`, `qwen2-7b-qlora-sft.yaml`.
- Use cases: learn a company's tone, domain knowledge, tool-calling format, or a custom
  output schema. Prefer RAG when the knowledge is factual; fine-tune when the BEHAVIOR/
  FORMAT must change.

---

## PART 11 — DEPLOYMENT & SERVING (vLLM)

Inference frameworks exist because naive Transformers are slow:
- **vLLM** uses **PagedAttention** (virtual-memory-like KV cache), continuous batching,
  tensor parallelism → throughput 10–20× naive.
- **SGLang** — faster structured decoding + RadixAttention for sharing prompt KV cache.
- **TGI/Transformers** for smaller/simpler needs. `docker/` has a CUDA 12.1 image.
- Serve a REST endpoint → your FastAPI/agent code calls it. This is "self-hosted OpenAI".

---

## PART 12 — PUTTING IT IN AN APP: RAG + AGENTS

An LLM alone has no live data and no arms. Two patterns:

### RAG (Retrieval-Augmented Generation) — give it your documents
```
Query → embed → search vector DB (FAISS/Qdrant/Pinecone) → top-k chunks
     → prompt = [context chunks] + query → LLM answers with citations
```
Fixes hallucination + stale data without retraining. This is the 89%-of-JDs skill.

### Agents — give it tools
```
ReAct loop: LLM decides action → calls tool (API/Db/code) → observes result → decides next
```
Qwen3 is agent-strong: function calling, tool use, web search, code exec. Your telecalling
agent (FastAPI + LLM) is already this pattern. LangGraph/CrewAI orchestrate multi-step loops.

---

## PART 13 — EVALUATION (how "good" is measured)

The eval folder you already have ran **ARC-AGI** (abstract reasoning grid puzzles).
Qwen3-235B-A22B-Instruct-2507 scored **0.4075** on arc_agi_1.

Standard benchmarks:
| Benchmark | Measures |
|---|---|
| MMLU | world knowledge + reasoning (multiple choice) |
| HumanEval / LiveCodeBench | code generation |
| GSM8K / MATH | math problem solving |
| ARC-AGI | abstract reasoning (hardest) |
| IFEval / MT-Bench | instruction following / human preference |

- **40.75% on ARC-AGI** is notable because ARC-AGI is famously hard for standard LLMs
  (~50–70% humans); frontier models only recently crossed ~50–80%.
- Eval matters for your resume: "ran evals on Qwen3-235B ARC-AGI, 40.75%" is demonstrable AI
  engineering. Evaluation = how you prove an agent/RAG works (the 28%-of-JDs eval skill).

---

## THE WHOLE PICTURE (one paragraph for interviews)

> "An LLM like Qwen3 turns text into tokens, embeds them into vectors, then passes them
> through dozens of transformer layers that use attention to reweight what matters; it's
> trained in three stages — self-supervised next-token prediction on trillions of tokens,
> supervised fine-tuning on instruction/answer pairs, and reinforcement-learning alignment
> with verifiable rewards (which is what produced an emergent thinking mode in MoE models
> like 235B-A22B). At inference it auto-regressively samples one token at a time using a KV
> cache, is cheapened with quantization, fine-tuned with LoRA/QLoRA, served fast with vLLM,
> and plugged into apps via RAG and agents. Everything is a learned probability, not a
> rule."

---

## PART 14 — THE ALGORITHM MAP (which algorithm runs where)

Every "it works" in this file is ALGORITHMS running on top of learned numbers. Map:

### Training-time algorithms
| Algorithm | Stage | Job |
|---|---|---|
| **Cross-entropy loss** | pre-train + SFT | measures how wrong the next-token prediction is: `-Σ yᵢ log(pᵢ)` |
| **Backpropagation** | all | chain rule backward through layers → each weight's "share of blame" |
| **Gradient Descent / AdamW** | all | moves weights to reduce loss. AdamW = per-parameter adaptive step + momentum + weight decay |
| **Mixed-precision (BF16/FP16)** | training | compute fast + save memory without losing accuracy |
| **Teacher forcing** | SFT | feed the CORRECT previous tokens during training (not the model's own guesses) |
| **PPO** | RLHF | actor-critic RL: update policy to maximize reward while KL-limited against SFT model |
| **PPO / GRPO** | RLVR (thinking) | GRPO = group-relative: sample many answers, compare objectively, no critic model |
| **KL divergence** | RL | penalty stopping the model from drifting too far from the safe SFT behavior |

### Model-architecture algorithms
| Algorithm | Where | Job |
|---|---|---|
| **BPE (Byte-Pair Encoding)** | tokenizer | merges frequent char pairs → subword vocabulary (152K) |
| **Embedding lookup + linear transform** | input | token id → dense vector |
| **Scaled Dot-Product Attention** | every layer | `softmax(Q·Kᵀ/√d)·V` — reweight each token by relevance |
| **Multi-head attention** | every layer | 8–32 attention runs in parallel, each a different "aspect" |
| **RoPE (rotation)** | Q/K | injects position via rotation matrices → long-context (256K) |
| **GQA (grouped q-query attention)** | serving | share K/V heads across Q groups → smaller KV cache |
| **SwiGLU activation** | MLP | a gated nonlinearity: `gelu(W₁x) ⊙ (W₂x)` — the "compute" each token does |
| **Softmax** | everywhere | turns scores into probabilities that sum to 1 |
| **LayerNorm** | every layer | normalizes hidden states → stable training |
| **Top-k MoE routing** | experts | softmax router scores 64 experts → keep top-2 per token |

### Inference-time algorithms (the "sampling" you actually control)
| Algorithm | Behavior | When |
|---|---|---|
| **Greedy (argmax)** | always pick most-likely token | math, code, factual — deterministic |
| **Temperature** | rescale logits by 1/T, softmax | low=sharp/precise, high=creative/random |
| **Top-k** | only top K tokens eligible | avoids rare garbage words |
| **Top-p / nucleus** | keep tokens until cumulative prob ≥ p | default, best balance |
| **Beam search** | keep B best partial sequences | translation/summarization (not chat) |
| **KV cache + PagedAttention (vLLM)** | reuse old K/V, page like OS memory | what makes token-2..N fast |

### Serving / data-structure algorithms
| Algorithm | Where | Job |
|---|---|---|
| **Continuous batching** | vLLM | new reqs join a running batch when a slot frees → 10-20× throughput |
| **Tensor parallelism / flash attention** | large GPUs | split layers/heads; fused kernel reduces memory traffic |
| **HNSW / IVF (ANN index)** | vector DB (RAG) | approximate nearest-neighbor search over embeddings |
| **dot-product similarity** | RAG | scores query vs chunk embeddings → top-k chunks |
| **Top-k selection (heap)** | anywhere | efficient "best k of n" — DSA relevance note |

### The DSA connection (from your 150-problem track)
- `softmax` = `e^x / Σe^x` — a running sum over 152K numbers (loop, not special).
- `top-k/p` sampling = a HEAP picking top-k + a running cumulative sum — literally your DSA.
- attention `Q·K` = matrix multiplication = nested loops over vectors.
- So DSA is the alphabet of ML: models are just BIG loops of tiny algorithms + learned
  numbers. "Algorithm" in ML *is* the thing you already practice.

---

## DRILL (answer these, I grade)

1. Why MoE (235B-A22B) is cheaper at inference than a dense 235B? Answer with "router",
   "active params", "per-token cost" in one sentence each.
2. Temperature=0 vs temperature=1.2 — when to use which, and why?
3. A token's Q = "?", K = "?", and the score = softmax(?) — fill the blanks.
4. What does the KV cache store, and which phase (prefill/decode) benefits from it?
5. Why is the base (pretrained) model bad at chat, and which training stage fixes it?
6. Rank from cheapest to most expensive to run: full fine-tune, QLoRA fine-tune, LoRA
   fine-tune, frozen inference.
7. RAG vs fine-tuning: when do you pick each?
8. Which one algorithm controls randomness at inference time, and which controls it via
   WHICH tokens are eligible at all? (two names, one line each)
9. AdamW vs plain SGD — what does AdamW add that makes LLM training work well?
10. Cross-entropy loss in one line: it's LOW when the model is ____, HIGH when it is ____.