# Fine-Tuning & PEFT — Interview Q&A

## Q1: When should you fine-tune a model vs using RAG or prompting?
**A**: Fine-tune when you need the model to learn a specific format, style, or domain behavior that prompting cannot achieve (e.g., custom code generation, structured output). Use RAG for factual knowledge that changes frequently. Use prompting for simple task formatting. Fine-tuning is expensive and does not guarantee fact accuracy—pair it with RAG for best results.

## Q2: What is LoRA and how does it work?
**A**: Low-Rank Adaptation (LoRA) freezes the pre-trained weights and injects trainable rank-decomposition matrices (`B * A`) into attention layers. The rank `r` (typically 8–64) is much smaller than the hidden dimension, so only ~0.1–1% of parameters are trained, drastically reducing memory and compute costs.

```python
from peft import LoraConfig
config = LoraConfig(r=16, lora_alpha=32, target_modules=["q_proj", "v_proj"], lora_dropout=0.05)
model = get_peft_model(model, config)
```

## Q3: How does QLoRA differ from LoRA?
**A**: QLoRA combines 4-bit NormalFloat quantization of the base model with LoRA adapters. It quantizes frozen weights to 4 bits (NF4) using double quantization, making it possible to fine-tune 65B+ models on a single consumer GPU while maintaining full LoRA performance. This is the go-to method for resource-constrained fine-tuning.

## Q4: What is DPO and how is it different from RLHF?
**A**: Direct Preference Optimization (DPO) directly optimizes the model using preference pairs (chosen vs. rejected responses) without training a separate reward model or running PPO. It treats preference optimization as a binary classification problem, simplifying the RLHF pipeline while matching its quality in most benchmarks.

## Q5: What hyperparameters matter most for fine-tuning?
**A**: Learning rate (1e-5 to 5e-5 for full FT, 1e-4 to 5e-4 for LoRA), batch size (limited by GPU memory), epochs (1–3 for most tasks), LoRA rank/alpha (higher rank = more capacity but more memory), warmup steps, and weight decay. Monitor validation loss to detect overfitting early.

## Q6: How do you choose the right LoRA rank?
**A**: Rank `r` controls adapter expressiveness. Lower rank (r=8) works for simple tasks or small datasets; higher rank (r=64) for complex tasks or diverse data. Start with r=16 as a default; increasing beyond 64 rarely helps and wastes memory. Rank 32 with alpha 64 is a common production sweet spot.

## Q7: What is catastrophic forgetting and how do you prevent it?
**A**: Catastrophic forgetting occurs when fine-tuning on new data causes the model to lose previously learned capabilities. Mitigations include using LoRA (preserves base weights), mixing in original training data (replay buffer), using low learning rates, and knowledge distillation from the original model.

## Q8: How do you evaluate a fine-tuned model?
**A**: Use task-specific metrics (accuracy, BLEU, F1) on a held-out test set. Compare against the base model and prompting-only baselines. For language quality, use perplexity, human evaluation, or LLM-as-judge with side-by-side comparisons. Always eval on both in-distribution and out-of-distribution data.

## Q9: What is the difference between full fine-tuning and PEFT?
**A**: Full fine-tuning updates all parameters, requiring multi-GPU setups for large models and producing a full model copy per task. PEFT (LoRA, QLoRA, Adapters) updates only a tiny fraction of parameters, producing small adapter files (few MB) that can be swapped at inference without duplicating the base model.

## Q10: Can you combine fine-tuning with RAG?
**A**: Yes—fine-tune for output style, format, and domain-specific reasoning, then use RAG for factual retrieval. This gives you the best of both: the model learns tone and structure during training, while facts stay current and verifiable through the retrieval pipeline. Fine-tuning improves the model's ability to use retrieved context.

## Q11: What is supervised fine-tuning (SFT)?
**A**: SFT trains the model on labeled (instruction, response) pairs using standard cross-entropy loss. It teaches the model the desired output format and behavior. This is the first stage before RLHF/DPO alignment. Quality and diversity of SFT data matter more than quantity—500 high-quality examples often outperform 50K mediocre ones.

