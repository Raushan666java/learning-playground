# Deep Learning & PyTorch — Interview Q&A

## Q1: Explain backpropagation in simple terms
**A**: Backpropagation computes gradients of the loss with respect to every weight by applying the chain rule from output layer back to input. The forward pass computes predictions and loss; the backward pass propagates error signals through each operation stored in the computational graph. Gradients are then used by the optimizer to update weights in the direction that reduces loss.

```python
loss = criterion(output, target)
loss.backward()          # populates .grad on every tensor with requires_grad=True
optimizer.step()         # w = w - lr * w.grad
optimizer.zero_grad()    # reset gradients before next step
```

## Q2: What's the difference between a CNN and an RNN?
**A**: CNNs apply learnable convolutional filters to capture local spatial patterns (edges, textures) using parameter sharing and local receptive fields — ideal for images and grid-structured data. RNNs process sequences step-by-step, maintaining a hidden state that carries information forward — ideal for text, time series, and audio. CNNs are parallelizable; RNNs are inherently sequential, though LSTMs/GRUs mitigate vanishing gradients in long sequences.

## Q3: What is transfer learning and when would you use it?
**A**: Transfer learning takes a pre-trained model (e.g., ResNet50 on ImageNet, BERT on Wikipedia) and adapts it to a new task. Use it when your dataset is small (hundreds not millions of samples), when the source and target domains share low-level features, or to dramatically reduce training time. Strategy: freeze early layers (general features), fine-tune later layers (task-specific features) with a lower learning rate. Two-stage fine-tuning (freeze then unfreeze) is the standard recipe.

## Q4: What does `autograd` do in PyTorch?
**A**: `autograd` is PyTorch's automatic differentiation engine. When you create a tensor with `requires_grad=True` and perform operations, autograd records a directed acyclic graph (DAG) of those operations. Calling `.backward()` traverses this graph in reverse, computing and accumulating gradients on each leaf tensor's `.grad` attribute. The graph is freed after backward pass — call `.retain_graph=True` if you need to backward multiple times. Operations inside `torch.no_grad()` never build the graph, saving memory.

## Q5: What is the vanishing gradient problem?
**A**: In deep networks, gradients shrink exponentially as they propagate backward through many layers because they are multiplied by weights and activation derivatives at each layer. With sigmoid (derivative max 0.25) or tanh (derivative max 1.0 but saturates), gradients become near-zero for early layers, preventing them from learning. Solutions: ReLU activations, batch normalization, skip/residual connections, proper weight initialization (He/Kaiming for ReLU), and LSTM gating for sequences.

## Q6: Explain batch normalization vs layer normalization
**A**: Batch normalization normalizes each feature across the batch dimension — subtract batch mean, divide by batch std, then apply learnable gamma/beta. It accelerates training but depends on batch size and is problematic at inference with batch=1. Layer normalization normalizes across the feature dimension for each sample independently — no dependency on other samples in the batch. Transformers use layer norm; CNNs typically use batch norm. Group norm is a middle ground for small batches.

## Q7: What is dropout and how does it work?
**A**: Dropout randomly sets a fraction p of neuron activations to zero during each training step, preventing co-adaptation of neurons. It acts as an implicit ensemble — training 2^N different sub-networks. At inference, dropout is disabled and activations are scaled by (1-p) to compensate for the missing regularization. In PyTorch: `nn.Dropout(p=0.5)`. Dropout of 0.1-0.3 is common for hidden layers; higher rates (0.5) for large models.

## Q8: How does an LSTM solve the vanishing gradient problem?
**A**: LSTMs introduce a cell state that acts as a "conveyor belt" with only linear interactions (addition, multiplication by gates). The forget gate controls what to discard, the input gate controls what to add, and the output gate controls what to expose. Gradients flow through the cell state with minimal transformation — the forget gate's value close to 1 preserves gradients across many time steps, enabling learning of long-range dependencies.

```python
# LSTM cell equations
f_t = sigmoid(W_f @ [h_{t-1}, x_t] + b_f)    # forget gate
i_t = sigmoid(W_i @ [h_{t-1}, x_t] + b_i)    # input gate
c_tilde = tanh(W_c @ [h_{t-1}, x_t] + b_c)   # candidate
c_t = f_t * c_{t-1} + i_t * c_tilde           # cell state update
o_t = sigmoid(W_o @ [h_{t-1}, x_t] + b_o)    # output gate
h_t = o_t * tanh(c_t)                          # hidden state
```

## Q9: What is the difference between SGD and Adam?
**A**: SGD updates parameters with `w = w - lr * gradient` — same learning rate for all parameters, can be slow to converge and sensitive to learning rate choice. Adam maintains exponential moving averages of both gradients (momentum, beta1=0.9) and squared gradients (RMSProp, beta2=0.999), providing adaptive per-parameter learning rates with bias correction. Adam converges faster but can generalize worse than well-tuned SGD with momentum. AdamW decouples weight decay from the gradient update — the default for Transformer training.

