# Fine-Tuning & PEFT — Interview Q&A

## Q1: When should you fine-tune a model vs using RAG or prompting?
**A**: Fine-tune when you need the model to learn a specific format, style, or domain behavior that prompting cannot achieve (e.g., custom code generation, structured output). Use RAG for factual knowledge that changes frequently. Use prompting for simple task formatting. Fine-tuning is expensive and does not guarantee fact accuracy—pair it with RAG for best results.

## Q2: What is LoRA and how does it work?
**A**: Low-Rank Adaptation (LoRA) freezes the pre-trained weights and injects trainable rank-decomposition matrices (`B * A`) into attention layers. The rank `r` (typically 8-64) is much smaller than the hidden dimension, so only ~0.1-1% of parameters are trained, drastically reducing memory and compute costs.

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
**A**: Learning rate (1e-5 to 5e-5 for full FT, 1e-4 to 5e-4 for LoRA), batch size (limited by GPU memory), epochs (1-3 for most tasks), LoRA rank/alpha (higher rank = more capacity but more memory), warmup steps, and weight decay. Monitor validation loss to detect overfitting early.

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

## Q26: How do you decide which layers to apply LoRA to?
**A**: LoRA is typically applied to attention projection matrices (q_proj, v_proj, k_proj, o_proj) since attention is where most task-specific adaptation happens. Adding LoRA to the FFN layers (gate_proj, up_proj, down_proj) provides additional capacity for complex tasks. Start with attention-only, then add FFN layers if performance is insufficient. Applying LoRA to embeddings or the output layer is rarely beneficial.

```python
# Attention-only LoRA (standard)
config = LoraConfig(target_modules=["q_proj", "v_proj"])
# Attention + FFN LoRA (higher capacity)
config = LoraConfig(target_modules=["q_proj", "v_proj", "k_proj", "o_proj",
                                     "gate_proj", "up_proj", "down_proj"])
```

## Q27: What is a chat template and why does it matter?
**A**: A chat template defines how messages are formatted into the prompt string that the model sees. Different models use different templates: ChatML (<|im_start|>user\n...), Llama 2 (<s>[INST]...), and Mistral ([INST]...). Using the wrong template during fine-tuning or inference causes the model to misinterpret message boundaries, leading to poor performance or generation of role tokens as text. Always use the tokenizer's `apply_chat_template` method rather than manually constructing chat prompts.

## Q28: What is gradient accumulation and when do you use it?
**A**: Gradient accumulation runs multiple forward-backward passes before an optimizer step, simulating a larger batch size without extra GPU memory. If your GPU fits batch_size=4 but you want effective_batch=32, accumulate gradients for 8 steps before stepping. This is critical for fine-tuning LLMs where GPU memory is the bottleneck. Pair with gradient clipping to prevent exploding gradients across accumulation steps.

```python
accumulation_steps = 8
for i, batch in enumerate(dataloader):
    loss = model(batch).loss / accumulation_steps
    loss.backward()
    if (i + 1) % accumulation_steps == 0:
        optimizer.step()
        optimizer.zero_grad()
```

## Q29: How do you handle multi-turn conversation data for fine-tuning?
**A**: Format as alternating user/assistant messages with the model's chat template. Key decisions: 1) Loss masking — compute loss only on assistant tokens, not user tokens (the model should learn to respond, not to repeat the prompt). 2) Context window — truncate oldest turns when conversations exceed the model's context length. 3) System prompt — include it consistently across all training examples. 4) Turn boundaries — ensure the model learns to stop generating at turn boundaries using special tokens.

```python
# Loss masking: only compute loss on assistant tokens
labels = input_ids.clone()
labels[:prompt_length] = -100  # mask user tokens
loss = F.cross_entropy(logits.view(-1, vocab_size), labels.view(-1), ignore_index=-100)
```

## Q30: What is the difference between LoRA and full fine-tuning in terms of model quality?
**A**: LoRA matches or approaches full fine-tuning quality for most tasks when: 1) Rank is sufficient (r=16-64). 2) Target modules include attention projections. 3) The task is well-represented in the pre-training data. Full fine-tuning may outperform LoRA on: highly specialized tasks with large datasets, tasks requiring knowledge not in the base model, or when the domain is very distant from pre-training data. The tradeoff: LoRA trains 100x fewer parameters with minimal quality loss, while full fine-tuning trains everything but requires 10-100x more compute and memory.

