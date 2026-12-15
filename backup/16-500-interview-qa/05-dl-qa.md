# Deep Learning Interview Q&A (30 Questions)

---

## ANN & Backpropagation (8 Questions)

### Q1: What is a perceptron and how does it learn?
**Answer:**
- A perceptron is the simplest neural unit: it takes inputs, multiplies each by a weight, sums them, adds a bias, and passes the result through a step activation.
- Decision rule: output = 1 if `w·x + b > 0`, else 0. It draws a straight-line (linear) decision boundary in input space.
- Learning uses the perceptron rule, not gradient descent: whenever a prediction is wrong, each weight is nudged as `w = w + lr * (y_true - y_pred) * x`.
- It only converges when the data is linearly separable; for inseparable data it oscillates forever and never settles.
- The 1969 Minsky-Papert result (perceptron cannot learn XOR) stalled research for years, which is exactly why multi-layer networks and differentiable activations later became central.
- Interview must-know line: a single perceptron is a linear classifier; stacking many units with non-linear activations is what makes deep networks powerful.

### Q2: What are activation functions and why do we need non-linearity?
**Answer:**
- An activation function maps the weighted sum of a neuron `z = W·x + b` to its output `a = f(z)`.
- Without non-linearity, every layer performs only linear combinations, and the whole network collapses into a single linear transform (stacking linear layers is pointless).
- Common choices: sigmoid `1/(1+e^-z)` for 0..1 probability, tanh for -1..1, ReLU `max(0, z)`, Leaky ReLU (small slope for negatives), and GELU/Swish used heavily in transformers.
- The derivative matters more than the shape: backprop multiplies derivatives, so a function with a derivative that stays near 1 (ReLU positive side) keeps gradients alive.
- Output layer selection depends on the task: sigmoid for binary probability, softmax for multi-class log-probabilities, linear (identity) for regression.
- Interview must-know line: activation functions exist to give a network capacity to model non-linear decision boundaries; the classic proof is that XOR needs at least one hidden layer plus a non-linearity.

### Q3: Why is ReLU preferred over sigmoid and tanh?
**Answer:**
- ReLU is cheap: `max(0, z)` has no exponentials or divisions, so it is far faster to compute for millions of neurons.
- For any positive input the derivative is exactly 1, so gradients never shrink as they pass through an active ReLU. Sigmoid and tanh saturate (derivative → 0) at large magnitudes, which multiplies gradient to near zero across layers.
- It produces sparse activations: exactly half of the units are silent on average, which acts as a mild form of regularization and keeps representations cleaner.
- The main failure mode is "dying ReLU": a neuron can fall into the dead zone where its gradient is 0 forever and never recovers; Leaky ReLU and ELU/PReLU were designed to fix this.
- Practical note: at inference nothing special is done, but initialization rules change (He init is designed for ReLU, Xavier for tanh).
- Interview must-know line: ReLU won because it avoids saturation-driven vanishing gradients and is computationally trivial, at the cost of the dying-neuron problem.

### Q4: Walk me through the math of backpropagation for a small network.
**Answer:**
- Backprop is just the chain rule applied repeatedly to compute the gradient of the loss with respect to every weight in the network.
- Forward pass: for each layer compute linear part `z_l = W_l·a_{l-1} + b_l`, then activation `a_l = f(z_l)`. Keep all intermediate activations because the backward pass needs them.
- Define the local error for the output layer with loss L and softmax/cross-entropy: `delta_L = a_L - y` (this neat simplification holds when cross-entropy + softmax are paired).
- Propagation rule: `delta_l = (W_{l+1}^T · delta_{l+1}) * f'(z_l)` where `*` is element-wise multiplication (Hadamard product).
- Weight and bias gradients are then: `dL/dW_l = delta_l · a_{l-1}^T` and `dL/db_l = delta_l`.
- Finally the optimizer moves weights: `W_l = W_l - lr * dL/dW_l` (SGD update; Adam replaces this step).
- Cost is roughly the same as two forward passes per layer; memory cost comes from storing activations (`z_l`) for the backward pass.
- Compact reference (layer l, MSE loss with a linear network):
```
z_l    = W_l * a_{l-1} + b_l
a_l    = f(z_l)
delta_L = (a_L - y) * f'(z_L)
delta_l = (W_{l+1}.T * delta_{l+1}) .* f'(z_l)
dL/dW_l = delta_l * a_{l-1}.T
dL/db_l = delta_l
```
- Interview must-know line: forward pass computes predictions, backward pass uses the chain rule to ask "how much did each weight contribute to the error," and gradient descent moves the weights accordingly.

