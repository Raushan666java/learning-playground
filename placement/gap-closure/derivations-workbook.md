# Derivations Workbook — Write From Memory

> Rule: cover the answer, derive on paper, THEN compare. If you can't produce it in one take,
> mark it and repeat in 3 days. "Recognizing" an answer in a Q&A file is not knowing it.
> Interviews probe depth: these 25 are the ones actually asked in MLE/AI-engineer loops.

---

## Level 1 — ML Core (days 1-7)

### D1. Linear regression closed-form solution
**Prompt:** Derive w\* = argmin ||Xw - y||².
**Answer:**
L(w) = (Xw - y)ᵀ(Xw - y) = wᵀXᵀXw - 2wᵀXᵀy + yᵀy
∇L = 2XᵀXw - 2Xᵀy = 0  ⟹  XᵀXw = Xᵀy  ⟹  w\* = (XᵀX)⁻¹Xᵀy
The normal equations. Cost: XᵀX is d×d — O(nd²) to build, O(d³) to invert.
**Tip:** Ask "what if XᵀX is singular?" → add ridge term: w = (XᵀX + λI)⁻¹Xᵀy. That single move answers regularization + conditioning in one breath.

### D2. Gradient descent update from first principles
**Prompt:** Show why we move opposite the gradient, with learning rate.
**Answer:**
First-order Taylor: f(w + Δw) ≈ f(w) + ∇f(w)·Δw. To decrease f pick Δw = -η∇f(w):
f(w - η∇f) ≈ f(w) - η‖∇f‖² < f(w) for η > 0.
Update: w ← w - η∇f(w). Batch (all data), SGD (one sample, noisy), mini-batch (trade-off).
**Tip:** Connect to SGD noise being useful for escaping saddle points; momentum v ← βv + ∇f, w ← w - ηv.

### D3. Logistic regression — why log loss?
**Prompt:** Derive the likelihood and the gradient of BCE.
**Answer:**
p(y=1|x) = σ(wᵀx) = 1/(1+e^(-wᵀx)). Likelihood for N iid samples:
L = ∏ σ(wᵀxᵢ)^yᵢ (1-σ(wᵀxᵢ))^(1-yᵢ)
Negative log-likelihood: J = -Σ [yᵢ log σᵢ + (1-yᵢ) log(1-σᵢ)]  (BCE)
Key derivative: ∂σ/∂z = σ(1-σ).
∂J/∂w = Σ (σᵢ - yᵢ) xᵢ  →  gradient is (prediction - label) × feature.
**Tip:** This "error × feature" pattern repeats in every neural net — say it out loud: the gradient of any
cross-entropy layer is the prediction error propagated backward.

### D4. Softmax + cross-entropy backprop (the single most asked derivation)
**Prompt:** Given logits z (K classes), softmax pᵢ = e^zᵢ/Σe^zⱼ, loss L = -log p_true. Compute ∂L/∂z.
**Answer:**
For the true class k: ∂L/∂pₖ = -1/pₖ.
Softmax Jacobian: ∂pᵢ/∂zⱼ = pᵢ(δᵢⱼ - pⱼ).
Chain rule: ∂L/∂zⱼ = Σᵢ ∂L/∂pᵢ · pᵢ(δᵢⱼ - pⱼ)
= (-1/pₖ)·pₖ(δₖⱼ - pⱼ) = -(δₖⱼ - pⱼ) = pⱼ - δₖⱼ
So ∂L/∂z = p - one_hot(y). Beautiful — the same "error = softmax output - label" form.
**Tip:** This is why mixed-precision/stable softmax subtracts max: e^(zᵢ - max z) avoids overflow. Mention it unprompted.

### D5. Bias-variance decomposition
**Prompt:** Show E[(y - f̂)²] = (bias)² + variance + irreducible error.
**Answer:**
Let f\* = E[y|x], f̂ the fitted model (depends on the training set).
E[(f̂ - y)²] = E[(f̂ - E[f̂] + E[f̂] - f\* + f\* - y)²]
Cross terms vanish: = Var(f̂) + (Bias f̂)² + σ² (irreducible noise).
- Bias = E[f̂] - f\* : error from model being too simple (underfit).
- Variance = Var(f̂) : error from sensitivity to training data (overfit).
- Trade-off controlled by model capacity / regularization strength.
**Tip:** Draw the two-panel "bullseye" (darts) figure on the whiteboard from memory.