## Q31: What is the difference between training loss and validation loss, and how do you use them?
**A**: Training loss measures fit on the training set (how well the model memorizes/learns the data). Validation loss measures generalization on held-out data (how well it performs on unseen examples). The gap between them is your overfitting signal: if training loss falls while validation loss starts rising, the model is memorizing — stop and regularize (early stopping at the validation minimum). If both are high, you are underfitting — the model is too weak or training is insufficient. Plot both curves during training; the "early stopping point" is where validation is best, even if training would keep improving. This is the single most important control-loop diagnostic in training.

## Q32: What is the difference between a learning-rate schedule and picking a fixed learning rate?
**A**: A fixed learning rate applies one value the whole run — simple, but early training may benefit from larger steps (fast progress) and late training needs smaller ones (precise settling), so a fixed rate trades off between speed and stability. Schedules adapt: warmup (ramp from ~0 to the max over the first steps — avoids early instability), then either cosine decay (smoothly reduce to near zero — common for modern LLM/SFT training), linear decay, step decay, or plateau-based reduction. For LoRA/SFT the standard is warmup + cosine decay. In code you set a schedule via the scheduler; the guiding idea is that most of the useful optimization happens early, and small late-rate updates let the loss settle without bouncing. Compare end-checkpoint quality across schedules empirically.

## Q33: How do you avoid label noise and annotation inconsistencies in fine-tuning data?
**A**: Label quality gates fine-tuning more than quantity. Controls: 1) Clear annotation guidelines — define the task, desired tone/format, and edge-case policy (what to do with ambiguous queries). 2) Double annotation — two annotators per example; measure inter-annotator agreement and adjudicate disagreements. 3) Check for contradictions — the same query with conflicting answers will teach noise. 4) Automated passes — filter examples where the model or reviewers flag factual/format problems. 5) Balanced coverage — ensure each variant/class is represented, not just the majority pattern. 6) Out-of-scope examples — include queries that should be refused, labeled as refusal. 7) Test-set hygiene — never reuse labeled examples in the training split. A few thousand clean, consistent examples beat tens of thousands of noisy ones.

## Q34: What are the trade-offs of fine-tuning a small model vs using a large model?
**A**: Small-model fine-tuning: cheap to train and serve, low latency, can self-host (data privacy, offline), good for narrow, well-defined tasks; quality ceiling is lower for broad reasoning. Large-model use: better general quality, faster to start (no training), but costs more per request and requires trusting/streaming data to the provider (or heavy infra to host). The decision: if a fine-tuned 7B reaches your quality bar on the narrow task, it usually wins on cost/latency/privacy; if the task needs broad reasoning or long-tail knowledge, the large model justifies its cost. Evaluate both on your task with the same golden set — including cost per successful answer, not just accuracy — then decide. Hybrid is common: small fine-tuned for high-volume narrow tasks, large model routed for hard cases.

## Q35: How do you determine the right LoRA rank and alpha?
**A**: LoRA rank (r) sets the adapter's capacity — the number of low-rank directions added to the frozen weights. Rule of thumb: r=8-64 for most tasks; small tasks (format, style) work at r=8-16; complex multi-task or domain rewriting may need r=32-64 (or more). Alpha scales the adapter: when r increases, scale alpha proportionally (alpha ≈ 2*r is a common start). Increasing r increases flexibility AND compute/memory and can overtrain on small datasets. Select empirically: sweep a few ranks, watch validation (not training) metrics, and pick the smallest r that holds quality — smaller adapters generalize better and are cheaper to serve. LoRA often matches full fine-tuning within 1-2% even at modest rank, so start low and raise only if validation needs it.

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
- Not masking user tokens in the loss — computing loss on prompt tokens teaches the model to repeat input instead of generating responses
- Ignoring catastrophic forgetting — fine-tuning on narrow data can erase the model's general capabilities; use LoRA or replay buffers

## Q36: What is the LoRA merge process and when should you merge?
**A**: LoRA merge combines the adapter weights into the base model permanently: `merged_weight = base_weight + (B @ A) * (alpha / rank)`. Merge when: 1) You want zero-overhead inference (no adapter loading). 2) The adapter is finalized and won't be swapped. 3) You need to serve the model on platforms that don't support PEFT. Do not merge when: 1) You need to swap adapters at runtime (multi-tenant serving). 2) You plan to continue training the adapter. 3) You want to keep the base model pristine for other fine-tunes. After merging, the model behaves identically to a full fine-tuned model but you lose the ability to modify or remove the adapter.

