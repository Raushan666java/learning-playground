# Derivations Workbook — Write From Memory

> Rule: cover the answer, derive on paper, THEN compare. If you cannot produce it in one take,
> mark it and repeat in 3 days. Recognizing an answer is not the same as knowing it.
> These 25 derivations are the ones actually asked in MLE/AI-engineer interview loops.

---

## Level 1 — ML Core (days 1-7)

### D1. Linear regression closed-form solution

**Prompt:** Derive w* = argmin ||Xw - y||^2

**Step-by-step:**

```
L(w) = (Xw - y)^T (Xw - y)

Expand:
  = w^T X^T X w - w^T X^T y - y^T X w + y^T y
  = w^T X^T X w - 2 w^T X^T y + y^T y

Take gradient with respect to w:
  dL/dw = 2 X^T X w - 2 X^T y

Set to zero:
  2 X^T X w = 2 X^T y
  X^T X w = X^T y
  w* = (X^T X)^{-1} X^T y
```

This is the **normal equations**. Cost: X^T X is d x d, O(n d^2) to build, O(d^3) to invert.

**If X^T X is singular** (multicollinearity, more features than samples):
Add ridge term: w* = (X^T X + lambda I)^{-1} X^T y. This answers regularization + conditioning in one breath.

**Common mistakes:**
- Forgetting the factor of 2 in the gradient
- Not mentioning when X^T X is singular
- Confusing the cost with the likelihood (this is OLS, not MLE)

---

### D2. Gradient descent update from first principles

**Prompt:** Show why we move opposite the gradient, with learning rate.

**Step-by-step:**

```
First-order Taylor expansion around w:
  f(w + delta_w) = f(w) + grad_f(w) . delta_w

We want f(w + delta_w) < f(w):
  f(w) + grad_f(w) . delta_w < f(w)
  grad_f(w) . delta_w < 0

Choose delta_w = -eta * grad_f(w):
  grad_f(w) . (-eta * grad_f(w)) = -eta * ||grad_f(w)||^2

Since ||grad_f(w)||^2 >= 0 and eta > 0:
  -eta * ||grad_f(w)||^2 < 0  (as long as gradient is non-zero)

Update rule: w <- w - eta * grad_f(w)
```

**Variants:**
- Batch gradient: use all data (stable, slow)
- SGD: use one sample (noisy, fast, escapes saddle points)
- Mini-batch: compromise (most common, batch_size = 32-256)
- Momentum: v <- beta * v + grad_f, w <- w - eta * v (accelerates convergence)
- Adam: adaptive learning rates per parameter + momentum

**Common mistakes:**
- Forgetting to mention eta must be positive
- Not explaining why the negative sign is correct (gradient points uphill)
- Confusing batch vs SGD without mentioning the noise is beneficial

---

### D3. Logistic regression — gradient of BCE

**Prompt:** Derive the gradient of binary cross-entropy loss.

**Step-by-step:**

```
Model: p(y=1|x) = sigma(w^T x) = 1 / (1 + e^{-w^T x})

Key property: d(sigma)/dz = sigma(z)(1 - sigma(z))

Likelihood for N iid samples:
  L = prod_i sigma(w^T x_i)^{y_i} (1 - sigma(w^T x_i))^{1-y_i}

Negative log-likelihood (BCE):
  J = -sum_i [ y_i log(sigma_i) + (1-y_i) log(1-sigma_i) ]

Gradient for one sample (i dropped for clarity):
  dJ/dw = -[y * (1/sigma) * sigma(1-sigma) * x + (1-y) * (1/(1-sigma)) * (-sigma(1-sigma)) * x]
         = -[y * (1-sigma) * x + (1-y) * (-sigma) * x]
         = -[y - y*sigma - sigma + y*sigma] * x
         = -(y - sigma) * x
         = (sigma - y) * x

Full gradient: dJ/dw = sum_i (sigma_i - y_i) * x_i
```

**Pattern:** gradient = (prediction - label) x feature. This error-times-feature pattern
repeats in every neural net.

**Common mistakes:**
- Forgetting the chain rule through the sigmoid
- Confusing the sign (gradient is prediction - label, not label - prediction)
- Not stating the key property d(sigma)/dz = sigma(1-sigma)

---