### Q5: What causes vanishing and exploding gradients?
**Answer:**
- Both come from the chain rule: the gradient for an early layer is the product of many per-layer gradient terms.
- If most per-layer factors are below 1, the product decays exponentially toward zero — vanishing gradients. The earlier layers learn extremely slowly or not at all.
- If any factor is above 1, the product can blow up exponentially — exploding gradients, producing NaN weights and unstable updates.
- Sigmoid/tanh make it worse because their derivatives peak at 0.25 and 1.0 respectively and collapse to 0 at saturation; deep stacks of them guarantee vanishing.
- RNNs are the classic victim: backpropagating through T timesteps multiplies the same weight matrix T times, so eigenvalues below or above 1 decide between vanishing and exploding.
- Symptoms: loss plateaus while the last layers clearly overfit; activation histograms collapse; norm of gradients differs hugely between first and last layer.
- Interview must-know line: deep and recurrent nets amplify the product-of-derivatives effect; the cure is good activations + init + normalization + skip connections.

### Q6: How do you fix vanishing and exploding gradients in deep networks?
**Answer:**
- Replace saturated activations with ReLU/GELU family so gradients stay near 1 in the active regime.
- Use residual (skip) connections so gradient can flow around layers instead of through their weight multiplications — the single biggest factor that enabled very deep nets.
- Initialize carefully: He init for ReLU, Xavier/Glorot for tanh, scale by fan-in/fan-out so activation variance neither shrinks nor blows up.
- Apply normalization, batch or layer norm, which keeps activations in a healthy scale and stabilizes gradient magnitudes.
- For exploding gradients specifically: gradient clipping, cap the global norm (e.g., `torch.nn.utils.clip_grad_norm_` to 1.0) so one bad batch cannot wreck the weights.
```python
torch.nn.utils.clip_grad_norm_(model.parameters(), max_norm=1.0)
```
- For sequences, replace plain RNN cells with LSTM/GRU gating so the memory path is additive rather than multiplicative.
- Interview must-know line: vanishing gradient is an engineering problem — skip connections, sane initialization, and normalization solve it; clipping handles the exploding case.

### Q7: What are the common weight initialization strategies and why do they matter?
**Answer:**
- If weights are all zero (or all equal), every neuron computes the same output and gets the same gradient — the network is symmetrically stuck forever. Uniform values are a requirement, and symmetry breaking is the whole point.
- Small random values (N(0, 0.01)) work for shallow nets but deep nets will crush or explode activation variance, because variance multiplies by fan-in each layer.
- Xavier/Glorot init: variance scaled by `2 / (fan_in + fan_out)` (uses ~2), designed for tanh/sigmoid so activations stay in the linear, active region of the function.
- He init: variance `2 / fan_in`, designed for ReLU by accounting for the fact that ReLU kills half the signal.
- Modern transformers often use small scaled normal init plus LayerNorm afterward, so exact init matters less than it used to — but it still prevents the first forward pass from being garbage.
- You can empirically verify: run a forward pass on random data and check that activation variances stay roughly constant across layers.
- Interview must-know line: initialization sets the starting variance budget of the network; wrong init = saturated or collapsed activations = no learning.

### Q8: What is the role of the bias term in a neuron?
**Answer:**
- The bias shifts the decision boundary (or activation trigger point) off the origin: output `a = f(W·x + b)`.
- Without a bias, the neuron is forced to pass through zero: when all inputs are zero the output is always zero, which is a needless constraint on what the layer can represent.
- Bias lets a unit be "on" or "off" regardless of input scale, e.g., a unit that always votes a certain way for a particular class.
- In practice both `W` and `b` are learned together by the same gradient descent; the bias gradient is simply the summed local error `sum(delta_l)` for that layer.
- Subtle interview point: on the very first layer, an un-normalized large-magnitude input can make bias gradients noisy; standardizing input features (zero mean, unit variance) keeps bias learning stable.
- Some implementations include bias only optionally (e.g., BatchNorm absorbs the bias term, so conv layers before BN can skip their own bias).
- Interview must-know line: bias is the learnable offset that makes a neuron able to fire at any input location, not just through the origin.

---

## Optimization (8 Questions)