```python
# Merge LoRA adapter into base model
merged_model = model.merge_and_unload()
merged_model.save_pretrained("merged_model/")
# Now serves as a standalone model without PEFT dependency
```

## Q37: How do you handle multi-task fine-tuning?
**A**: Multi-task fine-tuning trains a single model on multiple tasks simultaneously. Benefits: shared representations improve generalization, one model serves multiple use cases (reduced deployment complexity), and negative transfer is rare if tasks are related. Approach: 1) Format all tasks with a task prefix in the system prompt ("[CLASSIFY]", "[SUMMARIZE]"). 2) Mix training data from all tasks, potentially with task-specific sampling ratios. 3) Use a unified loss function (cross-entropy for all tasks). 4) Evaluate per-task metrics separately. Challenges: task imbalance (one task dominates training), conflicting objectives, and difficulty balancing data across tasks. Start with single-task fine-tuning, then combine if the model needs to serve multiple purposes.

## Q38: What is the difference between full fine-tuning and distillation for model compression?
**A**: Full fine-tuning updates all model parameters on task data — produces a model of the same size with task-specific knowledge. Distillation trains a smaller student model to mimic a larger teacher — produces a smaller, faster model. Fine-tuning gives better quality but same model size. Distillation gives a smaller model but may lose some capability. Combine them: fine-tune the teacher for task quality, then distill to a smaller student for deployment. DistilBERT (66M) distills BERT (110M) at 97% performance; GPT-4 distillation into smaller models is common in production.

## Q39: What data quality issues cause fine-tuning to fail?
**A**: Common data quality problems: 1) Noisy labels — incorrect outputs teach the model wrong patterns. 2) Format inconsistency — mixed chat templates confuse the model. 3) Class imbalance — the model overfits to the majority class. 4) Duplicates — repeated examples bias training. 5) Too short/too long examples — outliers skew the loss. 6) Inconsistent system prompts — the model gets conflicting behavioral signals. 7) Low diversity — the model memorizes rather than generalizes. Fix: deduplicate, balance classes, standardize formatting, filter low-quality examples, and validate a sample manually. Quality matters exponentially more than quantity — 500 curated examples beat 50K scraped ones.

## Q40: How do you serve multiple fine-tuned adapters from a single base model?
**A**: Multi-tenant serving keeps one copy of the base model in GPU memory and loads LoRA adapters on demand. Implementation: 1) Store adapters separately (HuggingFace Hub, S3). 2) At inference, load the base model once, then load the requested adapter as a small delta. 3) Swap adapters between requests (adds ~100ms overhead for loading adapter weights). 4) Libraries: PEFT, vLLM with LoRA support, S-LoRA (concurrent multi-adapter serving). Benefits: 10-100x less memory than serving separate full models. Tradeoff: adapter swap latency and GPU memory for the base model. S-LoRA enables concurrent serving of hundreds of adapters on a single GPU.

```python
from peft import PeftModel
base_model = AutoModelForCausalLM.from_pretrained("meta-llama/Llama-3-8B")
# Load different adapters for different tenants
adapter_a = PeftModel.from_pretrained(base_model, "adapter_tenant_a")
adapter_b = PeftModel.from_pretrained(base_model, "adapter_tenant_b")
```

## Q41: What is continual learning and how does it relate to fine-tuning?
**A**: Continual learning (lifelong learning) updates a model sequentially on new tasks without forgetting old ones. In fine-tuning terms: you fine-tune on task A, then task B, then task C — but after task C, the model should still perform well on tasks A and B. Without mitigation, catastrophic forgetting makes each new fine-tune erase previous learning. Strategies: 1) Elastic Weight Consolidation (EWC) — penalize changes to weights important for previous tasks. 2) Replay buffers — keep examples from old tasks in training. 3) Progressive networks — add new capacity for each task. 4) LoRA — base weights are frozen, so old knowledge is preserved. 5) Pack all tasks into a single fine-tune with mixed data.