## Q12: What is the RLHF process step by step?
**A**: (1) Collect human preference data: rank multiple model outputs. (2) Train a reward model on these rankings to predict human preference scores. (3) Fine-tune the LLM using PPO to maximize the reward model's score while staying close to the original model via a KL penalty. The KL term prevents the model from gaming the reward.

## Q13: How do you prepare data for fine-tuning?
**A**: Format data as (instruction, input, output) triples. Ensure consistent formatting (chat templates, system prompts). Clean duplicates, filter low-quality examples, and balance class distribution. Use chatml or Alpaca format for instruction-tuning. For DPO, create (chosen, rejected) pairs with clear quality differences.

```python
# Alpaca format example
{"instruction": "Summarize the article", "input": "Long article text...", "output": "Concise summary"}
```

## Q14: How do adapter weights differ from merged weights?
**A**: Adapter weights are small delta files (LoRA matrices) loaded on top of a frozen base model at inference time. Merged weights combine the adapter into the base model permanently, producing a standalone model. Merged models are faster at inference (no adapter overhead) but cannot be swapped. Adapters enable multi-tenant serving with one base model.

## Q15: When should you choose prompt engineering over fine-tuning?
**A**: Use prompting when the task is achievable with clear instructions and few-shot examples, when data is limited (<100 examples), when facts change frequently, or when you need fast iteration. Fine-tuning is warranted when prompting consistently fails to achieve the desired format/behavior, when you need lower latency (shorter prompts), or when domain-specific tone is critical.

## Q16: What is multi-GPU training and how does it work for fine-tuning?
**A**: Distributed Data Parallel (DDP) replicates the model on each GPU and splits the batch. DeepSpeed ZeRO stages partition optimizer states (stage 1), gradients (stage 2), and parameters (stage 3) across GPUs to fit larger models. For LoRA, even a single GPU suffices for most models. Use gradient accumulation to simulate larger batch sizes.

## Q17: What does quantization (int8/int4) do during fine-tuning?
**A**: Quantization reduces weight precision from FP16 to INT8 or INT4, shrinking memory footprint by 2-4x. INT8 uses 8-bit integer representation; INT4 uses 4-bit NormalFloat (NF4) in QLoRA. This enables fine-tuning 70B models on a single 24GB GPU with minimal quality loss. Dequantize weights to FP16 for gradient computation during training.

## Q18: What is the cost of fine-tuning a 7B model?
**A**: Rough estimates: full fine-tuning on 1 GPU (A100 80GB) takes 4-8 hours for 10K examples (~$5-10 on cloud). LoRA reduces this to ~1-2 hours (~$1-3). QLoRA on a consumer GPU (RTX 4090) takes 2-4 hours. Cloud costs vary: A100 ~$2-3/hr, H100 ~$4-5/hr. Data prep and eval add hidden costs.

## Q19: What is synthetic data for fine-tuning?
**A**: Generate training data using a strong LLM (GPT-4, Claude) to create instruction-response pairs. Use techniques like Self-Instruct, Evol-Instruct (WizardLM), or distillation. Synthetic data augments small datasets cheaply but requires quality filtering to avoid amplifying model biases. Validate with humans on a subset.

## Q20: What is domain adaptation in fine-tuning?
**A**: Adapt a general model to a specific domain (legal, medical, finance) by continuing pre-training on domain corpora, then instruction-tuning on domain-specific tasks. Domain adaptation improves domain-specific token understanding and jargon handling. Use unsupervised domain adaptation (pre-training) before supervised fine-tuning.

## Q21: How do tools like Llama-Factory and Axolotl help with fine-tuning?
**A**: They provide pre-built training pipelines with YAML configs, handling data loading, tokenization, LoRA setup, multi-GPU training, checkpointing, and evaluation. Llama-Factory supports 100+ models with a web UI. Axolotl is popular in the open-source community with deep customization. Both support QLoRA, DPO, and full fine-tuning out of the box.