### D4. Softmax + cross-entropy backprop (most asked derivation)

**Prompt:** Given logits z (K classes), softmax p_i = e^{z_i}/sum_j e^{z_j}, loss L = -log p_{true}.
Compute dL/dz.

**Step-by-step:**

```
Let true class be k.

Softmax: p_i = e^{z_i} / sum_j e^{z_j}

Loss: L = -log(p_k)

dL/dz_j = dL/dp_k * dp_k/dz_j   (for j != k, dp_i/dz_j involves all i)

Softmax Jacobian:
  dp_i/dz_j = p_i (delta_{ij} - p_j)
  where delta_{ij} = 1 if i==j, else 0

Chain rule:
  dL/dz_j = sum_i (dL/dp_i) * (dp_i/dz_j)
           = sum_i (-1/p_k if i==k else 0) * p_i (delta_{ij} - p_j)
           = (-1/p_k) * p_k * (delta_{kj} - p_j)
           = -(delta_{kj} - p_j)
           = p_j - delta_{kj}

Result: dL/dz = p - one_hot(y)
```

**Intuition:** the gradient is softmax_output minus the one-hot label. The error drives
learning. Stable softmax: subtract max(z) before exp to avoid overflow.

**Common mistakes:**
- Incorrectly computing the softmax Jacobian
- Forgetting the chain rule through the log
- Not mentioning numerical stability (subtract max)

---

### D5. Bias-variance decomposition

**Prompt:** Show E[(y - f_hat)^2] = (bias)^2 + variance + irreducible error.

**Step-by-step:**

```
Let f* = E[y|x] (true function), f_hat depends on training set.
Let epsilon = y - f* (irreducible noise), E[epsilon] = 0, Var(epsilon) = sigma^2.

E[(f_hat - y)^2] = E[(f_hat - E[f_hat] + E[f_hat] - f* + f* - y)^2]
                  = E[(f_hat - E[f_hat])^2] + (E[f_hat] - f*)^2 + E[(f* - y)^2]
                    + 2E[(f_hat - E[f_hat])(E[f_hat] - f*)]
                    + 2E[(f_hat - E[f_hat])(f* - y)]
                    + 2E[(E[f_hat] - f*)(f* - y)]

Cross terms vanish:
  - E[(f_hat - E[f_hat])] = 0 (by definition of expectation)
  - E[f* - y] = E[epsilon] = 0

Result:
  E[(f_hat - y)^2] = Var(f_hat) + Bias(f_hat)^2 + sigma^2
                     = variance + (bias)^2 + irreducible error
```

- Bias: error from model being too simple (underfit)
- Variance: error from sensitivity to training data (overfit)
- Trade-off controlled by model capacity / regularization

**Common mistakes:**
- Not defining f* = E[y|x] clearly
- Forgetting to mention the cross terms vanish
- Confusing bias (model simplicity) with statistical bias

---

### D6. Why L1 gives sparse weights (subgradient argument)

**Prompt:** Explain geometrically why L1 induces zeros and L2 does not.

**Step-by-step:**

```
L1 penalty: lambda * |w|
Subgradient at w=0: [-lambda, +lambda]

If the data-gradient at w=0 is within (-lambda, lambda),
the optimal weight is exactly 0 (subgradient contains 0).

L2 penalty: lambda * w^2
Gradient at w=0: 2*lambda*0 = 0
But for any non-zero w: gradient = 2*lambda*w (shrinks but never exactly 0)
Weight shrinks asymptotically to 0, never reaches it.

Geometric argument: L1 constraint region is a diamond (corners on axes).
The level curves of the loss touch the diamond at corners = exactly 0 weights.
L2 constraint region is a circle. Level curves touch at tangent points off axes.
```

**Tip:** Mention elastic net (alpha*L1 + (1-alpha)*L2) and that L1 fails with correlated
features (arbitrarily splits mass between correlated features).

---

### D7. SVM — from margin to dual

**Prompt:** Derive the max-margin objective and state the dual's takeaway.

**Step-by-step:**