## Q42: How do you evaluate whether fine-tuning actually improved the model?
**A**: Evaluation framework: 1) Baseline — measure the base model's performance on your task with prompting only. 2) Post-fine-tune — measure the same metrics on the same test set. 3) Regression — measure on general benchmarks (MMLU, HellaSwag) to check for capability loss. 4) A/B test — compare fine-tuned vs base model in production. 5) Human eval — side-by-side comparison on a sample of real queries. Statistical significance: use paired tests (McNemar for classification, paired bootstrap for generation). The fine-tuned model must beat the baseline on your task AND not degrade significantly on general capabilities. If prompting-only with a good model achieves 90% and fine-tuning achieves 92%, the 2% gain may not justify the infrastructure cost.

## Q43: What is the difference between pre-training, continuous pre-training, and fine-tuning?
**A**: Pre-training: train a model from scratch on massive text corpora (trillions of tokens) using next-token prediction — extremely expensive (weeks on thousands of GPUs), rarely done by app teams. Continuous pre-training (domain adaptation): continue pre-training an existing model on a domain-specific corpus (medical papers, legal docs) to improve domain token understanding — moderate cost, improves base knowledge before task-specific fine-tuning. Fine-tuning: train on labeled task data to teach the model a specific behavior/format — cheapest, most common. The escalation ladder: use an existing foundation model, optionally domain-pretrain (continuous pre-train) if the domain is unique, then fine-tune/SFT for the task. Most teams skip continuous pre-training unless the domain has specialized vocabulary the model doesn't know.

## Q44: How do you formulate the fine-tuning loss for generation tasks?
**A**: For autoregressive generation, use next-token cross-entropy with masking: compute loss only on the output (response/assistant) tokens, not the input (prompt) tokens. This teaches the model to generate the answer, not repeat the prompt. Implementation: set labels to -100 for all prompt token positions (PyTorch ignores -100 in cross-entropy). For classification, use standard cross-entropy on the class logits. For structured output, combine cross-entropy with format validation. The correct loss masking is essential — uninformative wrapper/compliance tokens should be excluded so the model focuses on learning meaningful response patterns.

```python
import torch
import torch.nn.functional as F

def masked_cross_entropy(logits, input_ids, answer_start):
    labels = input_ids.clone()
    labels[:, :answer_start] = -100  # ignore prompt tokens
    loss = F.cross_entropy(
        logits.view(-1, logits.size(-1)),
        labels.view(-1),
        ignore_index=-100
    )
    return loss

# In training loop
for batch in dataloader:
    outputs = model(**batch)
    loss = masked_cross_entropy(outputs.logits, batch.input_ids, batch.answer_start)
    loss.backward()
    optimizer.step()
```

## Q45: How do you scale fine-tuning from a few GPUs to a cluster?
**A**: Scaling strategies: 1) DDP (Distributed Data Parallel) — replicate the model on each GPU, split the batch, sync gradients. Good for models that fit on one GPU. 2) ZeRO (DeepSpeed) — shard optimizer states (stage 1), gradients (stage 2), and parameters (stage 3) across GPUs. Enables training large models on many GPUs with less memory per GPU. 3) Tensor parallelism (Megatron) — split each layer's tensors across GPUs. 4) Pipeline parallelism — split layers across GPUs in sequence. 5) Gradient accumulation + DDP — simulate large batch. For LoRA, one GPU often suffices; full fine-tuning of 7B+ uses ZeRO or tensor parallelism. Start with DDP + gradient accumulation, escalate to ZeRO-3 for larger models. Measure throughput (tokens/sec) and scaling efficiency (linear speedup vs number of GPUs).

## Q46: What is the difference between a LoRA adapter and a full fine-tuned checkpoint?
**A**: A LoRA adapter is a small set of delta matrices that modify a frozen base model — typically 0.1-1% of the base model's size (few MB vs multiple GB). It is loaded on top of the base model at inference and can be swapped, removed, or combined with other adapters. A full fine-tuned checkpoint is a complete copy of the model with all weights updated — a standalone model that doesn't need the base. Tradeoffs: adapters are lightweight, fast to train, and support multi-tenant serving; checkpoints are larger, take longer to train, and cost more, but may capture more task-specific nuance. Rule: start with LoRA (fast, cheap); only resort to full fine-tuning if LoRA quality is insufficient.