### Q9: What is the difference between SGD, mini-batch SGD, and batch gradient descent?
**Answer:**
- Batch GD computes the gradient over the entire training set per step: exact but expensive, requires the whole dataset in memory, and is deterministic (can stall in saddle points).
- Mini-batch SGD uses a small random sample (typical sizes 32–256) per update: cheap, stochastic, suits GPUs (tensor batches) and is the default in every framework.
- Pure online SGD uses a single example per step: maximum noise, rarely used outside of streaming.
- The noise in mini-batch estimates acts as a regularizer and can jump the model out of sharp minima, which sometimes helps generalization.
- Update rule is identical in all three — `w = w - lr * grad` — the only difference is how the gradient is estimated.
- Quick contrast:
```
Batch GD:   w = w - lr * (1/N) * sum over ALL samples of grad(w)
Mini-batch: w = w - lr * (1/B) * grad over a B-sample random batch
Online SGD: w = w - lr * grad on ONE sample
```
- Batch size interacts with learning rate: double the batch → you can roughly double lr (linear scaling rule) up to a ceiling.
- Interview must-know line: batch GD is exact but slow; mini-batch SGD is the practical default balancing gradient quality, speed, and GPU utilization.

### Q10: How does momentum help optimization?
**Answer:**
- Momentum accumulates a velocity of past gradients and applies it to the current update: `v = mu*v - lr*g`, then `w = w + v`.
- It damps oscillations in directions where gradients flip sign (e.g., the steep axis of an ill-conditioned objective) while accelerating along consistent downhill directions.
- Standard `mu` values are 0.9 or 0.99; values near 1 make the optimizer behave like a heavy ball rolling down the loss surface.
- It helps escape flat regions and small local minima because velocity carries the trajectory through gradients near zero.
- Nesterov momentum looks ahead — it computes the gradient at `w + mu*v` — which produces a more accurate correction and slightly faster convergence.
- Interview must-know line: momentum smooths the noisy gradient path by averaging past updates, fighting oscillation and speeding up convergence along ravines.

### Q11: Explain the Adam optimizer and its hyperparameters.
**Answer:**
- Adam combines momentum (first moment of gradients) with RMSProp-style per-parameter scaling (second moment, uncentered variance).
- It maintains running estimates: `m_t = beta1*m_{t-1} + (1-beta1)*g_t` and `v_t = beta2*v_{t-1} + (1-beta2)*g_t^2`.
- Because `m` and `v` start at zero, they are bias-corrected at every step: `m_hat = m_t / (1 - beta1^t)` and `v_hat = v_t / (1 - beta2^t)` for timestep t.
- The update is `w = w - lr * m_hat / (sqrt(v_hat) + eps)` — roughly each parameter gets its own learning rate scaled by how consistently it has been updated.
- Common defaults: `lr=1e-3`, `beta1=0.9`, `beta2=0.999`, `eps=1e-8`; beta2 near 1 makes `v` a long-window average of recent squared gradients.
- Pros: works with default lr on most problems, handles sparse gradients (great for embeddings), robust to noisy loss. Cons: can generalize slightly worse than a well-tuned SGD with momentum on vision tasks, and needs smaller lr when data is sparse.
- AdamW fixes an interaction bug: weight decay is applied directly to the weights instead of through the gradient, improving regularization behavior.
- Update summary:
```
m_t     = beta1 * m_{t-1} + (1 - beta1) * g_t          # first moment
v_t     = beta2 * v_{t-1} + (1 - beta2) * g_t^2        # second moment
m_hat   = m_t / (1 - beta1^t)                          # bias correction
v_hat   = v_t / (1 - beta2^t)
w       = w - lr * m_hat / (sqrt(v_hat) + eps)
```
- Interview must-know line: Adam = momentum + per-parameter RMS scaling with bias correction; it is the default optimizer for deep learning, especially transformers.

### Q12: What are learning rate schedules and when do you use each?
**Answer:**
- A schedule changes the learning rate over training rather than using a single constant value.
- Step decay: drop lr by a factor (e.g., 0.1) every N epochs; simple and effective for CNNs where fine detail is learned late.
- Exponential decay: `lr = lr0 * gamma^t`, smooth and predictable but easy to drop too fast.
- Cosine annealing: lr follows a cosine curve from high to near zero, popular for modern training; often combined with warm restarts.
- Warmup first: start very small and linearly ramp up for a few hundred steps — critical for transformers, Adam, or large-batch training, because big updates early cause divergence.
- ReduceLROnPlateau: decrease lr when val loss plateaus, an on-the-fly adaptive schedule.
- One-cycle / super-convergence (Smith): lr rises then falls in one cycle, letting you train much faster with a well-chosen peak lr.
- Reference in PyTorch:
```python
# Warmup + cosine decay
sched = torch.optim.lr_scheduler.SequentialLR(
    optimizer,
    [torch.optim.lr_scheduler.LinearLR(optimizer, start_factor=0.05,
                                       total_iters=200),
     torch.optim.lr_scheduler.CosineAnnealingLR(optimizer, T_max=epochs)],
    milestones=[200])
```
- Interview must-know line: constant lr is rarely optimal; warmup prevents early instability and decay (step/cosine) refines the final weights near the optimum.