```
Maximize margin 2/||w|| is equivalent to:
  minimize (1/2)||w||^2
  subject to: y_i(w . x_i + b) >= 1 for all i

Lagrangian:
  L = (1/2)||w||^2 - sum_i alpha_i [y_i(w . x_i + b) - 1]
  alpha_i >= 0 (KKT conditions)

dL/dw = 0:  w = sum_i alpha_i y_i x_i
  (w is a linear combination of support vectors, alpha_i > 0)

dL/db = 0:  sum_i alpha_i y_i = 0

Dual form:
  maximize sum_i alpha_i - (1/2) sum_i sum_j alpha_i alpha_j y_i y_j (x_i . x_j)
  subject to: sum_i alpha_i y_i = 0, alpha_i >= 0

Key insight: only inner products appear => kernel trick:
  replace x_i . x_j with K(x_i, x_j) for non-linear classification
```

**Tip:** Soft-margin: add slack xi_i with cost C. C large = hard margin = overfit.
C small = more misclassifications allowed = smoother boundary.

---

### D8. Decision tree — entropy / Gini / information gain

**Prompt:** Derive entropy, Gini, and the gain formula.

**Step-by-step:**

```
Entropy:
  H(S) = -sum_k p_k log2(p_k)
  H = 0 when pure (all same class), H = 1 for 50/50 split (binary)
  H = log2(K) for uniform K-class distribution

Gini impurity:
  G(S) = 1 - sum_k p_k^2
  G = 0 when pure, G = 1 - 1/K for uniform K-class
  G = 0.5 for binary 50/50 (vs H = 1.0 for binary)

Information gain:
  IG(S, A) = H(S) - sum_v (|S_v|/|S|) H(S_v)
  where v iterates over values of attribute A

  Gain = entropy drop from splitting on attribute A.
  Higher gain = better split.

For binary classification at p=0.5:
  H = 1.0, G = 0.5
  Entropy penalizes impurity more aggressively than Gini
```

**Tip:** ID3 uses entropy gain, CART uses Gini. Gain ratio fixes gain's bias toward
many-valued features (e.g., patient ID has high gain but is useless).

---

### D9. K-means objective and why EM-style iteration works

**Prompt:** Write the K-means objective; explain assignment/update and convergence.

**Step-by-step:**

```
Objective:
  J = sum_i min_k ||x_i - mu_k||^2

Assignment step:
  For each point x_i, assign to nearest centroid:
    c_i = argmin_k ||x_i - mu_k||^2

Update step:
  Recompute centroids as mean of assigned points:
    mu_k = (1/|C_k|) sum_{i in C_k} x_i

Each step monotonically decreases J:
  - Assignment: J decreases or stays same (each point moves to closer centroid)
  - Update: J decreases or stays same (mean minimizes sum of squared distances)
  - J is bounded below by 0
  - Therefore converges (to a local minimum)

Initialization: k-means++ (spread initial centroids apart)
  - Choose first centroid randomly
  - Each subsequent centroid: probability proportional to distance from nearest existing
```

**Connection to EM:** K-means is the hard-assignment limit of EM for a Gaussian Mixture Model
with equal spherical covariances (sigma^2 I). Saying this elevates you instantly.

---

### D10. PCA as eigendecomposition

**Prompt:** Derive the first principal component.

**Step-by-step:**

```
Center data: X_centered = X - mean(X)

Maximize variance of projection onto w:
  max ||X_centered w||^2 / N = w^T (X^T X / N) w

Subject to: ||w|| = 1 (unit vector)

Lagrangian:
  L = w^T Sigma w - lambda(w^T w - 1)
  where Sigma = X^T X / N is the covariance matrix

dL/dw = 2 Sigma w - 2 lambda w = 0
  Sigma w = lambda w

w is the eigenvector of Sigma with largest eigenvalue lambda.
lambda = variance explained along that direction.

SVD shortcut: X = U Sigma V^T
  Principal components are columns of V (right singular vectors)
  Variance explained by component i: sigma_i^2 / N
```

**Tip:** Explained-variance elbow (how many components to keep), whitening (normalize
variance), PCA assumes linearity (vs t-SNE/UMAP for manifold learning).

---

## Level 2 — Deep Learning (days 8-14)

### D11. Backprop through a 2-layer MLP

**Prompt:** Given x -> h = sigma(W1 x + b1) -> y_hat = W2 h + b2, loss L = (1/2)(y_hat - y)^2.
Compute all gradients.

