# GPU Cost Estimation — Complete Guide with Worked Examples

> Quick reference for AI/ML engineer interviews. Cloud GPU pricing, memory math,
> full worked cost tables for training and inference across providers, and optimization strategies.
> Every table includes the arithmetic so you can reproduce it in an interview.

---

## Cloud GPU Pricing (2025-2026)

| GPU | VRAM | On-Demand ($/hr) | Spot ($/hr) | Best For |
|-----|------|------------------|-------------|----------|
| NVIDIA T4 | 16 GB | $0.35-0.50 | $0.10-0.15 | Inference, fine-tuning small models |
| NVIDIA A10G | 24 GB | $0.75-1.00 | $0.20-0.30 | Fine-tuning 7B, small training |
| NVIDIA A100 40GB | 40 GB | $2.50-3.50 | $0.70-1.00 | Training up to 30B, inference |
| NVIDIA A100 80GB | 80 GB | $3.50-5.00 | $1.00-1.50 | Training up to 70B |
| NVIDIA H100 80GB | 80 GB | $3.00-4.50 | $1.00-1.50 | Large training, fast inference |
| NVIDIA H100 NVL | 94 GB | $4.50-6.00 | $1.50-2.00 | Largest models |
| NVIDIA L4 | 24 GB | $0.50-0.80 | $0.15-0.25 | Video, inference |
| NVIDIA L40S | 48 GB | $1.50-2.50 | $0.50-0.80 | Training, inference |

**Spot savings:** 50-75% off on-demand. Use for fault-tolerant workloads (training with checkpointing).

---

## GPU Memory Math (the formulas you must memorize)

```
Model loading memory:
  FP32: 4 bytes per parameter
  FP16/BF16: 2 bytes per parameter
  INT8: 1 byte per parameter
  INT4 (quantized): 0.5 bytes per parameter

KV cache memory (inference):
  Per token per layer: 2 (K, V) x d_model x 2 bytes (BF16)
  Total: 2 x num_layers x seq_len x d_model x 2 bytes x batch_size

Optimizer memory (training, Adam):
  12 bytes per parameter (params 4B + momentum 4B + variance 4B)
  Total training memory: model + gradients + optimizer + activations
```

### Quick Size Estimates

| Model | FP16 weights | INT4 weights | Training (Adam) | KV cache (4K ctx, batch=1) |
|-------|-------------|-------------|-----------------|---------------------------|
| 1B | 2 GB | 0.5 GB | ~12 GB | ~0.1 GB |
| 7B | 14 GB | 3.5 GB | ~84 GB | ~0.5 GB |
| 13B | 26 GB | 6.5 GB | ~156 GB | ~1 GB |
| 70B | 140 GB | 35 GB | ~840 GB | ~4 GB |
| 70B (8-bit) | 70 GB | 35 GB | ~420 GB | ~4 GB |

---

## Worked Example 1 — Fine-tuning a 7B Model

### Scenario
Fine-tune Llama-2-7B on 10K examples, 3 epochs, LoRA (rank 8).

### Memory Calculation
```
Model weights (BF16):       7B x 2 bytes   =   14 GB
LoRA parameters:            2 x 4096 x 8    =   64 KB (negligible)
Optimizer (Adam):           14 GB / 4 x 4   =   14 GB (only LoRA params, ~0.1 GB)
Activations (batch=8):      ~4 GB
Total GPU memory needed:    ~18-19 GB
Fits on: 1x A10G (24 GB) or 1x A100 40GB
```

### Time Estimation
```
Forward + backward per batch (batch_size=8, 10K examples):
  Steps per epoch = 10000 / 8 = 1250 steps
  Time per step (A10G): ~2 seconds
  Time per epoch = 1250 x 2 = 2500 seconds = ~42 minutes
  3 epochs = ~125 minutes = ~2 hours
```

### Cost Calculation
```
On-demand A10G ($0.85/hr):
  2 hours x $0.85 = $1.70

Spot A10G ($0.25/hr):
  2 hours x $0.25 = $0.50

On-demand A100 40GB ($3.00/hr):
  2 hours x $3.00 = $6.00 (faster, ~45 min total)
```

---

## Worked Example 2 — Fine-tuning a 13B Model