## Q10: How do you prevent overfitting in deep learning?
**A**: Techniques: 1) Data augmentation (flips, crops, color jitter for images; synonym replacement, back-translation for text). 2) Dropout (0.1-0.5). 3) Weight decay (L2 regularization via optimizer). 4) Early stopping — monitor validation loss, stop when it plateaus. 5) Reduce model capacity (fewer layers/parameters). 6) Batch/layer normalization. 7) Use pre-trained models. 8) Label smoothing. Always monitor the train-val loss gap — divergence signals overfitting.

## Q11: What are activation functions and why does vanishing gradient happen?
**A**: Activation functions introduce non-linearity so networks can learn complex mappings. Sigmoid outputs (0,1) but has vanishing gradients at extremes (derivative max 0.25). Tanh outputs (-1,1) and is zero-centered but still saturates. ReLU `max(0,x)` avoids saturation for positive values but suffers from "dying ReLU" (neurons stuck at zero). Leaky ReLU `max(alpha*x, x)` and GELU `x * Phi(x)` are modern alternatives. Softmax converts logits to probabilities for classification.

## Q12: What is the receptive field in CNNs and how does it grow?
**A**: The receptive field is the region of the input image that influences a particular neuron's output. A 3x3 conv has receptive field 3x3. Stacking two 3x3 convs gives 5x5 — two 3x3 layers have fewer parameters than one 5x5 but the same receptive field. Using stride-2 pooling or strided convolution doubles the effective receptive field. Dilated (atrous) convolutions expand the receptive field without increasing parameters: rate=2 in a 3x3 kernel covers a 5x5 area. ResNet and EfficientNet use global average pooling to achieve full-image receptive fields.

## Q13: Explain common weight initialization strategies
**A**: Zero initialization breaks symmetry — all neurons learn the same thing. Random initialization (Xavier/Glorot) uses `std = sqrt(2 / (fan_in + fan_out))` — suitable for tanh/sigmoid. He/Kaiming initialization uses `std = sqrt(2 / fan_in)` — designed for ReLU (accounts for half the neurons being zero). In PyTorch: `nn.init.kaiming_normal_(layer.weight, mode='fan_in', nonlinearity='relu')`. Bad initialization causes exploding/vanishing activations before any training happens.

```python
import torch.nn as nn
def init_weights(m):
    if isinstance(m, nn.Conv2d):
        nn.init.kaiming_normal_(m.weight, nonlinearity='relu')
    elif isinstance(m, nn.Linear):
        nn.init.xavier_uniform_(m.weight)
model.apply(init_weights)
```

## Q14: How do learning rate schedules help training?
**A**: A fixed learning rate is suboptimal — large LR early helps exploration, small LR late enables fine convergence. Common schedules: StepLR (decay by gamma every N epochs), CosineAnnealing (smooth cosine decay to min LR), Warmup + Cosine (linear warmup for first few epochs then cosine decay — critical for Transformer training). ReduceLROnPlateau decays when validation loss stalls. One-cycle policy (super-convergence) ramps up then down within one cycle.

## Q15: What are the key differences between GPT and BERT architectures?
**A**: BERT is an encoder-only Transformer: bidirectional self-attention, trained with masked language modeling (predict 15% masked tokens) and next-sentence prediction. GPT is a decoder-only Transformer: causal (masked) self-attention, trained autoregressively to predict the next token. BERT excels at understanding (classification, NER, QA). GPT excels at generation (text completion, dialogue). GPT uses positional encodings but BERT uses segment embeddings to distinguish sentence pairs.

## Q16: How do you debug a deep learning model that isn't learning?
**A**: 1) Overfit a tiny batch (5-10 samples) first — if it fails, the model/code has bugs. 2) Check loss at initialization — should be `log(num_classes)` for cross-entropy. 3) Visualize gradients: if near zero, check for vanishing gradients; if exploding, reduce LR or add clipping. 4) Print tensor shapes at each layer for dimension mismatches. 5) Reduce learning rate by 10x. 6) Check data pipeline — are labels correct, are inputs normalized? 7) Try a simpler model as baseline.

## Q17: What is a tensor and how do shapes flow through a network?
**A**: A tensor is a multi-dimensional array — 0D=scalar, 1D=vector, 2D=matrix, 3D=batch of matrices. In a CNN: input `(B, C, H, W)` -> conv layers preserve spatial dims (with padding) or halve them (with stride 2) -> flatten or global average pool -> linear -> `(B, num_classes)`. In a Transformer: input `(B, seq_len, d_model)` -> self-attention (same shape) -> FFN (same shape) -> output. Shape mismatches are the most common bug in DL.

## Q18: What is the difference between CNN pooling and strided convolution?
**A**: Max pooling slides a window and takes the maximum value — provides translational invariance and reduces spatial dimensions without learnable parameters. Average pooling takes the mean — smoother downsampling. Strided convolution (stride=2) learns the downsampling operation — can be more flexible than fixed pooling but has more parameters. Modern architectures (ResNet, EfficientNet) prefer strided convolution or average pooling over max pooling. Global average pooling reduces each feature map to a single value for the final classification layer.