**Step-by-step:**

```
Forward pass:
  z1 = W1 x + b1
  h = sigma(z1)          (hidden activation)
  z2 = W2 h + b2         (output, no activation for regression)
  L = (1/2)(z2 - y)^2

Backward pass:
  Let e = z2 - y = y_hat - y

  dL/dz2 = e                          (output error)

  dL/dW2 = e * h^T                    (outer product of error and hidden)
  dL/db2 = e                           (error vector)

  dL/dh = W2^T * e                     (propagate error to hidden layer)

  dL/dz1 = (W2^T * e) * sigma'(z1)    (elementwise with activation derivative)
           where sigma'(z1) = sigma(z1)(1 - sigma(z1)) for sigmoid

  dL/dW1 = dL/dz1 * x^T               (outer product)
  dL/db1 = dL/dz1
```

**Pattern:** error flows backward as matrix multiply then elementwise derivative.
Forward pass caches z1, h, z2 — caching is why memory scales with depth.

---

### D12. Why ReLU + why vanishing/exploding gradients

**Prompt:** Derive ReLU derivative and explain the vanishing gradient problem.

**Step-by-step:**

```
ReLU(z) = max(0, z)
ReLU'(z) = 1 if z > 0, else 0 (undefined at 0, convention 0)

Sigmoid: sigma'(z) = sigma(z)(1 - sigma(z)) <= 0.25

With depth L, gradient magnitude scales as:
  product_{l=1}^{L} sigma'(z_l) * ||W_l||

For sigmoid: (0.25)^L * product ||W_l|| -> vanishes for deep nets
For ReLU: each active neuron has derivative 1 -> no saturation on active path

Exploding: if product ||W_l|| > 1 for many layers, gradient grows exponentially
Solutions: gradient clipping, careful initialization (He init), batch normalization
```

**Tip:** Leaky ReLU: derivative 0.01 for z < 0 (prevents dead neurons).
GELU in transformers: x * Phi(x), smooth approximation of ReLU.

---

### D13. Weight initialization — Xavier (Glorot)

**Prompt:** Derive the Xavier bound Var(w) = 2/(n_in + n_out).

**Step-by-step:**

```
For layer z = sum_i w_i x_i (ignoring bias):
  Var(z) = n_in * Var(w) * Var(x)  (assuming iid, zero-mean)

To keep Var(z) = Var(x) through the layer:
  Var(w) = 1/n_in

For symmetric backpropagation (gradients flow with same variance):
  Var(w) = 1/n_out

Compromise (Xavier/Glorot):
  Var(w) = 2/(n_in + n_out)

Uniform initialization:
  w ~ U(-sqrt(6/(n_in + n_out)), +sqrt(6/(n_in + n_out)))

For ReLU (He init):
  ReLU kills half the variance (zeroes out negatives)
  Var(w) = 2/n_in (compensate for the killed half)
```

**Rule:** Xavier for tanh/sigmoid, He for ReLU/GELU.

---

### D14. BatchNorm at train vs inference

**Prompt:** Write batchnorm forward pass and what changes at test time.

**Step-by-step:**

```
Forward pass:
  x_hat = (x - mu_B) / sqrt(sigma_B^2 + epsilon)
  y = gamma * x_hat + beta

  gamma, beta: learnable scale and shift parameters

Training:
  mu_B = mean of current mini-batch
  sigma_B^2 = variance of current mini-batch
  Running stats updated:
    running_mean = (1 - rho) * running_mean + rho * mu_B
    running_var  = (1 - rho) * running_var  + rho * sigma_B^2
  (rho typically 0.1, or use exponential moving average)

Inference:
  Use stored running_mean and running_var (fixed, deterministic)
  No dependence on batch at test time

Gradient:
  Flowing through normalization: differentiable
  dL/dgamma = sum(dL/dy * x_hat)
  dL/dbeta  = sum(dL/dy)
```

**Batch size 1 breaks it** (variance undefined) => LayerNorm (normalize over features),
used in transformers. LayerNorm: normalize across features per sample, independent of batch.

---

### D15. Dropout — the multiplication trick

**Prompt:** Explain dropout at train vs test and the scaling rule.

**Step-by-step:**

