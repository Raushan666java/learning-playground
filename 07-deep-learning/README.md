# 07 — Deep Learning

---

## What's Here?

```
01-pytorch-basics.md    <- PyTorch
02-day08-pytorch.md     <- Detailed lesson
code/gpt_from_scratch.py <- A complete GPT: attention, blocks, training, sampling
```

---

## How to Use

1. Start with `01-pytorch-basics.md`
2. Run code
3. Go to `08-genai-llm/` when done

---

## Runnable Code

`code/gpt_from_scratch.py` - a full GPT written without `nn.Transformer`:
character tokenizer, causal multi-head attention, pre-norm blocks, residual
stream, weight tying, AdamW training and temperature/top-k sampling. It trains
on this repo's own Python files, so you can judge the result directly: the
output either looks like Python or it does not.

It also checks the causal mask by editing the last token and asserting earlier
logits do not move - the bug that silently makes every training number
meaningless.

```bash
python "07-deep-learning/code/gpt_from_scratch.py"
python "07-deep-learning/code/gpt_from_scratch.py" --steps 3000
```