## Q19: What is a loss function, and why cross-entropy for classification but MSE for regression?
**A**: The loss quantifies the disagreement between predictions and targets, and its gradients drive learning. Cross-entropy `-sum(y * log(y_hat))` pairs with softmax and yields a gradient `(p - y)` proportional to the prediction error — a confidently wrong softmax prediction still gets a strong gradient. MSE on classification probabilities saturates when the softmax is confident-but-wrong, stalling learning. MSE (or MAE/Huber) is natural for regression. Focal loss reweights cross-entropy to down-weight easy examples when classes are imbalanced.

```python
# Gradient of CE + softmax is simply (p - y)
# p = softmax(logits), y = one-hot target
# dL/dz = p - y   <- no 1/p saturation like MSE on probabilities
```

## Q20: What is the difference between an epoch, a batch, and an iteration?
**A**: An epoch is one full pass over the training set. A batch is the subset of samples used for one gradient update. An iteration is a single optimizer step, so steps-per-epoch = ceil(num_samples / batch_size). More epochs mean longer training and risk overfitting if validation loss plateaus or rises. Larger batches give smoother, more stable updates but use more memory and can hurt generalization if extreme.

## Q21: What is data augmentation and what are common approaches per modality?
**A**: Augmentation generates varied views of training data to act as implicit regularization and improve generalization. Images: random flips, rotations, crops, color jitter, Cutout, RandAugment, and Mixup/CutMix. Text: synonym replacement, random word dropout, back-translation. Audio: speed perturbation, background noise, SpecAugment masking. Apply augmentation on the fly in the data loader — augmenting offline duplicates files and risks augmenting validation samples.

## Q22: What is gradient clipping and when do you need it?
**A**: Gradient clipping caps the magnitude of gradients before the optimizer step (`torch.nn.utils.clip_grad_norm_`). It is needed when gradients explode — visible as loss jumping to NaN — which is common in RNNs, Transformers, and high learning rates. Global norm clipping scales all parameters uniformly when their shared norm exceeds the threshold (e.g., 1.0), preserving gradient direction. It stabilizes training but treats a symptom: also reduce the learning rate and fix initialization.

## Q23: How do batch size and learning rate interact?
**A**: Larger batches have lower gradient variance, so you can raise the learning rate — the linear scaling rule says if you double the batch size, double the learning rate (with warmup for very large batches). Smaller batches give noisier updates that can act as implicit regularization and sometimes generalize better. Huge batches tend to converge to sharp minima with worse test performance unless paired with LR warmup and a cosine schedule. Rule of thumb: after changing batch size, re-tune the LR rather than assuming it transfers.

## Q24: How do you handle class imbalance in deep learning?
**A**: Use weighted cross-entropy with class weights inversely proportional to frequency, oversample the minority class per batch, or apply focal loss which down-weights well-classified examples so training focuses on the hard minority. Also augment the minority class and monitor PR-AUC instead of accuracy. A practical two-stage recipe is to pretrain on a balanced sampling then fine-tune on the true distribution, and tune the decision threshold on validation PR curves.

## Q25: Why use a CNN instead of an MLP for images?
**A**: CNNs exploit spatial locality and translation invariance through weight sharing — the same small kernels slide over the whole image — so a conv layer has orders of magnitude fewer parameters than a fully-connected layer on flattened pixels. An MLP treats every pixel as an independent feature with no notion of neighborhoods, so translating an object by one pixel produces a completely different input. Pooling adds invariance, and stacked convolutions grow the receptive field. For modern work, start with a pretrained backbone (ResNet/EfficientNet/ViT) and fine-tune.

## Q26: Why is dropout disabled during inference and what happens if you forget?
**A**: Dropout is a training-only regularizer — at inference, all neurons must be active to produce deterministic, reproducible outputs. In PyTorch, `model.eval()` disables dropout and switches batch norm to running statistics. If you forget, predictions become non-deterministic (different each forward pass) and outputs are scaled down by the dropout probability, degrading accuracy. Always call `model.eval()` before inference and `model.train()` before training.

```python
model.eval()
with torch.no_grad():
    output = model(x)  # dropout disabled, batch norm uses running stats
```

## Q27: What are best practices for weight initialization in deep networks?
**A**: Zero initialization breaks symmetry (all neurons learn the same thing). Xavier/Glorot (`std = sqrt(2 / (fan_in + fan_out))`) is ideal for sigmoid and tanh activations. He/Kaiming (`std = sqrt(2 / fan_in)`) is designed for ReLU — accounts for the fact that half the neurons output zero. Initialize bias to zero. For residual networks, the last layer in each residual block should be initialized with a small scale (e.g., 0.01) so the block starts as an identity mapping. Bad initialization can prevent training entirely before a single gradient is computed.

```python
import torch.nn as nn
def init_weights(m):
    if isinstance(m, nn.Conv2d):
        nn.init.kaiming_normal_(m.weight, nonlinearity='relu')
    elif isinstance(m, nn.Linear):
        nn.init.xavier_uniform_(m.weight)
        nn.init.zeros_(m.bias)
model.apply(init_weights)
```