### Scenario
Fine-tune a 13B model on 10K examples, 3 epochs, full fine-tuning (no LoRA).

### Memory Calculation
```
Model weights (BF16):       13B x 2 bytes   =   26 GB
Gradients (BF16):           13B x 2 bytes   =   26 GB
Optimizer states (Adam):    13B x 8 bytes   =  104 GB (momentum + variance)
Activations (batch=4):      ~6 GB
Total GPU memory needed:    ~162 GB
Fits on: 2x A100 80GB (with tensor parallelism) or 4x A100 40GB
```

### Time Estimation
```
Steps per epoch: 10000 / 4 = 2500 steps
Time per step (2x A100 80GB): ~4 seconds
Time per epoch = 2500 x 4 = 10000 seconds = ~2.8 hours
3 epochs = ~8.3 hours
```

### Cost Calculation
```
On-demand 2x A100 80GB ($4.25/hr each):
  8.3 hours x 2 x $4.25 = $70.55

Spot 2x A100 80GB ($1.25/hr each):
  8.3 hours x 2 x $1.25 = $20.75

With LoRA on 1x A100 40GB:
  Time: ~3 hours (less memory, more batch size)
  Cost: 3 x $3.00 = $9.00 on-demand, $2.10 spot
```

---

## Worked Example 3 — Training a 1B Model from Scratch

### Scenario
Train a 1B parameter model on 100B tokens (common Chinchilla-optimal ratio).

### Memory Calculation
```
Model weights (BF16):       1B x 2 bytes    =    2 GB
Gradients:                  1B x 2 bytes    =    2 GB
Optimizer states:           1B x 8 bytes    =    8 GB
Activations (batch=256):    ~8 GB
Total per GPU:              ~20 GB
Fits on: 1x A100 40GB easily (batch size can be larger)
```

### Time Estimation
```
Total tokens: 100B
Tokens per step (batch=256 x 2048 seq_len): 524,288 tokens
Steps: 100B / 524K = ~190,735 steps
Time per step (A100 80GB): ~0.5 seconds
Total time: 190,735 x 0.5 = 95,367 seconds = ~26.5 hours
With 4x A100: ~6.6 hours (linear scaling assumption, ~80% efficiency)
```

### Cost Calculation
```
On-demand 4x A100 80GB ($4.25/hr each):
  6.6 hours x 4 x $4.25 = $112.20

Spot 4x A100 80GB ($1.25/hr each):
  6.6 hours x 4 x $1.25 = $33.00

For a 7B model on 140B tokens:
  Time: ~7x longer = ~46 hours on 4x A100
  Cost: 46 x 4 x $4.25 = $782 on-demand
  Cost spot: 46 x 4 x $1.25 = $230 spot
```

---

## Worked Example 4 — Training a 70B Model

### Scenario
Fine-tune Llama-2-70B on 1K examples with LoRA.

### Memory Calculation
```
Model weights (BF16):       70B x 2 bytes   =  140 GB
LoRA parameters:            2 x 8192 x 8    =  128 KB (negligible)
Optimizer:                  ~0.1 GB (LoRA only)
Activations:                ~4 GB
Total:                      ~145 GB
Fits on: 2x A100 80GB (with offloading) or 4x A100 80GB
```

### Cost Calculation
```
On-demand 4x A100 80GB ($4.25/hr each):
  Time: ~4 hours
  Cost: 4 x 4 x $4.25 = $68.00

Spot 4x A100 80GB ($1.25/hr each):
  Cost: 4 x 4 x $1.25 = $20.00

Alternative: 2x H100 80GB ($3.75/hr each):
  Time: ~2.5 hours (H100 is 2x faster)
  Cost: 2.5 x 2 x $3.75 = $18.75 on-demand
```

---

## Worked Example 5 — Inference Cost for a 7B Model

### Scenario
Serve a 7B model (INT4 quantized) at 500 requests/second, average 500 tokens output.