## Q47: How do you handle model parallelism for fine-tuning models too large for one GPU?
**A**: When a model exceeds GPU memory, split it across GPUs: 1) Tensor parallelism — split layer tensors across GPUs (Megatron-LM), each GPU holds a slice, communicates during forward/backward. 2) Pipeline parallelism — split layers across GPUs in sequence, each GPU runs a contiguous layer block. 3) Hybrid — combine tensor + pipeline + data parallelism (Megatron-DeepSpeed). 4) CPU offload — keep some parameters on CPU, load to GPU as needed (slow, for extreme cases). 5) Model sharding (ZeRO-3) — shard parameters/optimizer/gradients across GPUs, gather when needed. For fine-tuning with LoRA/QLoRA, you can often avoid parallelism entirely by quantizing the base model. Choose parallelism only when the model still doesn't fit with quantization and adapters.

## Q48: What is the difference between supervised fine-tuning (SFT) and preference optimization (DPO)?
**A**: SFT trains on (instruction, desired_response) pairs with cross-entropy loss — it teaches the model the structure and style of the desired outputs but does not rank or compare responses. DPO/RLHF uses preference data (chosen vs rejected responses) to optimize the model toward responses humans prefer — it teaches the model what makes one response better than another (usefulness, tone, safety). The standard pipeline: SFT first (teach format and behavior), then DPO/RLHF (align preferences). SFT is simpler and sufficient for most task-specific fine-tunes (format, style). DPO/RLHF matters when subjective quality matters (helpfulness, harmlessness) or when you need the model to prefer certain response quality over others. Always SFT before DPO — DPO on a model without SFT is ineffective because the model lacks the base behavior.

## Q49: How do you ensure a fine-tuned model does not degrade on general capabilities?
**A**: Catastrophic forgetting can reduce the model's general knowledge and reasoning when fine-tuned on narrow data. Prevention: 1) Use LoRA — the base weights are frozen, preserving general capabilities. 2) Mix general data — include a percentage of general instruction data in the fine-tuning dataset (e.g., 10-20%). 3) Low learning rates — reduce the risk of overwriting. 4) Fewer epochs — stop early to limit the magnitude of weight changes. 5) Regularization — weight decay, dropout. 6) Measure — run general benchmarks (MMLU, HellaSwag) before and after fine-tuning; a meaningful drop signals forgetting. 7) Knowledge distillation from the base model. Monitoring for capability loss is as important as measuring task improvement.

## Q50: How do you construct a high-quality fine-tuning dataset?
**A**: Dataset quality drives fine-tuning success more than anything else. Steps: 1) Start with real user queries or domain examples, not synthetic-only. 2) Write ground-truth answers — correct, consistent, in the desired tone/format. 3) Deduplicate and balance — avoid repeating the same style thousands of times. 4) Include diverse edge cases — hard questions, out-of-scope requests that should be refused, and formatting variations. 5) Add a mix of general instruction data (10-20%) to prevent catastrophic forgetting. 6) Validate — have a second person (or automated checks) review for factual errors and leaks. 7) Split into train/validation/test and check for leakage (same example in multiple splits). Quantity: hundreds to a few thousand high-quality examples often beat tens of thousands of noisy ones.

## Q51: How do you prevent the model from "parroting" or memorizing the training data?
**A**: Preventing overfitting/memorization in fine-tuning: 1) Early stopping — halt training when validation loss stops improving or starts rising. 2) Low learning rate — smaller updates reduce overfitting. 3) Regularization — weight decay, dropout (reduces memorization). 4) Augment or vary the task format so the model learns the pattern, not the exact string. 5) Hold out a validation set and check generalization, not just train recall. 6) Use LoRA — far fewer trainable parameters means less capacity to memorize. 7) Mix in general/non-task data so the model doesn't over-index on the task corpus. 8) Test on unseen paraphrases of the same intent to confirm it generalized the behavior, not the literal text. Memorization shows up as perfect train accuracy with poor validation generalization.

## Q52: How do you choose the base model to fine-tune?
**A**: Choose the base model by: 1) Task fit — reasoning-heavy tasks benefit from a bigger/stronger base; format-heavy tasks may not need it. 2) Size vs resource — 7B/8B models are fine-tunable on a single GPU; 70B+ needs a cluster. Choose the smallest model that meets the quality bar to save cost/latency. 3) License — commercial-safety (e.g., Llama community license, Mistral Apache) matters for production. 4) Language/domain support — does the base already know your domain's vocabulary and languages? 5) Community/ecosystem — well-supported models have more tools, adapters, and error troubleshooting. 6) Evaluate the base on your task with prompting FIRST — if prompting already gets 90%, fine-tuning may add little. Then LoRA the promising candidate and A/B against the base. Don't assume bigger is better; validate empirically.