## Q28: When and why should you use a learning rate warmup?
**A**: Warmup linearly increases the learning rate from near zero to the target LR over the first N steps (typically 5-10% of total training). It is critical for Transformer training because: 1) Large batches with high LR cause unstable gradient estimates early in training when the model is still random. 2) Layer normalization statistics are unreliable with small batches of random weights. 3) Pre-trained models may have large gradients on new task heads. After warmup, apply cosine decay or step scheduling. The combination of warmup + cosine is the standard recipe for training Transformers from scratch or fine-tuning.

```python
from torch.optim.lr_scheduler import LambdaLR
warmup_steps = 500
def lr_lambda(step):
    if step < warmup_steps:
        return step / warmup_steps
    return max(0.0, 1 - (step - warmup_steps) / (total_steps - warmup_steps))
scheduler = LambdaLR(optimizer, lr_lambda)
```

## Q29: What are common data augmentation techniques for images?
**A**: Geometric: random horizontal flips, rotations (±15 degrees), random crops, affine transforms, elastic deformation. Photometric: brightness/contrast/saturation jitter, random erasing (Cutout), Gaussian noise. Advanced: Mixup (blend two images and their labels), CutMix (paste a patch from one image onto another), RandAugment (randomly select and apply N augmentations from a set with magnitude M), AutoAugment (learned augmentation policy). Always ensure augmentations are label-preserving: flipping a cat image still yields a cat label.

```python
from torchvision import transforms
train_transform = transforms.Compose([
    transforms.RandomResizedCrop(224),
    transforms.RandomHorizontalFlip(),
    transforms.ColorJitter(brightness=0.2, contrast=0.2),
    transforms.ToTensor(),
    transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225])
])
```

## Q30: How do you debug a model that is not learning?
**A**: Systematic debugging: 1) Overfit a tiny batch (5-10 samples) — if it fails, the model or loss function has a bug. 2) Check initial loss — for cross-entropy with K classes, it should be approximately ln(K). 3) Visualize gradients — near-zero means vanishing gradients; NaN means exploding gradients. 4) Print activations at each layer to catch dead neurons (all-zero outputs). 5) Try a much smaller learning rate (divide by 10). 6) Verify data pipeline — are labels correct? Are inputs normalized? 7) Remove augmentation and regularization to isolate the issue. 8) Start with a simpler model (linear baseline) to confirm the data is learnable.

## Q31: What is a residual connection and why is it important?
**A**: A residual (skip) connection adds the input of a layer directly to its output: `output = F(x) + x`. This lets gradients flow directly through the identity path, bypassing potentially many layers. It solves the degradation problem — without skip connections, accuracy saturates or degrades as depth increases because deeper networks are harder to optimize. ResNets showed that networks with 100+ layers could be trained effectively. The skip connection means each layer only needs to learn the residual (the difference from the identity), which is easier than learning the full mapping. This is now standard in Transformers (residual connections around attention and FFN) and modern CNNs.

```python
class ResBlock(nn.Module):
    def __init__(self, channels):
        super().__init__()
        self.conv1 = nn.Conv2d(channels, channels, 3, padding=1)
        self.conv2 = nn.Conv2d(channels, channels, 3, padding=1)
    def forward(self, x):
        residual = x
        out = F.relu(self.conv1(x))
        out = self.conv2(out)
        return F.relu(out + residual)  # skip connection
```

## Q32: What is label smoothing and when should you use it?
**A**: Label smoothing replaces hard labels (one-hot: [0, 0, 1, 0]) with soft labels (e.g., [0.025, 0.025, 0.9, 0.025]) by distributing a small epsilon of probability to non-target classes. It prevents the model from becoming overconfident, improves calibration (predicted probabilities match actual accuracy), and acts as a regularizer. Particularly useful for: large classification problems, noisy labels (soft labels are less sensitive to label errors), and knowledge distillation (the teacher provides soft targets). In PyTorch: `nn.CrossEntropyLoss(label_smoothing=0.1)`.

```python
criterion = nn.CrossEntropyLoss(label_smoothing=0.1)
loss = criterion(logits, labels)  # smoothed cross-entropy
```

## Q33: What is mixed-precision training and why use it?
**A**: Mixed-precision training uses FP16 (half-precision) for forward and backward passes while keeping a FP32 master copy of weights for updates. Benefits: 2x less memory, 2-3x faster training on Tensor Cores (NVIDIA V100/A100/H100). The loss scaling trick multiplies the loss by a large factor (e.g., 1024) before backward pass to prevent FP16 underflow in gradients, then scales gradients back down before the optimizer step. In PyTorch: `torch.cuda.amp.autocast()` and `GradScaler`. Modern Transformers and vision models almost always use mixed precision for efficiency.

```python
scaler = torch.cuda.amp.GradScaler()
with torch.cuda.amp.autocast():
    output = model(input)
    loss = criterion(output, target)
scaler.scale(loss).backward()
scaler.step(optimizer)
scaler.update()
```