```
Training:
  Keep each neuron with probability p (e.g., p=0.5)
  Mask: m ~ Bernoulli(p) for each neuron
  h' = h * m / p    (inverted dropout scaling)

  Expected value: E[h'] = E[h * m / p] = E[h] * E[m] / p = E[h] * p / p = E[h]
  So the expected activation is unchanged

Testing:
  Use full network, no mask, no scaling
  (because inverted dropout already scaled during training)

Intuition:
  Ensemble of 2^n sub-networks (n = number of neurons)
  Prevents co-adaptation (neurons can't rely on specific other neurons)

MC-dropout at test:
  Run K forward passes with dropout ON
  Mean = prediction, Variance = uncertainty estimate
  Cheap uncertainty without ensemble cost
```

---

### D16. Attention — Q, K, V math (the most critical derivation)

**Prompt:** Derive scaled dot-product attention and WHY the sqrt(d_k) scaling.

**Step-by-step:**

```
Inputs: X (sequence_length x d_model)
Projections:
  Q = X W_Q    (d_model -> d_k)
  K = X W_K    (d_model -> d_k)
  V = X W_V    (d_model -> d_v)

Attention:
  Attention(Q, K, V) = softmax(Q K^T / sqrt(d_k)) V

Why sqrt(d_k)?

Each entry of Q K^T is dot product of two d_k-dimensional vectors:
  (Q K^T)_{ij} = q_i . k_j = sum_{l=1}^{d_k} q_{il} * k_{jl}

If q and k entries are iid with mean 0, variance 1:
  E[q_i . k_j] = 0
  Var(q_i . k_j) = d_k (sum of d_k unit-variance terms)

Without scaling: variance = d_k, for large d_k the values are large
  -> softmax saturates (all mass on one element) -> gradient is ~0

With scaling by sqrt(d_k):
  Var((q_i . k_j) / sqrt(d_k)) = d_k / d_k = 1
  -> softmax stays in sensitive region, gradient flows

Row interpretation:
  Output row i = weighted average of V rows
  Weights = softmax of query i's similarity to all keys
```

**Key sentence:** "Softmax over keys, weighted average of values." This covers 80% of
LLM interview follow-ups.

---

### D17. Multi-head attention + transformer block

**Prompt:** Write the full block math and explain why residuals + LayerNorm.

**Step-by-step:**

```
Multi-head attention:
  MHSA(X) = Concat(head_1, ..., head_h) W_O
  head_i = Attention(X W_Q_i, X W_K_i, X W_V_i)

  h heads, each with d_k = d_model / h dimensions
  Total params per layer: 4 * d_model^2 (Q, K, V, O projections)

Transformer block:
  Z = LayerNorm(X + MHSA(X))     (residual connection)
  Y = LayerNorm(Z + FFN(Z))       (another residual)

FFN (feed-forward network):
  FFN(z) = W_2 * GELU(W_1 z + b_1) + b_2
  Typically: inner dim = 4 * d_model
  Params: 2 * d_model * (4 * d_model) = 8 * d_model^2

Total params per transformer layer:
  Attention: 4 * d^2
  FFN: 8 * d^2
  LayerNorm: 4 * d (negligible)
  Total: ~12 * d^2

Residual connections:
  Gradient path is a sum: d(L)/d(X) = d(L)/d(Z) + d(L)/d(X) (from skip)
  Identity shortcut keeps gradient ~1 through depth (prevents vanishing)

Pre-LN vs Post-LN:
  Post-LN (original): LN(X + MHSA(X))
  Pre-LN (modern): X + MHSA(LN(X))
  Pre-LN is more stable for training deep networks
```

---

### D18. Positional encoding — why sine/cosine

**Prompt:** Write the sinusoidal PE and explain its two properties.

**Step-by-step:**

```
PE(pos, 2i)   = sin(pos / 10000^{2i/d_model})
PE(pos, 2i+1) = cos(pos / 10000^{2i/d_model})

Property 1: Relative positions as linear transforms
  PE(pos+k) is a linear function of PE(pos) in each 2D subspace
  Specifically: rotation by angle k / 10000^{2i/d_model}
  The model can learn relative positions from the encoding

Property 2: Graceful decay across frequencies
  Low i: long wavelength (slow variation) captures global position
  High i: short wavelength (fast variation) captures local position
  Different frequencies at different scales = multi-resolution

Alternatives:
  Learned embeddings (BERT): works, but doesn't extrapolate to longer sequences
  RoPE (rotary, LLMs): rotates Q and K by position, not V
    - Extends better to longer contexts
    - Preserves content in V (only Q and K encode position)
```