### Q13: How does batch size affect training quality and speed?
**Answer:**
- Larger batch = more accurate gradient estimate, smoother updates, and far better GPU utilization (tensor-core parallelism, high throughput).
- But large batches give fewer update steps per epoch and often generalize slightly worse unless the learning rate is scaled up (linear scaling rule: lr proportional to batch size).
- Small batches add stochastic noise that behaves like a regularizer and can escape sharp local minima, but they traverse the data less efficiently and may not saturate the GPU.
- Extremely large batches typically need a warmup phase plus a tuned lr; the "critical batch size" is where larger batches stop helping convergence.
- Memory is the hard constraint: batch size × model activations must fit in VRAM; gradient accumulation fakes a large batch with several small forward-backward passes.
- Sweet spot in practice: 32–512 for images, and much larger (thousands) for pretraining with scaled lr and warmup.
- Interview must-know line: batch size trades gradient quality+GPU efficiency against noise/regularization; larger batches demand a proportionally larger learning rate.

### Q14: How does dropout work and why does it regularize?
**Answer:**
- At training time, each neuron (except the first layer) is kept with probability `p` and zeroed with probability `1-p` independently per forward pass; `p=0.5` is a common default for dense layers.
- Inverted dropout is the standard implementation: keep-mask divided by `p`, which lets the test-time network use every weight unmodified.
```python
mask = (torch.rand(x.shape) < p) / p   # keep prob p, scale by 1/p
y = x * mask                           # applied to activations in train mode
```
- Randomly deleting units forces the network not to rely on any single neuron or on co-adaptation between specific pairs; other units must pick up the slack.
- It behaves like an ensemble: training with dropout is close to averaging many thinned networks, which reduces variance and overfitting.
- During inference dropout is off (the full network runs), so a dropout-regularized model is effectively an ensemble mentally.
- It is most effective on large, fully connected layers; on convolutional networks modern practice often prefers stochastic depth or drop-path, since convs are already heavily shared.
- CNN-specific note: dropout after conv layers removes pixels in a correlated way (nearby pixels are redundant), so spatial dropout drops whole channels instead.
- Interview must-know line: dropout is a cheap, powerful regularizer that thins the network per-batch, prevents co-adaptation, and acts like an implicit ensemble at test time.

### Q15: What is weight decay and how is it different from L2 regularization?
**Answer:**
- L2 regularization adds `(lambda/2) * ||W||^2` to the loss, explicitly penalizing large weights.
- Its gradient is `dL/dW_true + lambda * W`, so in the SGD update the weight term becomes `W = W*(1 - lr*lambda) - lr*dL/dW_true` — the original weight is multiplied by a factor slightly below 1, i.e., it "decays."
- Weight decay therefore means: every update, shrink all weights a tiny amount toward zero.
- The two are mathematically identical under plain SGD, but with adaptive optimizers (Adam) they differ: Adam both scales learning rates per parameter, so L2 becomes an inconsistent regularization — this is why AdamW decouples true weight decay from the gradient.
- Practical effect: weights stay small, which bounds the model's function complexity and reduces overfitting variance; it does NOT sparsify weights (L1 does).
- Typical values: `1e-4` to `1e-2`, tuned with the lr; transformers commonly use `1e-2` weight decay in AdamW.
- Interview must-know line: weight decay/L2 prefers simpler, small-weight solutions; with Adam use AdamW so decay is applied to the weights directly, not through the normalized gradient.

### Q16: What is batch normalization and how does it help?
**Answer:**
- BatchNorm normalizes each dimension (channel) of a layer's activations across the current mini-batch: `x_hat = (x - mu_batch) / sqrt(sigma_batch^2 + eps)`.
- It then scales and shifts through learnable per-channel parameters `gamma` and `beta`, so the network can undo the normalization if that is optimal.
- By keeping activation distributions stable in scale, it lets you raise the learning rate significantly and reduces sensitivity to initialization — it is the classic fix for "my net won't converge no matter what."
- The batch statistics add stochastic noise, which acts as a mild regularizer, often reducing or replacing the need for dropout in conv nets.
- During training it uses per-batch stats; at inference it uses the running (moving) average of mean and variance computed during training — a classic source of train/eval mismatch bugs.
- Knowledge: it requires a reasonable batch size (>= 16 typically); with tiny batches or sequence models LayerNorm is preferred because it does not depend on batch statistics.
- Interview must-know line: BatchNorm standardizes layer activations to stabilize training and permit high learning rates; for transformers use LayerNorm, which normalizes per-sample not per-batch.