## Q34: What is the difference between model.train() and model.eval() in PyTorch?
**A**: `model.train()` enables training-specific behavior: dropout randomly zeroes activations, batch normalization uses batch statistics, and other training-only layers behave accordingly. `model.eval()` switches to inference mode: dropout is disabled (all neurons active), batch normalization uses running mean/variance accumulated during training, and deterministic behavior is ensured. Always call `model.eval()` before validation/inference and `model.train()` before training. Forgetting this switch is one of the most common bugs — it causes non-deterministic outputs and incorrect batch norm statistics, leading to misleading evaluation metrics.

```python
# Training loop
model.train()
for batch in train_loader:
    loss = criterion(model(batch.x), batch.y)
    loss.backward()
    optimizer.step()
    optimizer.zero_grad()

# Evaluation loop
model.eval()
with torch.no_grad():
    for batch in val_loader:
        predictions = model(batch.x)  # deterministic, no dropout
```

---

## Common Mistakes

- **Forgetting `optimizer.zero_grad()`**: Gradients accumulate across batches by default in PyTorch, causing incorrect updates. Always zero them before `.backward()`.
- **Using dropout at inference time**: Dropout must be disabled during evaluation — call `model.eval()` and use `torch.no_grad()`.
- **Not normalizing input data**: CNNs and MLPs converge much faster with normalized inputs (mean 0, std 1) or at least scaled to [0,1].
- **Using ReLU without checking for dying neurons**: If a neuron's input is always negative, ReLU outputs 0 and gradients never flow. Use Leaky ReLU or check activation statistics.
- **Training with batch_size=1**: Batch norm statistics become noisy, gradients are unreliable, and GPU utilization is poor. Use at least 32.
- **Ignoring the learning rate**: It is the single most important hyperparameter. A wrong LR can make a model appear broken when it is just poorly configured.
- **Not using `model.eval()` for validation**: Batch norm and dropout behave differently in train vs eval mode. Evaluating in train mode gives misleading metrics.
- **Copying weights between models without matching architecture**: Layer names, shapes, and parameter counts must match exactly when loading checkpoints.
- **Using softmax + CrossEntropyLoss together**: `nn.CrossEntropyLoss` already applies softmax internally. Passing softmax output double-applies it, squeezing gradients.
- **Not shuffling training data**: Without shuffling, the model sees data in the same order every epoch, leading to poor convergence and biased gradient estimates.
- **Forgetting to set a random seed**: Results are not reproducible without fixing seeds for Python, NumPy, and PyTorch. Set `torch.manual_seed()`, `np.random.seed()`, and `random.seed()`.
- **Not checking tensor device placement**: Mixing CPU and GPU tensors causes silent errors or crashes. Always verify with `tensor.device` before operations.
- **Using too large a learning rate from the start**: Can cause loss to explode immediately. Use warmup or start small and increase.

## Q35: What is a Vision Transformer (ViT) and how does it differ from CNNs?
**A**: ViT splits an image into fixed-size patches (e.g., 16x16), linearly embeds each patch, adds positional embeddings, and processes the sequence through a standard Transformer encoder. Unlike CNNs, ViT has no built-in inductive bias for spatial locality or translation invariance — it learns these from data. With sufficient pre-training data (JFT-300M+), ViT matches or exceeds CNNs. Advantages: captures long-range dependencies from the first layer, scales well with compute, and can leverage Transformer infrastructure. Disadvantages: requires more data than CNNs (no inductive bias), patch-based input loses fine-grained spatial resolution. Hybrid approaches (CNN feature extractor + Transformer) combine the best of both.

```python
# ViT patch embedding
class PatchEmbedding(nn.Module):
    def __init__(self, img_size=224, patch_size=16, in_channels=3, embed_dim=768):
        super().__init__()
        self.num_patches = (img_size // patch_size) ** 2
        self.proj = nn.Conv2d(in_channels, embed_dim, kernel_size=patch_size, stride=patch_size)
    def forward(self, x):
        x = self.proj(x)  # (B, embed_dim, H/P, W/P)
        x = x.flatten(2).transpose(1, 2)  # (B, num_patches, embed_dim)
        return x
```

## Q36: What is the difference between eager and lazy execution in deep learning frameworks?
**A**: Eager execution (PyTorch default) evaluates operations immediately as they are called — each line runs and returns a result. This makes debugging straightforward (you can print tensors, use standard Python control flow) but sacrifices some optimization opportunities. Lazy/graph execution (TensorFlow 1.x, TorchScript) builds a computation graph first, then executes it all at once. The graph enables optimizations: operator fusion, memory reuse, and distributed execution. PyTorch bridges this with `torch.jit.script` and `torch.jit.trace` for deployment. TensorFlow 2.x uses `tf.function` to trace Python code into a graph. For training, graph execution is generally faster; for debugging, eager is far more convenient.

## Q37: How does mixed precision training affect model convergence and what are its tradeoffs?
**A**: Mixed precision (FP16 forward/backward, FP32 master weights) typically converges to the same accuracy as FP32 within 0.1-0.5% on most benchmarks. Tradeoffs: 1) Speed: 2-3x faster on Tensor Cores (V100/A100/H100). 2) Memory: ~50% less for activations, enabling larger batch sizes. 3) Risk: FP16 underflow in gradient computation — mitigated by loss scaling. 4) Numerical stability: some operations (layer norm, softmax) still require FP32. 5) Quality: on tasks requiring extreme numerical precision (certain scientific computing), FP16 may degrade results. For 95% of deep learning tasks, mixed precision is a free lunch — enable it by default.