---

### D19. KV-cache — why inference reuses keys/values

**Prompt:** Explain the KV-cache and its cost.

**Step-by-step:**

```
Without cache (recompute every step):
  Step t: compute attention over all t tokens
  Total over t steps: O(t^2 * d) total work (quadratic)

With KV-cache:
  Step t: only compute Q for the new token
  Retrieve cached K and V from all previous tokens
  Compute attention: new Q x all cached K -> weights -> weighted sum of cached V
  Cost per step: O(t * d)
  Total over t steps: O(t^2 * d) total work but much less memory access

  Cache per layer: 2 (K, V) * sequence_length * d_model * batch_size
  For 70B model, 32 layers, 8192 context, batch 1:
    2 * 32 * 8192 * 8192 * 2 bytes = ~8 GB just for KV cache

Prefill vs Decode:
  Prefill (processing prompt): compute-bound (matmul over all tokens)
  Decode (generating tokens): memory-bandwidth-bound (read weights + KV cache per token)

  This is why long context is expensive: KV cache grows linearly with context length
```

---

### D20. LoRA — the rank-decomposition update

**Prompt:** Derive how LoRA updates weights and why rank r matters.

**Step-by-step:**

```
Frozen base model: W_0 (d x d)
LoRA: learn B (d x r) and A (r x d)

Forward pass:
  h = W_0 x + (alpha / r) B A x
  = W_0 x + delta_W x

Trainable parameters: 2 * d * r (vs d^2 for full fine-tune)
  r=8 on d=4096: 2 * 4096 * 8 = 65,536 params (vs 16,777,216 full = 0.4%)

Gradient flow:
  dL/dA = B^T (dL/dh) x^T    (only through small matrices)
  dL/dB = (dL/dh) x A^T       (only through small matrices)

Scaling: alpha / r controls effective step size
  alpha = 16, r = 8: effective scale = 2
  Increasing r with fixed alpha: more capacity but same effective LR

After training: merge into base weights
  W_merged = W_0 + (alpha / r) B A
  Zero inference overhead (no extra compute)
```

**Intuition:** Fine-tuning mostly lives in a low-rank subspace of W_0. LoRA
parameterizes that subspace explicitly. QLoRA: quantize W_0 to 4-bit, keep LoRA in BF16.

---

## Level 3 — LLMs and Systems (days 15-24)

### D21. Sampling: temperature and top-p

**Prompt:** Write the temperature-scaled softmax and explain top-p truncation.

**Step-by-step:**

```
Standard softmax: p_i = e^{z_i} / sum_j e^{z_j}

Temperature-scaled:
  p_i = e^{z_i / tau} / sum_j e^{z_j / tau}

  tau < 1: sharper distribution (approaches greedy as tau -> 0)
  tau = 1: standard softmax
  tau > 1: flatter distribution (approaches uniform as tau -> infinity)

Top-p (nucleus) sampling:
  1. Sort tokens by probability descending
  2. Keep smallest set where cumulative probability >= p
  3. Renormalize probabilities over the kept set
  4. Sample from truncated distribution

  Example: p = 0.9
  Tokens sorted: A(0.5), B(0.3), C(0.1), D(0.05), E(0.03), F(0.02)
  Cumulative: A(0.5), AB(0.8), ABC(0.9) -> stop at C
  Renormalize: A(0.5/0.9), B(0.3/0.9), C(0.1/0.9)

Top-k: keep k highest probabilities, renormalize, sample

Production settings:
  tau=0.7, top-p=0.9 for creative tasks
  tau=0.0 (greedy) for factual tasks
```

---

### D22. RAG retrieval — the score that decides everything

**Prompt:** Compare cosine similarity vs dot product for embeddings; state the hybrid formula.

**Step-by-step:**