### Throughput Calculation
```
Model size (INT4): 3.5 GB (fits on T4)
Token generation (T4): ~40 tokens/sec per request (without batching)
With continuous batching (vLLM, batch=8): ~320 tokens/sec total throughput
Required throughput: 500 req/s x 500 tokens = 250,000 tokens/sec

GPUs needed: 250,000 / 320 = ~781 T4 GPUs (too many!)

Alternative: A10G (INT4): ~80 tokens/sec per request, batch=16: ~1280 tokens/sec
GPUs needed: 250,000 / 1280 = ~195 A10G GPUs (still too many for a single model)

Realistic: batch requests, accept latency, use larger GPUs.
With A100 80GB (INT4): ~200 tokens/sec per request, batch=32: ~6400 tokens/sec
GPUs needed: 250,000 / 6400 = ~39 A100 GPUs
```

### Cost for Inference
```
39x A100 80GB on-demand ($4.25/hr):
  39 x $4.25 = $165.75/hr = $3,978/day

39x A100 80GB spot ($1.25/hr):
  39 x $1.25 = $48.75/hr = $1,170/day

Alternative: 20x H100 80GB ($3.75/hr):
  20 x $3.75 = $75/hr = $1,800/day (2x throughput per GPU)
```

---

## Provider Comparison Table

| Provider | GPU | On-Demand ($/hr) | Spot ($/hr) | Notes |
|----------|-----|------------------|-------------|-------|
| AWS | A10G | $0.85 | $0.25 | Good for 7B inference |
| AWS | A100 40GB | $3.00 | $0.75 | SageMaker endpoint |
| AWS | A100 80GB | $4.50 | $1.25 | p4d instances |
| AWS | H100 80GB | $5.50 | $1.50 | p5 instances |
| GCP | A10G | $0.75 | $0.20 | Vertex AI |
| GCP | A100 40GB | $2.95 | $0.80 | A2 instances |
| GCP | A100 80GB | $4.25 | $1.20 | A2 Ultra |
| Azure | A10G | $0.80 | $0.22 | ND A10 v4 |
| Azure | A100 80GB | $4.10 | $1.10 | ND A100 v4 |
| Lambda | A100 80GB | $2.49 | $1.10 | On-demand only |
| Lambda | H100 80GB | $3.49 | $1.50 | On-demand only |
| RunPod | A100 80GB | $2.19 | $0.40 | Community cloud |
| RunPod | H100 80GB | $3.89 | $0.80 | Community cloud |
| CoreWeave | A100 80GB | $2.06 | $0.80 | Kubernetes-native |

**Cheapest for 7B fine-tuning:** Lambda or RunPod A100 spot at ~$0.40-1.10/hr
**Cheapest for 7B inference:** RunPod T4 at ~$0.10-0.15/hr (spot)

---

## Cost Optimization Strategies

1. **Quantization:** INT4 reduces memory 4x, speed 2-3x, minimal quality loss
2. **LoRA:** Train 0.4% of parameters, 10-100x cheaper than full fine-tuning
3. **Spot instances:** 50-75% savings for training (use checkpointing every 100 steps)
4. **Batching:** Group inference requests to maximize GPU utilization (target > 80%)
5. **Distillation:** Train small model to mimic large model, serve the small one
6. **Caching:** Cache repeated prompts/completions, reduce token count
7. **Right-sizing:** T4 for 7B INT4 inference ($0.15/hr), not H100 ($4.50/hr)
8. **Model pruning:** Remove redundant weights, reduce model size 2-3x

---

## Interview Talking Points

1. "I would start with quantized inference on T4, upgrade to A10G only if quality requires it."
2. "For training, spot instances with checkpointing every 100 steps gives 70% savings."
3. "Batch inference requests to keep GPU utilization above 80%."
4. "Use CUPED to reduce A/B test variance by 30-50%, saving GPU hours on experiments."
5. "Cache system prompts and few-shot examples to reduce token count."
6. "LoRA fine-tuning of a 7B model costs under $1 on a spot A100."
7. "The biggest cost in LLM serving is memory bandwidth, not compute — quantization helps most."

---

## Quick Reference Formulas

```
Cost = GPU_hourly_rate x hours x num_gpus
Hours = (num_samples x epochs x forward_pass_time) / (batch_size x num_gpus)
Throughput = batch_size x num_gpus / (forward_time + backward_time)
Utilization = active_compute_time / total_time
Break-even (spot vs on-demand): spot_savings x on_demand_price x hours > spot_reliability_loss
```