## Q38: What is knowledge distillation in the context of deep learning?
**A**: Knowledge distillation trains a smaller "student" model to mimic a larger "teacher" model. The teacher's soft probability outputs (at high temperature) contain more information than hard labels — they reveal inter-class relationships ("this image is 70% cat, 20% dog, 10% rabbit" vs just "cat"). The student learns from both the hard labels and the teacher's soft distributions via a weighted combination of cross-entropy and KL-diverence losses. Applications: compressing BERT to DistilBERT (66M params, 97% performance), compressing ResNet to smaller architectures, and on-device deployment where model size and latency matter.

```python
def distillation_loss(student_logits, teacher_logits, labels, T=2.0, alpha=0.5):
    soft_loss = F.kl_div(
        F.log_softmax(student_logits / T, dim=-1),
        F.softmax(teacher_logits / T, dim=-1),
        reduction='batchmean'
    ) * (T ** 2)
    hard_loss = F.cross_entropy(student_logits, labels)
    return alpha * soft_loss + (1 - alpha) * hard_loss
```

## Q39: How do you choose between CNN, RNN, Transformer, and MLP for a given problem?
**A**: CNN: spatial/grid data (images, spectrograms, time series with local patterns). RNN/LSTM: sequential data where order matters and long-range dependencies exist (text, time series, audio). Transformer: any sequence data with long-range dependencies; parallelizable, dominant for NLP and increasingly for vision. MLP: tabular data, simple classification/regression with fixed-size inputs. Rules of thumb: start with MLP for tabular data, CNN for images, Transformer for text. Use RNNs only when you need online/streaming processing or when Transformers are too expensive. For time series, try XGBoost with features first — it often beats deep learning.

## Q40: What is a GAN and how does it differ from other generative models?
**A**: A Generative Adversarial Network (GAN) trains two networks in competition: a generator that creates fake samples and a discriminator that distinguishes real from fake. The generator learns to produce increasingly realistic outputs as the discriminator improves. Training is unstable — mode collapse (generator produces limited variety), vanishing gradients (discriminator too strong), and non-convergence are common. Alternatives: VAEs (stable training, lower sample quality), diffusion models (state-of-the-art quality, slower sampling), and autoregressive models (GPT-style, exact likelihood). GANs excel at image synthesis, style transfer, and super-resolution but have been largely superseded by diffusion models for high-fidelity generation.

## Q41: What is sequence-to-sequence (seq2seq) modeling?
**A**: Seq2seq maps an input sequence to an output sequence — the encoder processes the source and the decoder generates the target. The encoder summarizes the input into a context representation; the decoder uses it (plus attention over all encoder states) to produce the output one token at a time. Applications: machine translation, text summarization, speech recognition, and chatbots. Original seq2seq used LSTMs (Sutskever 2014); modern versions use Transformers (T5, BART, mT5). The decoder is autoregressive — it consumes its own previous outputs. Beam search or sampling control the decoding. Seq2seq models are the foundation of generation tasks where input and output differ in structure.

## Q42: What is the difference between instance segmentation, semantic segmentation, and object detection?
**A**: Object detection localizes objects with bounding boxes and class labels. Semantic segmentation labels every pixel with a class but does not distinguish separate instances of the same class (two overlapping cars are one "car" region). Instance segmentation does both — labels every pixel AND distinguishes individual objects (car 1 vs car 2). Architectures: detection uses YOLO, Faster R-CNN; semantic segmentation uses U-Net, DeepLab; instance segmentation uses Mask R-CNN. Metrics: detection uses mAP (mean average precision); segmentation uses mIoU (mean intersection over union). AI engineers working on computer vision pipelines need to distinguish these tasks to pick the right model and evaluation.

## Q43: What are pretrained models and how do you load them in PyTorch?
**A**: Pretrained models come from large-scale training (ImageNet for vision, Wikipedia + books for language) and are fine-tuned for downstream tasks. In PyTorch, torchvision provides pretrained ResNet, EfficientNet, ViT, etc.; transformers provides BERT, GPT, T5. Loading: `ResNet50(weights=ResNet50_Weights.IMAGENET1K_V2)`. Best practices: 1) Freeze the backbone initially and only train the new head. 2) Use a lower learning rate for the pretrained layers. 3) Normalize inputs using the same statistics the model was trained with. 4) For transfer learning, know whether the task is similar to the source (cat classification -> dog classification; little fine-tuning needed) or different (ImageNet -> medical imaging; more fine-tuning). Pretrained models dramatically reduce training data and time for small datasets.