### D6. Why L1 gives sparse weights (subgradient argument)
**Prompt:** Explain geometrically/subgradiently why L1 induces zeros and L2 does not.
**Answer:**
L1 penalty: λ|w|. Its subgradient at 0 is [-λ, +λ]. If the data-gradient at w=0 is within
(-λ, λ), the optimal weight is exactly 0 → coordinate-wise thresholding, exact zeros.
L2 penalty: λw², gradient 2λw → weight shrinks but never exactly 0 (only asymptotically).
Ridge solution closed form: w = (XᵀX + λI)⁻¹Xᵀy.
**Tip:** Mention elastic net (α(L1) + (1-α)(L2)) and that L1 fails with correlated features (arbitrarily splits mass).

### D7. SVM — from margin to dual
**Prompt:** Derive the max-margin objective and state the dual's takeaway.
**Answer:**
Maximize margin 2/‖w‖ ⟺ minimize ½‖w‖² s.t. yᵢ(w·xᵢ + b) ≥ 1.
Lagrangian: L = ½‖w‖² - Σ αᵢ[yᵢ(w·xᵢ + b) - 1], αᵢ ≥ 0.
∂L/∂w = 0 ⟹ w = Σ αᵢ yᵢ xᵢ (w is a linear combo of support vectors — points with αᵢ > 0).
∂L/∂b = 0 ⟹ Σ αᵢ yᵢ = 0.
Dual: maximize Σ αᵢ - ½ ΣΣ αᵢαⱼ yᵢyⱼ xᵢ·xⱼ  — only inner products appear ⟹ kernel trick: replace xᵢ·xⱼ with K(xᵢ,xⱼ).
**Tip:** Soft-margin: add slack ξᵢ with cost C; C large → hard margin → overfit.

### D8. Decision tree — entropy / Gini / information gain
**Prompt:** Derive entropy, Gini, and the gain formula; when are they equal?
**Answer:**
Entropy H = -Σ pₖ log₂ pₖ (uncertainty, max at uniform).
Gini = 1 - Σ pₖ² (expected misclassification of a random sample under the empirical dist).
Information gain = H(parent) - Σ (n_v/n) H(child_v) — weighted children.
Max gain ⟺ max entropy drop. Gini and entropy behave similarly; Gini cheaper (no logs).
**Tip:** ID3=entropy gain, CART=Gini. Note gain ratio fixes gain's bias toward many-valued features.

### D9. K-means objective and why EM-style iteration works
**Prompt:** Write the K-means objective; explain assignment/update and convergence.
**Answer:**
J = Σᵢ min_k ‖xᵢ - μₖ‖² — assign each point to nearest centroid, then recompute centroids as
means of their cluster: μₖ = (1/nₖ)Σ xᵢ. Each step monotonically decreases J; J bounded below
⟹ converges (to a local minimum — depends on init; use k-means++).
**Tip:** k-means minimizes total within-cluster variance; it's the hard-assignment limit of EM for a GMM
with equal spherical covariances (σ²I). Saying that elevates you instantly.

### D10. PCA as eigendecomposition
**Prompt:** Derive the first principal component.
**Answer:**
Center data (zero mean). Maximize variance of projection: max ‖Xw‖² s.t. ‖w‖=1.
L = wᵀXᵀXw - λ(wᵀw - 1)  ⟹  ∂L/∂w = 2XᵀXw - 2λw = 0  ⟹  XᵀXw = λw
⟹ w is the top eigenvector of covariance XᵀX/n. λ = variance explained.
SVD shortcut: X = UΣVᵀ; principal components are columns of V (right singular vectors), variance = σ²/n.
**Tip:** Mention explained-variance elbow, whitening, and that PCA assumes linearity — vs t-SNE/UMAP for manifolds.

---

## Level 2 — Deep Learning (days 8-14)

