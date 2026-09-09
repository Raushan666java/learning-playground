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

---

## Next

- `10-nlp/interview/qa.md` — NLP and Transformer-specific interview questions
- `08-ml/interview/qa.md` — Classical ML algorithms and evaluation
- `11-llms/interview/qa.md` — LLM application engineering and prompt design
- `14-fine-tuning/interview/qa.md` — Fine-tuning strategies (LoRA, PEFT, RLHF) for downstream tasks
- `16-mlops/interview/qa.md` — Training at scale, serving, and model lifecycle
- `placement/09-dl/practice/` — Hands-on deep learning practice files