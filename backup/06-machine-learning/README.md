# 06 — Machine Learning

---

## What's Here?

```
01-supervised.md           ← Linear/Logistic Regression
02-unsupervised.md         ← K-Means, PCA
03-classification.md       ← Trees, XGBoost
04-pipelines.md            ← ML Pipelines
05-model-persistence.md    ← Save/Load Models
```

---

## How to Use

1. Start with `01-supervised.md`
2. Read theory
3. Run code
4. Go to `07-deep-learning/` when done

---

## Runnable Code

`code/neuron_from_scratch.py` - build a neuron, watch one neuron fail on XOR,
then add a hidden layer and train it with hand-written backpropagation.
Includes a numerical gradient check that proves the derivatives are correct.

`code/autograd_from_scratch.py` - the same network, but the gradients are no
longer written by hand: a small reverse-mode autodiff engine records the forward
pass and replays the chain rule. Verified against PyTorch on identical weights.

```bash
python "06-machine-learning/code/neuron_from_scratch.py"
python "06-machine-learning/code/autograd_from_scratch.py"
```