---

## CNN (6 Questions)

### Q17: How do convolution, pooling, and flattening work in a CNN?
**Answer:**
- Convolution: a small filter (kernel) of weights slides over the input (e.g., 3x3x3 over an RGB image), computing dot products and producing a feature map; this is local connectivity plus weight sharing — few parameters, translation-equivariant.
- Multiple filters per layer produce multiple feature maps (the "channels"); earlier layers detect edges/colors, later layers combine them into textures and objects.
- Pooling: downsamples each feature map by aggregating a window (max pooling takes the max, average pooling takes the mean); it shrinks spatial size, adds local translation invariance, and increases the receptive field of later layers with zero extra parameters.
- Flattening: after the final conv/pool stages, the 2D (or 3D) feature maps are reshaped into one long 1D vector, which is fed to the final fully connected classifier (often followed by a softmax).
- The fully-connected head is where global decision making happens; the conv stack is the feature extractor.
- Modern trend: some architectures downsize via strided convs instead of pooling and end with global average pooling (no flatten + FC head), which is parameter-efficient.
- Interview must-know line: conv = local pattern detection with weight sharing, pool = downsampling + invariance, flatten = bridge between spatial features and the linear classifier head.

### Q18: What is the receptive field of a CNN neuron?
**Answer:**
- The receptive field is the region of the original input image that influences the activation of a given neuron.
- A single 3x3 conv is 3x3, a 5x5 conv is 5x5, but stacking two 3x3 convs gives an effective 5x5 receptive field with fewer parameters than one 5x5 layer.
- Receptive field grows layer by layer: `RF_l = RF_{l-1} + (k_l - 1) * prod(stride_of_all_previous_layers)`.
- Pooling and strided convolutions multiply the growth: they let the network see a large context after only a few stages, which is why deeper stacks of small kernels beat one giant kernel.
- Large receptive fields matter because object classification depends on surrounding context, not just a small patch.
- Theory question twist: dilated convolutions expand the receptive field without losing resolution or adding parameters.
- Interview must-know line: stacking small kernels with intermediate downsampling grows the receptive field cheaply; receptive field = how much global context each neuron can see.

### Q19: What is stride and padding, and how do they change the output size?
**Answer:**
- Stride is how many pixels the filter moves at each step; stride 1 keeps resolution, stride 2 halves it and is a trainable downsampling alternative to pooling.
- Padding adds rows/columns of zeros around the input to control the border behavior and output size.
- Output dimension formula: `out = floor((W - k + 2p) / s) + 1` for input width W, kernel k, padding p, stride s.
```
Input 32x32, kernel 3, stride 1, pad 1  -> out = (32-3+2)/1 + 1 = 32  (same size)
Input 32x32, kernel 3, stride 2, pad 1  -> out = (32-3+2)/2 + 1 = 16  (half size)
Input 224x224, kernel 7, stride 2       -> out = (224-7)/2 + 1 = 109
```
- "Same" padding chooses p so the output spatial size equals the input when stride is 1; "valid" padding uses no padding, shrinking the feature map by k-1 each conv.
- Padding preserves border information (otherwise corners are seen by far fewer filters than the center) — this matters for small images.
- Stride-2 conv at the start of a stage is a standard way to reduce resolution (replaces a pooling layer) while staying fully trainable.
- Interview must-know line: padding protects borders and controls size; stride controls downsampling; both are easy to reason about with the one output-size formula.

### Q20: What does a 1x1 convolution do?
**Answer:**
- A 1x1 convolution is a pointwise linear combination across channels at each spatial location; it does not mix spatial neighbors.
- Purpose 1: channel reduction (bottleneck), e.g., squeeze 256 channels to 64 before an expensive 3x3 conv — this is the Inception/ResNet trick that cuts flops dramatically.
- Purpose 2: cheap channel mixing — it lets previous spatial features re-combine info across channels with very few parameters.
- Purpose 3: adding depth/non-linearity cheaply: 1x1 conv + ReLU behaves like a tiny MLP applied at every pixel.
- When followed by a non-linearity, a stack of 1x1 + 3x3 effectively increases function capacity per parameter budget.
- In modern nets (ResNeXt, MobileNet) 1x1 convs are the workhorses of the "bottleneck" design pattern.
- Interview must-know line: 1x1 conv = learnable channel mixer and dimensionality reducer; it is the core of bottleneck blocks and drives most of the efficiency gains in modern CNNs.