## Q44: What is tensor parallelism and how does it differ from data parallelism?
**A**: Data parallelism (DDP) replicates the full model on each GPU, splits the batch, and synchronizes gradients — model must fit on one GPU. Tensor parallelism splits the model's layers across GPUs — each GPU holds a slice of the weights and activations, and they communicate during forward/backward (used for models too large for one GPU). Pipeline parallelism splits layers across GPUs in sequence — GPU 1 runs layers 1-4, GPU 2 runs 5-8. For training large LLMs (70B+), all three are combined (DeepSpeed, Megatron-LM). Tensor parallelism adds communication overhead (all-reduce per layer); data parallelism adds gradient sync per step. The right strategy depends on model size vs GPU memory.

## Q45: How do you choose the batch size given limited GPU memory?
**A**: Start with the model's requirements and work backward. Formula for training memory: params (+ optimizer states: 2x params for Adam) + activations (~10-20x params, varies) + gradient buffers. If the model needs 1GB and your GPU has 16GB usable, activations and optimizer states consume the rest. If your desired batch size exceeds memory: 1) Use gradient accumulation — fake a large batch with multiple small steps. 2) Reduce activation memory — gradient checkpointing recomputes activations in backward (saves memory, costs compute). 3) Use mixed precision — halves activation memory. 4) Use a smaller model or quantization. 5) Increase the number of GPUs. The "linear scaling rule": if you double the batch size, double the learning rate (with warmup).

## Q46: What is the difference between object detection and image classification?
**A**: Classification labels the entire image with one or more classes — a model predicts "cat" for an image containing a cat. Object detection localizes and classifies each object with bounding boxes — it predicts "cat: [x1, y1, x2, y2], dog: [x3, y3, x4, y4]" for an image with both. Detection is more complex: it must find objects against backgrounds, handle multiple instances, and output precise coordinates. Architectures: classification uses a backbone + global pooling + classifier; detection uses a backbone + region proposal/regression head (Faster R-CNN, YOLO). Metrics: classification uses top-1 accuracy; detection uses mAP (mean average precision over IoU thresholds). For AI engineers, the key distinction is whether the task needs localization or just labeling.

---

## Practice Problems and Worked Examples

**Problem 1: Your network won't converge — loss stays flat.** Diagnose it. Worked answer: suspect the optimization setup first: learning rate too high (loss oscillates/diverges) or too low (crawls); data not normalized (features on very different scales); dead ReLUs on high LR; bad weight init; wrong loss for the task. Debug anyway: print loss per batch and gradients (check for vanishing/exploding), use a tiny run on 1-2 batches to verify the model CAN overfit, then gradually increase data. Normalize inputs, use Adam with a modest LR, and add gradient clipping. The "can it overfit one batch?" test isolates code bugs from learning issues fast.

**Problem 2: Design a CNN for a 224x224 image classifier with 10 classes.** Walk through it. Worked answer: 1) inputs normalized per channel; 2) a few conv blocks (conv -> ReLU -> max-pool) learning filters, e.g., 64/128/256 channels with 3x3 kernels; 3) flatten or global-average-pool at the end; 4) dense layers -> softmax for 10 classes; 5) loss = cross-entropy; 6) optimizer Adam, LR ~1e-3 with decay; 7) L2/weight decay + dropout for regularization; 8) evaluate with per-class accuracy and confusion matrix; 9) use a pretrained backbone (ResNet) + fine-tune for real accuracy. Mention kernel size, stride/padding, pooling, and why conv layers beat dense for images (parameter sharing, locality).

**Problem 3: An LSTM generating text keeps repeating the same word.** Fix it. Worked answer: causes — greedy/too-low temperature decoding repeats; model underfit; low diversity in training data. Fixes: increase sampling randomness (temperature ~0.8, top-k/top-p), add a repetition penalty, train longer or on more diverse data, or raise model capacity. Diagnose by checking train loss (still learning? undertrained) vs sampling settings (repetition at quality sampling). In production, nucleus sampling with a repetition penalty is the standard fix.

**Problem 4: Explain how backprop computes gradients in a 2-layer net.** Worked answer: forward pass computes activations a1 = f(W1 x + b1), a2 = f(W2 a1 + b2), and loss L. Backprop: compute dL/da2, then by the chain rule dL/dW2 = (dL/da2)(da2/dW2); pass dL/da1 = (dL/da2)(da2/da1) back through layer 1, then dL/dW1 = (dL/da1)(da1/dW1). In code this is automatic differentiation, but the interview wants to see you understand the chain rule and that each layer receives the gradient of the loss with respect to its input from the layer above.

**Problem 5: Choose an activation function for a regression head vs a classification head.** Worked answer: regression head — linear (identity) activation so outputs are unbounded real values, with MSE loss; classification head (multi-class) — softmax so logits become a probability distribution summing to 1, with cross-entropy loss; binary classification — sigmoid for a probability in (0,1). Hidden layers: ReLU/GELU by default; avoid sigmoid/tanh in deep hidden stacks (vanishing gradients). Matching head activation to task/loss is a common, high-frequency interview distinction.

**Checklist for any deep learning answer:**
- [ ] Did you mention forward pass, loss, backward pass, optimizer in your training loop?
- [ ] Did you address learning rate and normalization as top levers?
- [ ] Did you pick the right loss and head activation for the task?
- [ ] Did you consider regularization (dropout, weight decay, early stopping)?
- [ ] Did you connect the architecture choice to the data type (CNN/images, RNN/sequence, Transformer/text)?