## Q53: What is RLHF and how does it differ from plain supervised fine-tuning?
**A**: RLHF (Reinforcement Learning from Human Feedback) aligns a model to human preferences. The pipeline: 1) SFT — teach base behavior on instruction-answer pairs. 2) Reward model — train a separate model to score responses given human preference comparisons (which response humans prefer). 3) RL (PPO) — optimize the policy (the model) to maximize the reward-model score while staying close to the SFT policy via a KL penalty. Compared to plain SFT: SFT only imitates demonstrated responses (there's no notion of better/worse); RLHF explicitly optimizes for the response humans prefer, capturing subjective qualities like helpfulness, tone, and harmlessness. RLHF improves subjective quality but is complex, unstable, and expensive. DPO simplifies this by deriving the preference objective directly from the data without a separate RL loop.

## Q54: How do you decide between prompting, RAG, fine-tuning, and RLHF for a use case?
**A**: Escalation decision framework: 1) Prompting — start here. Free, fast. Enough for many tasks if the model is capable. 2) RAG — add retrieval when the answer depends on your private or changing knowledge; keeps the model current without training. 3) Fine-tuning (SFT) — add when you need consistent behavior, style, or format the model won't reliably follow from a prompt, or when you need to compress repeated instructions to cut cost. 4) RLHF/DPO — add when subjective quality (which response is better) matters and ranking behavior is needed. In practice: try prompting, add RAG for knowledge, fine-tune for behavior/format, and DPO for preference alignment. Each layer adds cost and complexity — add the minimum that meets your quality, cost, and latency targets.

---

## Practice Problems and Worked Examples

**Problem 1: You must make a 7B model answer in strict JSON every time.** Design the solution. Worked answer: combine structure and training — 1) start with a strong system prompt + few-shot JSON examples (free, try first); 2) if the model still returns prose, fine-tune with LoRA on a dataset of (instruction, valid-JSON-response) pairs, 1-5k examples covering the fields you need; 3) mask loss to response tokens so the model learns JSON output; 4) add constrained decoding / output-format enforcement at inference as a safety net; 5) evaluate format compliance (valid JSON rate) on a held-out set and gate on it. The layered answer (prompt -> LoRA -> constrained decode) shows escalation thinking.

**Problem 2: Fine-tuning made the model fluent but factually wrong. Fix it.** Worked answer: cause — the SFT dataset contains errors or the model learned patterns without grounding; fine-tuning teaches behavior not facts, so it reproduces whatever was in the data. Fixes: 1) clean/validate the dataset (facts, consistency, no contradictions); 2) if knowledge is the issue, switch to RAG instead of fine-tuning; 3) add fact-verification and abstention instructions in SFT data; 4) use DPO/RLHF with preference pairs that prefer grounded, factual answers; 5) keep general data mixed in to avoid overfitting to a narrow wrong distribution; 6) evaluate factual accuracy separately from fluency, so regressions are visible. Key teaching: fine-tuning is not a knowledge-injection tool — RAG is.

**Problem 3: You can only use one GPU (16GB) to fine-tune a 7B model.** Plan it. Worked answer: use QLoRA — quantize the base model to 4-bit (bitsandbytes NF4), freeze it, train LoRA adapters on top. Fit even 16GB comfortably: 4-bit base (~4-5GB) + LoRA adapters + optimizer state (LoRA params are tiny). Use gradient accumulation to reach a reasonable batch size, low learning rate (1e-4 to 2e-4 typical for LoRA), and a scheduler with warmup. Save the LoRA adapter (a few MB) and merge at inference. This is the standard single-GPU fine-tuning path in nearly every production small-model team.

**Problem 4: After fine-tuning, the model lost its general chat ability. Recover it.** Worked answer: this is catastrophic forgetting. Recover/avoid: 1) mix 10-20% general instruction/chat data into the fine-tuning corpus; 2) use LoRA (frozen base preserves general knowledge); 3) lower learning rate and fewer epochs; 4) early-stop on a general benchmark (MMLU, chat-quality eval) in addition to task metrics; 5) evaluate general capabilities before/after on a held-out general set and gate on regression; 6) if already regressed, re-fine-tune with mixed data or restore the base and apply a smaller delta. The fix is usually data mix + LoRA + monitoring, not retraining from scratch.