### Q21: What are common data augmentation techniques for image classification?
**Answer:**
- Geometric: random horizontal/vertical flips, rotations (e.g., up to 15 degrees), random crops and resizing, scaling, shearing, and translation; these exploit label-preserving spatial symmetries.
- Photometric: color/contrast/brightness/hue jitter, grayscale or channel shuffles, gaussian blur, sharpening; these mimic imaging-capture variation.
- Advanced/mixing: Cutout / Random Erasing (mask random patches), Mixup (blend two images and their labels), CutMix (paste patch + mix labels) — these were shown to be strong regularizers.
- Test-time augmentation (TTA) applies the same transforms at inference and averages the model's predictions, adding robustness but multiplying inference cost.
- Augmentation increases effective dataset size and forces invariance to the transforms, directly reducing overfitting on small datasets.
- Critical rule: augmentations must stay label-preserving; e.g., vertical flips are dangerous for digits or text, 90-degree rotations break "up-is-up" semantics.
- Modern practice: use strong augmentation (RandAugment/AutoAugment search schedules) so the network learns robust features without manual tuning.
- Interview must-know line: augmentation = label-preserving transformations that expand effective data and teach invariance, with Mixup/CutMix as today's strongest drop-in regularizers.

### Q22: What is transfer learning and when would you use it instead of training from scratch?
**Answer:**
- Transfer learning starts from weights already trained on a large source dataset (ImageNet, JFT, self-supervised CLIP) and adapts them to your smaller target task.
- Two strategies: feature extraction — freeze the frozen backbone and train only the new classifier head; and fine-tuning — unfreeze part/all of the backbone and train with a small learning rate.
- It is indicated for small target datasets, medical/imbalanced domains, limited GPU/compute budgets, and any task whose features overlap with the source (edges, textures, object parts).
- Typical recipe: pretrained backbone (torchvision/weights), swap the last fully-connected layer for your class count, train head first, then optionally fine-tune the top conv blocks at lr 10-100x lower than the head.
- When NOT to use: target domain completely unlike the source (e.g., x-rays vs natural photos where features differ), or when you have huge data and compute, where from-scratch training can match or beat pretrained.
- Common pitfalls: forgetting to freeze/unfreeze correctly, training the new head at full lr and destroying the pretrained weights, or choosing a backbone far bigger than the task needs.
- Interview must-know line: transfer learning reuses generic features from massive pretraining to make small datasets tractable; use feature extraction first, fine-tune with a small lr only if the domain differs.

---

## RNN & Sequence Modeling (4 Questions)

### Q23: Explain the LSTM gates and why they fix the vanishing gradient problem.
**Answer:**
- LSTM = long short-term memory; the key insight is a cell state `c_t`, a memory highway that runs horizontally through time with only linear/additive operations.
- Forget gate: `f_t = sigmoid(W_f*[h_{t-1}, x_t] + b_f)`, decides how much of the old cell state to keep (1 keep, 0 erase).
- Input gate: `i_t = sigmoid(W_i*[h_{t-1}, x_t] + b_i)` selects what new candidate information `c_tilde_t = tanh(W_c*[h_{t-1}, x_t] + b_c)` should be written.
- Cell update is the additive step: `c_t = f_t * c_{t-1} + i_t * c_tilde_t`; because `c` is copied plus a controlled addition rather than overwritten by a matrix multiplication, the gradient accumulates rather than vanishing.
- Output gate: `o_t = sigmoid(W_o*[h_{t-1}, x_t] + b_o)` decides what part of the cell state to expose: `h_t = o_t * tanh(c_t)`.
- The gate activations are sigmoid (0..1, interpolating) while candidate and output use tanh (-1..1, keeping values in a expressive range).
- Compact reference:
```
f_t = sig(W_f * [h_{t-1}, x_t] + b_f)    # what to forget
i_t = sig(W_i * [h_{t-1}, x_t] + b_i)    # what new info to write
c~  = tanh(W_c * [h_{t-1}, x_t] + b_c)   # new candidate memory
c_t = f_t * c_{t-1}  +  i_t * c~          # updated cell state
o_t = sig(W_o * [h_{t-1}, x_t] + b_o)    # what to expose
h_t = o_t * tanh(c_t)                    # output hidden state
```
- Interview must-know line: the cell state provides an additive path through time with gated writes and reads, so error signals can flow back over many timesteps without being multiplied down to zero.

