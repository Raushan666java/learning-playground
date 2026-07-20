# Fine-Tuning & PEFT — Interview Q&A

## Q1: When should you fine-tune a model vs using RAG or prompting?
**A**: Fine-tune when you need the model to learn a specific format, style, or domain knowledge that prompting can't achieve (e.g., custom code generation). Use prompting/RAG for factual knowledge that changes frequently, since fine-tuning is expensive and doesn't guarantee fact accuracy.

## Q2: What is LoRA and how does it work?
**A**: Low-Rank Adaptation (LoRA) freezes the pre-trained weights and injects trainable rank-decomposition matrices (`B * A`) into attention layers. The rank `r` (typically 8–64) is much smaller than the hidden dimension, so only ~0.1–1% of parameters are trained, drastically reducing memory.

## Q3: How does QLoRA differ from LoRA?
**A**: QLoRA combines 4-bit NormalFloat quantization of the base model with LoRA adapters. It quantizes the frozen weights to 4 bits (NF4) using double quantization, making it possible to fine-tune 65B+ models on a single consumer GPU while maintaining full LoRA performance.

## Q4: What is DPO and how is it different from RLHF?
**A**: Direct Preference Optimization (DPO) directly optimizes the model using preference pairs (chosen vs. rejected responses) without training a separate reward model or performing PPO. It treats preference optimization as a classification problem, simplifying the RLHF pipeline while matching its quality.

## Q5: What hyperparameters matter most for fine-tuning?
**A**: Learning rate (typically 1e-5 to 5e-5 for full FT, 1e-4 to 5e-4 for LoRA), batch size (limited by GPU memory), number of epochs (1–3 for most tasks, watch for overfitting), and LoRA rank/alpha (higher rank = more capacity, but more memory).

## Q6: How do you choose the right LoRA rank?
**A**: Rank `r` controls the expressiveness of the adapter—lower rank (r=8) works for simple tasks or small datasets, higher rank (r=64) for complex tasks or diverse data. Start with r=16 as a default; increasing rank beyond 64 rarely helps and wastes memory.

## Q7: What is catastrophic forgetting and how do you prevent it?
**A**: Catastrophic forgetting occurs when fine-tuning on new data causes the model to lose previously learned capabilities. Mitigations include using LoRA (preserves base weights), mixing in some original training data (replay), and using ELM or knowledge distillation.

## Q8: How do you evaluate a fine-tuned model?
**A**: Use task-specific benchmarks (accuracy, BLEU, F1) on a held-out test set. Compare against the base model and baseline approaches. For language quality, use perplexity, human evaluation, or LLM-as-judge with side-by-side comparisons of outputs.

## Q9: What is the difference between full fine-tuning and PEFT?
**A**: Full fine-tuning updates all parameters, requiring multi-GPU setups for large models and producing a full copy per task. PEFT (LoRA, QLoRA, Adapters) updates only a tiny fraction of parameters, producing small adapter files (few MB) that can be swapped at inference without duplicating the base model.

## Q10: Can you combine fine-tuning with RAG?
**A**: Yes—fine-tune for output style and format (e.g., concise technical answers), then use RAG for factual retrieval. This gives you the best of both: the model learns the tone and structure during training, while facts stay current and verifiable through the retrieval pipeline.