```
Cosine similarity:
  cos(u, v) = (u . v) / (||u|| * ||v||)
  Range: [-1, 1]
  Invariant to vector norm (only measures direction)

Dot product:
  dot(u, v) = u . v
  = ||u|| * ||v|| * cos(u, v)
  Equivalent to cosine if vectors are L2-normalized
  Embedding models often produce unit-ish vectors

Hybrid search formula:
  score(q, d) = alpha * BM25_score(q, d) + (1 - alpha) * dense_score(q, d)

  alpha = 0.3 (dense) / 0.7 (BM25) is a strong starting point
  Tune alpha on a labeled eval set

BM25 score:
  BM25(q, d) = sum_i IDF(q_i) * (tf(q_i, d) * (k1 + 1)) / (tf(q_i, d) + k1 * (1 - b + b * |d|/avgdl))

  IDF: inverse document frequency (rare terms get higher weight)
  tf: term frequency with saturation (k1 controls saturation)
  b: document length normalization (0 = no normalization, 1 = full)
```

---

### D23. HNSW / IVF index — one-paragraph complexity

**Prompt:** Explain IVF-PQ vs HNSW in memory/complexity terms.

**Step-by-step:**

```
IVF (Inverted File Index):
  1. Cluster vectors into nlist centroids (k-means)
  2. Query: find nprobe nearest centroids, search within those clusters
  3. Time: O(nprobe * (N/nlist) * d) per query
  4. PQ (Product Quantization): compress vectors to m x 8 bits
     - Memory shrinks 4-64x (from 4 bytes/dim to m*8 bits total)
     - Distance = asymmetric table lookups (approximate)
  5. Total memory: N * m bytes (e.g., N * 32 bytes for m=4)

HNSW (Hierarchical Navigable Small World):
  1. Multi-layer skip-list of proximity graphs
  2. Insert: add to bottom layer, promote to upper layers with probability 1/M
  3. Search: greedy descent from top layer to bottom
  4. Time: O(log N * M) per query
  5. Memory: N * d * 4 bytes (vectors) + N * M * 12 bytes (graph edges)
     For d=1024, M=16: vectors dominate (4KB per node vs 192 bytes edges)

Trade-off:
  IVF-PQ: fast, small memory, approximate (recall ~0.85-0.95)
  HNSW: high recall (> 0.98), more memory, slower insert
```

**Tip:** Recall@k for retrieval eval: percentage of gold-standard chunks in top-k.
Chunk sizes 200-500 tokens typical; sentence-window chunking beats naive splits.

---

### D24. RLHF / DPO — the gradient that aligns models

**Prompt:** Write the DPO loss and explain why it needs no reward model at inference.

**Step-by-step:**

```
RLHF objective:
  max E[r_phi(x, y)] - beta * KL(pi_theta || pi_ref)

  r_phi: learned reward model
  pi_theta: policy being trained
  pi_ref: reference policy (SFT model, frozen)
  beta: KL penalty weight

DPO insight:
  Optimal policy has closed form:
    pi*(y|x) = pi_ref(y|x) * exp(r(x,y) / beta) / Z(x)

  Invert: r(x,y) = beta * log(pi*(y|x) / pi_ref(y|x)) + beta * log Z(x)

  Substitute into RLHF objective -> classification loss on preference pairs:

DPO loss:
  L = -E[log sigma(beta * (log(pi_theta(y_w|x)/pi_ref(y_w|x))
                            - log(pi_theta(y_l|x)/pi_ref(y_l|x))))]

  y_w: preferred (winning) response
  y_l: dispreferred (losing) response
  sigma: sigmoid

Why no reward model at inference:
  The reward is implicitly encoded in the policy's log-probability ratio
  vs the reference model. No separate model to serve.

  pi_ref is typically the SFT model, frozen (can be merged after training).
```

**One-liner:** DPO is RLHF's reward-model term, written as a direct classification
loss on preference pairs.

---

### D25. ROC-AUC — what the area actually means

**Prompt:** Prove AUC = P(positive score > negative score).

**Step-by-step:**