### Q24: What is a GRU and how does it compare to an LSTM?
**Answer:**
- GRU (gated recurrent unit) also uses gates to control memory flow but collapses the concepts: only two gates, update gate `z_t` and reset gate `r_t`.
- Reset gate decides how much of the past hidden state to forget when computing the new candidate `h_tilde_t = tanh(W*[r_t * h_{t-1}, x_t])`.
- Update gate blends the old and the new hidden state directly: `h_t = (1 - z_t)*h_{t-1} + z_t * h_tilde_t`.
- It has no separate cell state — the hidden state itself is the memory — which means fewer parameters and roughly 25% fewer matrix multiplications than an LSTM, so it trains faster on small data.
- Empirically GRU and LSTM performance is close on many tasks; LSTM is sometimes preferred where you want explicit long-range memory control, GRU where you want speed.
- Both solve the vanishing gradient via additive gated memory; neither solves the difficulty of truly long sequences (hundreds of steps) as well as attention does.
- Interview must-know line: GRU = simplified LSTM with two gates (update, reset) and no cell state — cheaper and often equally accurate, favored for efficiency.

### Q25: Why do plain RNNs suffer from vanishing gradients?
**Answer:**
- A vanilla RNN updates recursively: `h_t = f(W_h*h_{t-1} + W_x*x_t + b)`, so the gradient for early steps is backpropagated through T applications of the same weight matrix `W_h`.
- By the chain rule the gradient multiplier is proportional to `(W_h^T)^T`; if the eigenvalues of `W_h` are smaller than 1 the product decays exponentially (vanishing), larger than 1 it explodes.
- Backpropagation through time (BPTT) is exactly backprop unrolled over the sequence — deep in time instead of deep in layers — so it inherits every product-of-Jacobians problem.
- Result: the RNN cannot learn dependencies spanning more than ~10-20 timesteps; long-range context is effectively invisible.
- Practical fixes: LSTM/GRU gated additivity, truncating BPTT to a window, gradient clipping for the exploding direction, orthonormal init of `W_h`, and residual/leaky connections.
- The model-level answer: sequence modeling eventually shifted to attention/transformers, because attention gives a direct path between every pair of positions instead of a chain through the hidden state.
- Interview must-know line: BPTT multiplies the same recurrent matrix across all timesteps, so the gradient either vanishes or explodes; gating breaks the multiplicative chain.

### Q26: How do you handle variable-length sequences in practice?
**Answer:**
- Padding: pad shorter sequences to a fixed max length within the batch, then use attention masks so padding tokens contribute nothing to attention, loss, or normalization.
- Truncation: cap sequences longer than a threshold (truncate from the end for classification heads, or truncate from the front for generation-style tasks where the start matters less).
- Masked loss: when computing cross-entropy, ignore positions beyond the true sequence length so padding does not inflate or distort the average loss.
- Dynamic/len-sorted batching: sort sequences by length and group similar lengths so each batch has minimal padding waste (common in seq2seq training pipelines).
- PackedSequence in PyTorch runs RNNs without processing padding tokens, saving compute (though the recent torch versions are more efficient with masked attention).
- For transformer models, `attention_mask`/`padding_mask` is the canonical tool, and position granularity is handled by the model itself.
- Interview must-know line: pad + mask is the standard recipe; masks stop padding tokens from affecting attention and loss, and length-bucketed batching limits wasted compute.

---

## Vision & Practice (4 Questions)

