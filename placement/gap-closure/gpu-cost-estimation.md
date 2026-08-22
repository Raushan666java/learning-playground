# GPU Cost Estimation Cheat Sheet

> Quick reference for AI/ML engineer interviews. Cloud GPU pricing, when to use what, and cost optimization strategies.

---

## Cloud GPU Pricing (as of 2025-2026)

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

## GPU Memory Rules of Thumb

**Model loading:**
- FP32: 4 bytes per parameter
- FP16/BF16: 2 bytes per parameter
- INT8: 1 byte per parameter
- INT4 (quantized): 0.5 bytes per parameter

**Quick estimates:**
- 7B model FP16: ~14 GB (needs A10G or A100 40GB)
- 13B model FP16: ~26 GB (needs A100 40GB)
- 70B model FP16: ~140 GB (needs 2x A100 80GB or 4x H100)
- 7B model INT4: ~3.5 GB (fits on T4)

**With KV cache (inference):**
- Add ~1-2 GB per 1K context length for 7B model
- Add ~4-8 GB per 1K context length for 70B model

---

## When to Use What

**Fine-tuning 7B:**
- Budget: A10G spot ($0.25/hr) or T4 ($0.40/hr)
- Time: ~2 hours on A10G for 1K examples
- Cost: ~$0.50-1.00

**Fine-tuning 13B:**
- Need: A100 40GB ($3.00/hr)
- Time: ~4 hours for 1K examples
- Cost: ~$12

**Training from scratch (1B):**
- Need: 4x A100 80GB
- Time: days to weeks
- Cost: $1,000-10,000+

**Inference (production):**
- T4 for cost-effective serving (7B INT4)
- A10G for 7B FP16
- A100 for 13B-30B

---

## Cost Optimization Strategies

1. **Quantization:** INT4 reduces memory 4x, speed 2-3x, minimal quality loss
2. **Spot instances:** 50-75% savings for training (use checkpointing)
3. **Batching:** Group requests to maximize GPU utilization
4. **Model pruning:** Remove redundant weights
5. **Distillation:** Train small model to mimic large model
6. **Caching:** Cache repeated prompts/completions
7. **Right-sizing:** Don't use H100 for 7B inference

---

## Sample Cost Estimates

| Task | Hardware | Time | Cost |
|------|----------|------|------|
| Fine-tune 7B (1K examples) | A10G spot | 2 hrs | $0.50 |
| Fine-tune 7B (10K examples) | A10G spot | 8 hrs | $2.00 |
| Fine-tune 13B (1K examples) | A100 40GB | 4 hrs | $12 |
| Inference 7B (1M tokens/day) | T4 on-demand | 24 hrs | $8-12/day |
| Inference 7B (10M tokens/day) | A10G on-demand | 24 hrs | $18-24/day |
| Train 1B from scratch | 4xA100 80GB | 7 days | $2,400 |

---

## Interview Talking Points

1. "I'd start with quantized inference on T4, upgrade to A10G only if quality requires it"
2. "For training, spot instances with checkpointing every 100 steps gives 70% savings"
3. "Batch inference requests to keep GPU utilization above 80%"
4. "Use CUPED to reduce A/B test variance by 30-50%, saving GPU hours on experiments"
5. "Cache system prompts and few-shot examples to reduce token count"

---

## Key Formulas

```
Cost = GPU_hourly_rate * hours * num_gpus
Hours = (num_samples * epochs * forward_pass_time) / (batch_size * num_gpus)
Throughput = batch_size * num_gpus / (forward_time + backward_time)
Utilization = active_compute_time / total_time
```