```
ROC curve:
  x-axis: FPR = FP / (FP + TN) = P(score > threshold | negative)
  y-axis: TPR = TP / (TP + FN) = P(score > threshold | positive)

  As threshold varies from +inf to -inf, we trace the curve.

AUC = integral of TPR d(FPR) from 0 to 1

Empirical proof:
  Take all (positive, negative) pairs from the test set
  For each pair: if score(positive) > score(negative), count 1
  If score(positive) = score(negative), count 0.5
  AUC = (number of correctly ordered pairs + 0.5 ties) / total pairs

  Equivalently: AUC = P(score_pos > score_neg) + 0.5 * P(score_pos = score_neg)

Properties:
  AUC = 0.5: random classifier (no discrimination)
  AUC = 1.0: perfect separation
  AUC is rank-based: invariant to monotone score transforms
  Sensitive to ordering, not calibration

For imbalanced data: prefer PR-AUC
  ROC-AUC can look great while precision at the operating threshold is poor
  (because TN inflates the denominator in FPR)
```

---

## Practice With Answers (self-test)

**P1.** Derive the gradient of MSE loss L = (1/N) sum(y_i - w^T x_i)^2 with respect to w.

**Answer:**
```
dL/dw = (1/N) sum 2(y_i - w^T x_i)(-x_i) = -(2/N) X^T (y - Xw)
Setting to zero: X^T Xw = X^T y => w* = (X^T X)^{-1} X^T y
```

**P2.** Why does batch normalization help training?

**Answer:** Reduces internal covariate shift (distribution of layer inputs changes during
training). Allows higher learning rates. Acts as regularizer (noise from batch statistics).
Simplifies initialization requirements.

**P3.** Derive the update rule for Adam optimizer.

**Answer:**
```
m_t = beta1 * m_{t-1} + (1-beta1) * g_t        (first moment)
v_t = beta2 * v_{t-1} + (1-beta2) * g_t^2       (second moment)
m_hat = m_t / (1 - beta1^t)                       (bias correction)
v_hat = v_t / (1 - beta2^t)                       (bias correction)
w_t = w_{t-1} - eta * m_hat / (sqrt(v_hat) + eps)
```

**P4.** Why is the transformer attention O(n^2) in sequence length, and what are alternatives?

**Answer:** Computing Q K^T requires n^2 dot products. Alternatives: linear attention
(O(n) via kernel approximation), sparse attention (attend to local windows + strided),
flash attention (same complexity, better hardware utilization via tiling).

**P5.** When does K-means converge to a bad solution? How to mitigate?

**Answer:** Bad initialization leads to local minima. Mitigation: k-means++ initialization
(spread centroids proportionally to distance). Multiple restarts (10-20) and pick best J.
For non-spherical clusters: use GMM (soft assignment, arbitrary covariance).

---

## Common Mistakes Checklist

| Derivation | Common mistake | Fix |
|-----------|---------------|-----|
| D1 | Forgetting factor of 2 in gradient | 2 X^T X w - 2 X^T y, both have 2 |
| D3 | Sign error in gradient | Gradient is (prediction - label), not (label - prediction) |
| D4 | Incorrect softmax Jacobian | dp_i/dz_j = p_i(delta_ij - p_j), not p_i(p_j - delta_ij) |
| D5 | Not defining f* | f* = E[y|x] is the true function, not the training data |
| D16 | Forgetting why sqrt(d_k) | Variance of dot product is d_k, divide by sqrt to get variance 1 |
| D20 | Confusing B and A dimensions | B is (d x r), A is (r x d), BA is (d x d) |
| D24 | Saying DPO needs a reward model at inference | DPO bakes the reward into the policy's log-probs |

---

## Practice Protocol

1. Day 1: attempt ALL 25 cold. Score 0-1 each. Bank the failures.
2. Days 1-24: derive 1-2 per day in the daily ritual (paper, then verbal explanation).
3. Day 24: random 10 in 60 minutes — the real test.
4. Re-derive failed ones every 3 days until 100% on the first attempt.
5. Record yourself explaining each derivation — if you stumble, you don't know it.

| D# | Mastered? |
|----|-----------|
| D1 | [] | D2 | [] | D3 | [] | D4 | [] | D5 | [] |
| D6 | [] | D7 | [] | D8 | [] | D9 | [] | D10 | [] |
| D11 | [] | D12 | [] | D13 | [] | D14 | [] | D15 | [] |
| D16 | [] | D17 | [] | D18 | [] | D19 | [] | D20 | [] |
| D21 | [] | D22 | [] | D23 | [] | D24 | [] | D25 | [] |