### D11. Backprop through a 2-layer MLP (full math)
**Prompt:** Given x → h = σ(W₁x + b₁) → ŷ = W₂h + b₂, loss L = ½(ŷ - y)². Compute all gradients.
**Answer:**
Let e = ŷ - y. δ₂ = ∂L/∂z₂ = e (z₂ = W₂h + b₂, ∂L/∂z₂ = ŷ - y).
∂L/∂W₂ = δ₂ hᵀ; ∂L/∂b₂ = δ₂; ∂L/∂h = W₂ᵀ δ₂.
δ₁ = ∂L/∂z₁ = (W₂ᵀ δ₂) ⊙ σ'(z₁),  σ' = σ(1-σ) for sigmoid.
∂L/∂W₁ = δ₁ xᵀ; ∂L/∂b₁ = δ₁.
Chain: error flows back as matrix multiply then elementwise derivative of the activation.
**Tip:** Write it as computational graph; label "forward pass caches z₁, h, z₂" — caching is why memory scales with depth.

### D12. Why ReLU + why vanishing/exploding gradients
**Prompt:** Derive ReLU derivative and explain the vanishing gradient problem.
**Answer:**
ReLU(z) = max(0, z), derivative = 1 if z > 0 else 0 (undefined at 0, convention 0).
Sigmoid σ'(z) = σ(z)(1-σ(z)) ≤ 0.25 — with depth L, gradients scale like (0.25)ᴸ·(‖W‖)ᴸ → vanish.
ReLU keeps derivative 1 on the active path → no saturation, cheap, sparse.
Exploding side: product of weight norms > 1 → gradient clipping, careful init, batchnorm.
**Tip:** Leaky ReLU derivative 0.01 for dead neurons; GELU in transformers: x·Φ(x), smooth.

### D13. Weight initialization — Xavier (Glorot)
**Prompt:** Derive the Xavier bound Var(w) = 2/(n_in + n_out).
**Answer:**
For layer z = Σ wᵢxᵢ: Var(z) = n·Var(w)·Var(x) (iid, zero-mean). To keep Var(z) ≈ Var(x),
need Var(w) = 1/n_in. For symmetric backprop, same for n_out. Compromise:
Var(w) = 2/(n_in + n_out), i.e. uniform on [-√(6/(n_in+n_out)), +√(6/(n_in+n_out))].
He init (ReLU): Var(w) = 2/n_in — ReLU kills half the variance.
**Tip:** Always connect init choice to activation: Xavier↔tanh, He↔ReLU.