**Problem 5: A powerful model answers your task well with prompting. Do you still fine-tune?** Worked answer: probably not — if prompting already meets your quality, cost, and latency targets, excessive fine-tuning adds infra cost, maintenance, and regression risk. Reconsider fine-tuning only when: 1) you need a specific format/behavior the model won't follow reliably; 2) you need lower cost/latency with a smaller model that only reaches quality after fine-tuning; 3) you need on-prem/offline deployment (no external API); 4) you want to compress a long instruction set into the weights. Otherwise, keep prompting (+RAG for knowledge). This "don't fine-tune unless it earns its keep" framing is exactly what interviewers reward.

**Checklist for any fine-tuning answer:**
- [ ] Did you start from prompting/RAG and justify WHY fine-tuning is needed?
- [ ] Did you specify SFT vs RLHF/DPO depending on the goal (behavior vs preference)?
- [ ] Did you cover LoRA/QLoRA and when full FT is worth it?
- [ ] Did you address dataset quality, loss masking, and hyperparameters?
- [ ] Did you guard against catastrophic forgetting and evaluate general capability?
- [ ] Did you measure the fine-tune against a baseline before shipping?

---

## Chapter Quiz (5 MCQ)

**Q1**: What is the primary advantage of LoRA over full fine-tuning?

- A) Higher accuracy on all benchmarks
- B) Trains only a small fraction of parameters, reducing memory by ~90%
- C) Does not require a GPU
- D) Eliminates the need for training data

**Answer: B**

**Q2**: What does QLoRA add on top of LoRA?

- A) Multi-GPU support
- B) 4-bit quantization of the base model to reduce memory further
- C) Automatic hyperparameter tuning
- D) Built-in evaluation pipeline

**Answer: B**

**Q3**: What is catastrophic forgetting?

- A) The model runs out of memory during training
- B) The model loses previously learned capabilities when fine-tuned on new data
- C) The model generates hallucinated outputs
- D) The model's inference speed decreases after fine-tuning

**Answer: B**

**Q4**: In RLHF, what prevents the model from gaming the reward model?

- A) Learning rate scheduling
- B) The KL divergence penalty that keeps the model close to the original
- C) Batch size limits
- D) Gradient clipping

**Answer: B**

**Q5**: When should you prefer RAG over fine-tuning?

- A) When you need the model to learn a new output format
- B) When facts change frequently and need to stay current
- C) When you want to change the model's speaking style
- D) When the task requires domain-specific tokenization

**Answer: B**

**Q6**: What is the recommended LoRA rank range for most production fine-tuning tasks?

- A) 1-4
- B) 16-64
- C) 128-256
- D) 512-1024

**Answer: B**

**Q7**: Why should you mask user tokens when computing the fine-tuning loss?

- A) To reduce memory usage
- B) To teach the model to generate responses rather than repeat the prompt
- C) To speed up training
- D) To prevent overfitting

**Answer: B**

**Q8**: What is the typical learning rate for LoRA fine-tuning compared to full fine-tuning?

- A) 10-100x lower
- B) About the same
- C) 10-100x higher
- D) LoRA does not need a learning rate

**Answer: C**

**Q9**: What does gradient accumulation achieve?

- A) Faster training
- B) Simulates a larger batch size without extra GPU memory
- C) Prevents overfitting
- D) Reduces model size

**Answer: B**

**Q10**: When combining fine-tuning with RAG, what does each component contribute?

- A) Fine-tuning provides knowledge; RAG provides formatting
- B) Fine-tuning provides behavior/format; RAG provides current factual knowledge
- C) Both provide the same thing redundantly
- D) RAG provides training data for fine-tuning

**Answer: B**

---

## Summary and Key Takeaways

**The decision ladder to memorize**: Prompting -> RAG (for knowledge) -> SFT (for behavior/format) -> RLHF/DPO (for preference). Add the minimum layer that meets your quality, cost, and latency targets.

**Core techniques**:
- LoRA — freeze base weights, train small low-rank adapters (0.1-1% of parameters). Fast, cheap, swappable, multi-tenant. Default choice.
- QLoRA — quantize the base (4-bit) + LoRA, enabling fine-tuning on a single consumer GPU.
- SFT — supervised fine-tuning on (instruction, response) pairs with masked next-token cross-entropy.
- DPO/RLHF — align to human preferences using chosen-vs-rejected data.
- Full FT — unfreeze everything; most capacity, most cost. Only when LoRA quality is insufficient.