---

## Chapter Quiz (5 MCQ)

**Q1**: Which activation function is most commonly used in modern deep networks to avoid the vanishing gradient problem?

- A) Sigmoid
- B) Tanh
- C) ReLU
- D) Softmax

**Answer: C**

**Q2**: In a CNN with input shape (1, 32, 32), you apply a Conv2d layer with 16 filters of size 3x3, stride 1, padding 1. What is the output shape?

- A) (16, 30, 30)
- B) (16, 32, 32)
- C) (1, 32, 32)
- D) (16, 34, 34)

**Answer: B**

**Q3**: What is the primary advantage of layer normalization over batch normalization?

- A) It is computationally cheaper
- B) It is independent of batch size and works well for sequences
- C) It always gives better accuracy
- D) It does not require learnable parameters

**Answer: B**

**Q4**: You notice your training loss is decreasing but validation loss starts increasing after epoch 10. What should you do?

- A) Increase the learning rate
- B) Add more layers to the model
- C) Apply early stopping or increase regularization
- D) Train for more epochs

**Answer: C**

**Q5**: Which optimizer maintains exponential moving averages of both first and second moments of gradients?

- A) SGD with momentum
- B) RMSProp
- C) Adam
- D) Adagrad

**Answer: C**

**Q6**: Why is dropout disabled during inference?

- A) It speeds up computation
- B) It makes the model deterministic and ensures all neurons contribute
- C) It prevents overfitting during inference
- D) It is only needed for training data

**Answer: B**

**Q7**: What is the primary purpose of a learning rate warmup?

- A) To reduce total training time
- B) To stabilize early training when gradients are noisy or the model is randomly initialized
- C) To increase the final learning rate
- D) To replace the need for batch normalization

**Answer: B**

**Q8**: What does a residual connection do?

- A) Adds regularization to the network
- B) Doubles the number of parameters in a layer
- C) Allows gradients to flow directly through an identity shortcut, bypassing layers
- D) Reduces the learning rate automatically

**Answer: C**

**Q9**: What is the main benefit of mixed-precision training?

- A) It eliminates the need for GPUs
- B) It reduces memory usage and speeds up training on Tensor Cores with minimal accuracy loss
- C) It increases model accuracy
- D) It removes the need for gradient clipping

**Answer: B**

**Q10**: If you forget to call `model.eval()` before validation, what happens?

- A) The model runs faster
- B) Dropout is still active and batch norm uses batch statistics, giving incorrect results
- C) Nothing — it is optional
- D) The model automatically switches to eval mode

**Answer: B**

---

## Summary and Key Takeaways

**The core computation**: training a neural net is a loop of forward pass (compute predictions and loss), backward pass (compute gradients via backpropagation), and an optimizer step (update weights). Backpropagation is just the chain rule applied layer by layer from output to input.

**Architectures cheat-sheet**:
- MLP — dense layers, universal function approximator, baseline for structured data.
- CNN — convolutional filters exploit spatial locality; pooling downsamples; ideal for images.
- RNN/LSTM/GRU — sequential memory for time series and text; suffer from vanishing gradients, mitigated by gating (LSTM/GRU).
- Transformer — self-attention for long-range dependencies, no recurrence. Modern standard for NLP and increasingly vision.

**Optimization essentials**:
- SGD + momentum accelerates and stabilizes. Adam combines adaptive learning rates and momentum; default in most frameworks.
- Learning rate is the most impactful hyperparameter: too high diverges, too low stalls.
- Regularization in deep nets: dropout, weight decay (L2), early stopping, batch norm, data augmentation.
- Use `model.train()` vs `model.eval()` correctly — dropout and batch norm behave differently in each mode.

**Interview one-liners to reuse**:
- "Backprop computes the gradient of the loss w.r.t. each weight via the chain rule."
- "ReLU avoids vanishing gradients for positive inputs but can 'die' (dead neurons); LeakyReLU and GELU fix this."
- "Softmax turns logits into a probability distribution for classification."
- "Cross-entropy loss measures the difference between predicted and true distributions."
- "A CNN learns hierarchical features: edges -> parts -> objects."

**Why it matters for AI engineering**: every modern generative model — from CNNs to Transformers — shares these same training mechanics. Understanding backprop, gradient descent, and regularization is the shared foundation underneath LLMs, diffusion, and RL.

Validate with a tiny dataset first (the network should overfit easily to ~zero loss); if it cannot overfit even one batch, the architecture or code is wrong.

---

## Next

- `10-nlp/interview/qa.md` — NLP and Transformer-specific interview questions
- `08-ml/interview/qa.md` — Classical ML algorithms and evaluation
- `11-llms/interview/qa.md` — LLM application engineering and prompt design
- `14-fine-tuning/interview/qa.md` — Fine-tuning strategies (LoRA, PEFT, RLHF) for downstream tasks
- `16-mlops/interview/qa.md` — Training at scale, serving, and model lifecycle
- `placement/09-dl/practice/` — Hands-on deep learning practice files