## Q22: What is LoRA alpha and how does it relate to rank?
**A**: LoRA alpha scales the adapter's output. The effective scaling factor is `alpha / rank`. With alpha=32 and rank=16, the scaling is 2x. A common convention is to set alpha = 2 * rank. Higher alpha increases the adapter's influence on the base model. If alpha equals rank, scaling is 1x.

## Q23: How do you handle overfitting during fine-tuning?
**A**: Signs: validation loss increases while training loss decreases. Mitigations: use fewer epochs (1-3), apply dropout in LoRA layers, use early stopping, reduce learning rate, increase dataset size, use data augmentation, and monitor eval metrics during training. A good rule: stop when validation loss plateaus for 3 consecutive eval steps.

## Q24: What is the difference between SFT and instruction tuning?
**A**: They are often used interchangeably. Instruction tuning is a type of SFT where the training data follows an instruction format (task description + expected response). SFT is broader and can include any labeled input-output pair. Chat fine-tuning extends instruction tuning with multi-turn conversation data.

## Q25: How do you version and manage fine-tuned models?
**A**: Use Hugging Face Hub, MLflow, or a model registry to version adapters with metadata (base model, training data hash, hyperparameters, eval scores). Tag versions as dev/staging/production. Store the training config alongside the adapter so anyone can reproduce the model. Track which adapter version serves which production traffic.

---

## Common Mistakes

- Jumping straight to fine-tuning without trying prompting or RAG first — always start with the cheapest approach
- Using too many epochs (5+) — fine-tuning overfits quickly; 1-3 epochs is usually sufficient
- Ignoring data quality — 500 clean examples beat 50K noisy ones; invest in data curation
- Setting LoRA rank too high (256+) — diminishing returns with extra memory; start at 16-32
- Not evaluating before and after fine-tuning — you need a baseline to justify the cost
- Skipping chat template formatting — mismatched templates cause the model to generate incorrect roles
- Forgetting to log training config — if you cannot reproduce the model, you cannot maintain it
- Using the same learning rate for full FT and LoRA — LoRA needs 10-50x higher learning rate
- Not using gradient accumulation — effective batch size too small leads to unstable training
- Deploying without testing on out-of-distribution data — fine-tuned models can degrade on edge cases

---

## Chapter Quiz (5 MCQ)

**Q1: What is the primary advantage of LoRA over full fine-tuning?**
A. Higher accuracy on all benchmarks
B. Trains only a small fraction of parameters, reducing memory by ~90%
C. Does not require a GPU
D. Eliminates the need for training data

**Answer: B**

**Q2: What does QLoRA add on top of LoRA?**
A. Multi-GPU support
B. 4-bit quantization of the base model to reduce memory further
C. Automatic hyperparameter tuning
D. Built-in evaluation pipeline

**Answer: B**

**Q3: What is catastrophic forgetting?**
A. The model runs out of memory during training
B. The model loses previously learned capabilities when fine-tuned on new data
C. The model generates hallucinated outputs
D. The model's inference speed decreases after fine-tuning

**Answer: B**

**Q4: In RLHF, what prevents the model from gaming the reward model?**
A. Learning rate scheduling
B. The KL divergence penalty that keeps the model close to the original
C. Batch size limits
D. Gradient clipping

**Answer: B**

**Q5: When should you prefer RAG over fine-tuning?**
A. When you need the model to learn a new output format
B. When facts change frequently and need to stay current
C. When you want to change the model's speaking style
D. When the task requires domain-specific tokenization

**Answer: B**

---

## Next

- [15-eval/interview/qa.md](../15-eval/interview/qa.md) — Evaluating fine-tuned models
- [13-agents/interview/qa.md](../13-agents/interview/qa.md) — Agents that use fine-tuned models
- [16-mlops/interview/qa.md](../16-mlops/interview/qa.md) — MLOps for fine-tuning pipelines
- [12-rag/interview/qa.md](../12-rag/interview/qa.md) — RAG as an alternative/complement to fine-tuning
- [17-security/interview/qa.md](../17-security/interview/qa.md) — Security implications of fine-tuning