### Q27: Walk me through how a trained CNN predicts on a brand-new image.
**Answer:**
- Preprocessing: the input must match training-time preprocessing exactly — resize to the model's input size, convert to the model's channel order, and normalize with the same mean/std (or the model's own normalization transform).
- The image becomes a tensor of shape `(1, C, H, W)` (batch of 1) and is moved to the same device as the model.
- Forward pass: the conv stack maps it to feature maps, downsampling stages grow receptive field while channels deepen; the head (global pooling + FC or flatten + FC) produces a logits vector of length = number of classes.
- Softmax converts logits to class probabilities; `argmax` picks the predicted class.
- The model must be in eval mode (`model.eval()`) so that dropout is off and BatchNorm uses running statistics — putting a trained model in train mode silently corrupts its predictions.
- Interpretation: Grad-CAM or attribution methods backpropagate the predicted class score to find which input regions drove the decision.
- Interview must-know line: predict = preprocess identically to training, run inference in eval mode, softmax-argmax over logits; the network is a fixed feature extractor + linear decision plane.

### Q28: What are the steps to train a neural network from scratch?
**Answer:**
- Step 1 — data: split into train/val/test respecting class balance and no leakage (e.g., no duplicates across splits); inspect a few batches visually.
- Step 2 — preprocessing: normalize features/inputs (mean/std), compute augmentation policy for train only, and never let val/test transforms include augmentation.
- Step 3 — model: define architecture in PyTorch, choose loss (CrossEntropy for classification, MSE for regression), and initialize.
- Step 4 — optimizer: pick SGD+ momentum or Adam, set lr with a schedule (warmup + decay), add weight decay; define a checkpointing strategy.
- Step 5 — loop: for each epoch, mini-batch forward -> loss -> `backward()` -> `optimizer.step()` -> `zero_grad()`, and log train loss/accuracy; after the epoch, evaluate val loss and metrics.
- Step 6 — debugging: overfit a single batch first (loss must reach ~0), then watch val vs train curves to diagnose underfitting (more capacity/lr) or overfitting (regularization/augmentation).
- Step 7 — finishing: keep the best-val checkpoint, run it once on the test set, and report balanced metrics (precision/recall/F1) plus confusion matrix for imbalanced data.
- Canonical training loop:
```python
opt = torch.optim.AdamW(model.parameters(), lr=1e-3, weight_decay=1e-4)
for x, y in loader:
    x, y = x.to(device), y.to(device)
    opt.zero_grad()
    loss = criterion(model(x), y)
    loss.backward()
    torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
    opt.step()
```
- Interview must-know line: the discipline is a tight loop — overfit one batch, then use train/val curve divergence to decide between capacity, learning-rate, and regularization changes.

### Q29: What is `nn.Module` in PyTorch and how do you define a custom model?
**Answer:**
- `nn.Module` is the base class for all neural network components; every layer, block, and model subclasses it, and it provides parameter tracking, `.to(device)`, `.train()/.eval()`, and state_dict save/load.
- Submodules assigned in `__init__` are registered automatically; their parameters are discovered by `.parameters()`, and gradients flow through them without any extra bookkeeping.
- The required override is `forward(x)`, which defines the data flow; calling `model(x)` (not `model.forward(x)`) runs the module and handles hooks, so always use the call form.
- Example skeleton:
```python
import torch.nn as nn

class MLP(nn.Module):
    def __init__(self, in_dim=784, h=128, out=10):
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(in_dim, h), nn.ReLU(),
            nn.Linear(h, out))
    def forward(self, x):
        return self.net(x)
```
- Non-parameter buffers (running stats, masks) should be registered with `register_buffer` so they move with the module and appear in `state_dict`.
- `nn.Sequential`, `nn.ModuleList`, and `nn.ModuleDict` provide structured ways to hold ordered/collections of sublayers, with ModuleList resisting accidental re-registration bugs.
- Saving: `torch.save(model.state_dict(), path)`; loading: `model.load_state_dict(torch.load(path))` and remember to call `.eval()` before inference.
- Interview must-know line: extend `nn.Module`, define parameters/submodules in `__init__`, implement `forward`, and always invoke via `model(x)`.

### Q30: What are the most common bugs when training deep networks?
**Answer:**
- Forgetting `model.train()` vs `model.eval()`: dropout/BatchNorm behave differently, and using the wrong mode silently degrades or even breaks training/inference.
- Forgetting `optimizer.zero_grad()`: gradients accumulate across batches, producing nonsense updates that "train" yet never converge cleanly.
- Device mismatch: tensors stranded on CPU while the model is on GPU (or vice versa) raises cryptic errors; centralize `device` and move both model and inputs to it.
- Missing/incorrect normalization: training on normalized inputs but forgetting the same mean/std at inference changes the distribution and collapses accuracy.
- Floating-point issues: not enabling `amp`, using float32 where fp16 required, or NaN from exploding grads — clip gradients when loss turns into NaN repeatedly.
- Silent label problems: class imbalance treated with plain accuracy, label leaks in augmentations (e.g., crop transforms changing the label), or shuffle=False in DataLoader.
- Using the wrong loss: sigmoid + BCELoss given raw logits instead of `BCEWithLogitsLoss`, or softmax inside a CrossEntropyLoss (which does it internally).
- Debugging discipline that catches all of these: overfit one batch to ~0 loss first, then check gradient norms, then watch the val curve.
- Interview must-know line: most deep learning bugs are silent state mismatches — train/eval mode, gradient accumulation, device placement, and normalization consistency.

---