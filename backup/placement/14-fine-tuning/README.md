# 14 — Fine-Tuning & PEFT (8 chapters)

## Methods

| Method | VRAM | Speed | Quality |
|--------|------|-------|---------|
| Full Fine-Tuning | 80GB+ | Slow | Best |
| LoRA | 24GB | Fast | Near-full |
| QLoRA | 8GB | Fastest | Good |

## Practice

```python
practice/lora-finetune.py     # LoRA fine-tuning with PEFT
practice/qlora-finetune.py    # QLoRA with 4-bit
practice/dpo-training.py      # Preference tuning
practice/eval-finetune.py     # Compare base vs fine-tuned
```

## LoRA Pattern

```python
from peft import LoraConfig, get_peft_model

config = LoraConfig(
    r=16, lora_alpha=32, target_modules=["q_proj", "v_proj"]
)
model = get_peft_model(base_model, config)
model.print_trainable_parameters()  # ~0.1% of params
```