**Critical details**:
- Always SFT before DPO/RLHF.
- Mask the loss to response tokens only (ignore prompt with -100 labels).
- Mix in 10-20% general data to prevent catastrophic forgetting; monitor general benchmarks.
- Dataset quality > dataset size; a few thousand clean examples beat noisy tens of thousands.
- Hyperparameters: low learning rate, few epochs, early stopping, weight decay.
- Evaluate: baseline (prompting) -> post-fine-tune -> general benchmarks -> A/B in production.

**Interview one-liners to reuse**:
- "LoRA trains low-rank adapters on a frozen base — a fraction of the memory and cost."
- "Fine-tuning teaches behavior/format; RAG provides knowledge; you often need both."
- "Catastrophic forgetting is mitigated by LoRA, low LR, fewer epochs, and mixed data."
- "SFT imitates responses; RLHF/DPO optimizes which response humans prefer."
- "Prompt first, add RAG for knowledge, fine-tune for consistent behavior, align for preference."

**Why it matters for AI engineering**: adapting a foundation model to your domain is a routine production task. Knowing when and how to fine-tune — and when NOT to (RAG or prompting is better) — is exactly what interviewers probe.

---

## Quick Reference Cheat Sheet

**Decision ladder (memorize)**:
Prompting -> RAG (knowledge) -> SFT/LoRA (behavior/format) -> DPO/RLHF (preference).
Start with prompting + RAG; fine-tune only when behavior/format/cost demands it; align last.

**Technique choice**:
- LoRA: frozen base + small adapters (r 8-64, alpha ~2*r). Default. Tiny, cheap, swappable, multi-tenant.
- QLoRA: 4-bit base + LoRA — fits 7B on one consumer GPU. Most common practical choice.
- Full FT: unfreeze all. Max capacity, 10-100x cost. Only when LoRA quality is insufficient.
- SFT: (instruction, response) pairs, masked cross-entropy over the response only.
- DPO/RLHF: chosen-vs-rejected pairs; requires SFT first; optimizes preference, not just imitation.

**Training recipe basics**:
- Dataset: hundreds-thousands of CLEAN, consistent, deduplicated examples; mix 10-20% general to avoid forgetting; split train/valid/test without leakage.
- Loss masking: labels = -100 on prompt tokens (PyTorch ignore_index).
- LR: low (LoRA 1e-4 to 2e-4); schedule warmup + cosine decay; watch train vs valid loss and early-stop.
- Prevent forgetting: LoRA + low LR + few epochs + general data mix + general-benchmark monitoring.

**When NOT to fine-tune**:
- Knowledge changes often -> RAG.
- Zero/few-shot prompting already meets the bar -> don't.
- Need citations/abstention -> RAG + prompt contract, not weights.
- Only subjective ranking matters -> DPO after SFT.

**Evaluation**:
- Eval the base with prompting FIRST (baseline), then the fine-tune, on the same test set.
- Task metrics (accuracy/F1/format compliance) AND general-capability regression (MMLU-type) AND A/B in production.
- Measure cost + latency, not just quality — a fine-tuned 7B beating a 70B on $/task is a win.

**Interview one-liners to reuse**:
- "Fine-tuning teaches behavior/format; RAG supplies knowledge — they solve different problems."
- "LoRA matches full fine-tuning within a point on most tasks at a fraction of the cost."
- "QLoRA puts a 7B LoRA run on one 16GB GPU."
- "Loss is masked to the response tokens — you teach the answer, not the prompt."
- "A few thousand clean examples beat tens of thousands of noisy ones."
- "Catastrophic forgetting is managed with LoRA, low LR, and mixed data — and measured, not assumed."
- "Align last: SFT first, then DPO/RLHF for preference."

---

## Next

- [15-eval/interview/qa.md](../../15-eval/interview/qa.md) — Evaluating fine-tuned models
- [13-agents/interview/qa.md](../../13-agents/interview/qa.md) — Agents that use fine-tuned models
- [16-mlops/interview/qa.md](../../16-mlops/interview/qa.md) — MLOps for fine-tuning pipelines
- [12-rag/interview/qa.md](../../12-rag/interview/qa.md) — RAG as an alternative/complement to fine-tuning
- [17-security/interview/qa.md](../../17-security/interview/qa.md) — Security implications of fine-tuning