### D14. BatchNorm at train vs inference
**Prompt:** Write batchnorm forward, and what changes at test time.
**Answer:**
x̂ = (x - μ_B)/√(σ²_B + ε);  y = γx̂ + β.
- Train: μ_B, σ²_B from the CURRENT mini-batch; running stats updated (running_mean = (1-ρ)·running + ρ·μ_B).
- Inference: use stored running statistics — fixed, deterministic transform.
Gradient flows through the normalization (it's differentiable). Benefits: reduces internal covariate
shift, allows larger LR, regularizes (noise from batch stats).
**Tip:** Batch size 1 breaks it (variance undefined) → LayerNorm (normalize over features), used in transformers.

### D15. Dropout — the multiplication trick
**Prompt:** Explain dropout at train vs test and the scaling rule.
**Answer:**
Train: each neuron kept with prob p: h' = h·m/p (inverted dropout) so expected value is unchanged:
E[h'] = E[h]. Test: use full network (no mask) — no scaling needed if inverted dropout used.
Intuition: ensemble of 2ⁿ sub-networks; regularizes by preventing co-adaptation.
**Tip:** Mention MC-dropout at test = cheap uncertainty estimate (run forward K times, use variance).

### D16. Attention — Q, K, V math
**Prompt:** Derive scaled dot-product attention and WHY the √dₖ scaling.
**Answer:**
Q = XW_Q, K = XW_K, V = XW_V (d_model → d_k projections).
Attention(Q,K,V) = softmax(QKᵀ/√dₖ)V.
Scaling: QKᵀ entries have variance ~dₖ (sum of dₖ products of unit-variance entries).
Without scaling, for large dₖ softmax saturates → tiny gradients (softmax derivative ~p(1-p) → 0).
Divide by √dₖ ⟹ variance ~1 ⟹ softmax stays in the sensitive region.
Row interpretation: output row i = weighted sum of V rows; weights = similarity of query i to keys.
**Tip:** "Softmax over keys, weighted average of values" — that one sentence + the variance argument covers 80% of LLM interview follow-ups.

### D17. Multi-head attention + residual flow of one transformer block
**Prompt:** Write the full block math and explain why residuals + LayerNorm.
**Answer:**
MHSA(X) = Concat(head₁..head_h)W_O,  headᵢ = Attn(XW_Qᵢ, XW_Kᵢ, XW_Vᵢ)
Block: Z = LayerNorm(X + MHSA(X));  Y = LayerNorm(Z + FFN(Z))
FFN(z) = W₂·GELU(W₁z + b₁) + b₂, typically 4× d_model.
Residuals: gradient path is a sum → identity shortcut keeps gradient ~1 through depth (no vanishing).
Pre-LN vs post-LN: modern models put LayerNorm BEFORE the sublayer (pre-LN) — more stable training.
**Tip:** Count params: attention = 4·d² per head-group (Q,K,V,O); MLP = 8·d²; total ≈ 12·d² per layer for a 12-head model.

### D18. Positional encoding — why sine/cosine
**Prompt:** Write the sinusoidal PE and explain its two properties.
**Answer:**
PE(pos, 2i) = sin(pos / 10000^(2i/d));  PE(pos, 2i+1) = cos(pos / 10000^(2i/d)).
1. Fixed distances: PE(pos+k) is a linear function of PE(pos) (rotation in 2D subspaces) — the
   model can learn relative positions.
2. Decays gracefully across frequencies; different i → different wavelengths.
Alternative: learned embeddings (BERT), RoPE (rotary, LLMs — rotates Q/K by position).
**Tip:** RoPE applies rotation only to Q and K, not V — preserve content in V. It also extends better to longer contexts.

### D19. KV-cache — why inference reuses keys/values
**Prompt:** Explain the KV-cache and its cost in one formula.
**Answer:**
At decode step t, computing attention for the new token only needs its Q, and ALL previous K, V.
Instead of recomputing attention over the whole prefix each step (O(t²) total over t steps),
cache K, V of every layer: per-step cost O(t·d) with cache vs O(t²·d) without.
Memory: 2 (K,V) × layers × t × d_model × batch — for 70B models this drives batching decisions.
Prefill (prompt) is compute-bound; decode is memory-bandwidth-bound.
**Tip:** "Prefill vs decode" + "KV cache is why long context is expensive" are must-says.

### D20. LoRA — the rank-decomposition update
**Prompt:** Derive how LoRA updates weights and why rank r matters.
**Answer:**
Freeze W₀ (d×d). Learn B (d×r) and A (r×d): W = W₀ + (α/r)·BA.
Forward: h = W₀x + (α/r)BAx — compute BA x: first A·x (r-dim bottleneck), then B.
Trainable params: 2·d·r instead of d² → r=8 on d=4096: ~0.4% of params.
Gradient: ∂L/∂A = Bᵀ∇h xᵀ, ∂L/∂B = ∇h xᵀ Aᵀ — only through the small matrices.
α/r scaling: r for rank, α controls effective step; equivalently merge into weights after training
(W_merged = W₀ + (α/r)BA) so inference has ZERO overhead.
**Tip:** Intuition: fine-tuning mostly lives in a low-rank subspace of W₀. QLoRA: quantize W₀ to 4-bit, keep LoRA in BF16.

---

## Level 3 — LLMs & Systems (days 15-24)

### D21. Sampling: temperature and top-p
**Prompt:** Write the temperature-scaled softmax and explain top-p truncation.
**Answer:**
pᵢ = e^(zᵢ/τ) / Σ e^(zⱼ/τ). τ < 1 sharpens (greedy as τ→0), τ > 1 flattens (uniform as τ→∞).
Top-p (nucleus): sort probs desc, keep the smallest set with cumulative prob ≥ p, renormalize.
Top-k: keep k highest logits. τ affects relative weights; top-p/k cut the tail (bad options).
**Tip:** In production: τ=0.7 + top-p=0.9 common; greedy decoding for factual tasks.

### D22. RAG retrieval — the score that decides everything
**Prompt:** Compare cosine similarity vs dot product for embeddings; state the hybrid-search formula.
**Answer:**
Cosine sim = (u·v)/(‖u‖‖v‖) — invariant to vector norm; use when embeddings are not normalized.
Dot product — equivalent to cosine if vectors are L2-normalized; embedding models often
produce unit-ish vectors; OpenAI-style APIs: cosine recommended.
Hybrid: score = α·BM25 + (1-α)·dense; often α ≈ 0.3-0.4 after tuning. BM25: TF-IDF with
document-length normalization and saturation.
**Tip:** Retrieval quality = chunking strategy + embedding choice + hybrid + reranker. The chunking + rerank part is where candidates stand out.

### D23. HNSW / IVF index — one-paragraph complexity
**Prompt:** Explain IVF-PQ vs HNSW in memory/complexity terms.
**Answer:**
IVF: cluster centroids (nlist), probe nearest nprobe lists → O(nprobe·(n/nlist)·d) per query;
PQ compresses vectors to m×8 bits (product quantization) → memory shrinks ~4-64×, distance = asymmetric table lookups.
HNSW: multi-layer skip-list of proximity graphs; greedy descent from top layer to bottom;
search ≈ O(log n · M), insert O(log n · M); memory = vectors + graph edges (M×12 bytes/node).
Trade-off: IVF-PQ = fast, small memory, approximate; HNSW = high recall, more memory.
**Tip:** Recall@k for retrieval eval: % of gold chunks in top-k. Chunk sizes 200-500 tokens typical; sentence-window chunking beats naive splits.

### D24. RLHF / DPO — the gradient that aligns models
**Prompt:** Write the DPO loss and explain why it needs no reward model at inference.
**Answer:**
DPO: L = -E[ log σ( β·log(π_θ(y_w|x)/π_ref(y_w|x)) - β·log(π_θ(y_l|x)/π_ref(y_l|x)) ) ]
Equivalent to optimizing the RLHF objective (reward model implicit in the ratio), so no reward
model is needed at inference — only the reference model π_ref (often π_ref = SFT model, frozen).
β controls deviation from the reference policy.
RLHF (PPO) instead: reward model r_φ + critic + PPO clipped surrogate + KL penalty vs reference.
**Tip:** The one-liner: "DPO is RLHF's reward-model term, written as a direct classification loss on preference pairs."

### D25. ROC-AUC — what the area actually means
**Prompt:** Prove AUC = P(positive score > negative score).
**Answer:**
ROC: x = FPR = FP/(FP+TN), y = TPR = TP/(TP+FN), threshold swept.
AUC = ∫ TPR d(FPR). Each random positive-negative pair with s₊ > s₋ counts a unit step of the
empirical ROC — the integral counts the fraction of pairs correctly ordered:
AUC = P(s₊ > s₋) (+0.5 ties). It is rank-based → invariant to monotone score transforms,
sensitive to ordering not calibration. AUC 0.5 = random, 1.0 = perfect separation.
**Tip:** For imbalanced data prefer PR-AUC; AUC can look great while precision at the operating threshold is poor.

---

## Practice Protocol

1. Day 1: attempt ALL 25 cold. Score 0-1 each. Bank the failures.
2. Days 1-24: derive 1-2 per day in the daily ritual (paper, then video-audio explanation).
3. Day 24: random 10 in 60 min — the real test.
4. Re-derive failed ones every 3 days until 100% on the first attempt.

| D# | Mastered? |
|----|-----------|
| D1 | ⬜ | | D2 | ⬜ | | D3 | ⬜ | | D4 | ⬜ | | D5 | ⬜ |
| D6 | ⬜ | | D7 | ⬜ | | D8 | ⬜ | | D9 | ⬜ | | D10 | ⬜ |
| D11 | ⬜ | | D12 | ⬜ | | D13 | ⬜ | | D14 | ⬜ | | D15 | ⬜ |
| D16 | ⬜ | | D17 | ⬜ | | D18 | ⬜ | | D19 | ⬜ | | D20 | ⬜ |
| D21 | ⬜ | | D22 | ⬜ | | D23 | ⬜ | | D24 | ⬜ | | D25 | ⬜ |