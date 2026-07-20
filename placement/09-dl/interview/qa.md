# Deep Learning & PyTorch — Interview Q&A

## Q1: Explain backpropagation in simple terms.
**A**: Backpropagation computes gradients of the loss with respect to each weight by applying the chain rule from output back to input. It calculates how much each weight contributed to the error, then the optimizer uses these gradients to update weights and minimize loss.

## Q2: What's the difference between a CNN and an RNN?
**A**: CNNs use convolutional filters to capture spatial patterns (edges, textures) and are designed for grid-like data like images. RNNs maintain hidden state across time steps to capture sequential patterns and are designed for time-series or text data.

## Q3: What is transfer learning and when would you use it?
**A**: Transfer learning takes a pre-trained model (e.g., ResNet on ImageNet) and fine-tunes it on a new, smaller dataset. It's useful when you have limited data—the pre-trained features from a large dataset generalize well, reducing training time and improving accuracy.

## Q4: What does `autograd` do in PyTorch?
**A**: `autograd` automatically computes gradients by recording operations on tensors with `requires_grad=True`. It builds a computational graph during the forward pass, then traverses it backward during `.backward()` to compute gradients for each parameter.

## Q5: What is the vanishing gradient problem?
**A**: In deep networks, gradients become extremely small as they propagate backward through many layers, causing early layers to learn very slowly or not at all. It's common with sigmoid/tanh activations and is mitigated by ReLU, batch normalization, skip connections, and LSTMs.

## Q6: Explain the difference between batch normalization and layer normalization.
**A**: Batch normalization normalizes across the batch dimension (same feature, different samples), requiring batch statistics. Layer normalization normalizes across the feature dimension (same sample, different features), making it independent of batch size and preferred for RNNs/Transformers.

## Q7: What is a dropout layer?
**A**: Dropout randomly sets a fraction of neurons to zero during training, forcing the network to learn redundant representations. It prevents overfitting by acting as an ensemble method—during inference, dropout is disabled and weights are scaled by the dropout rate.

## Q8: How does an LSTM solve the vanishing gradient problem?
**A**: LSTMs use a cell state with additive updates controlled by input, forget, and output gates. The forget gate learns what to discard and the cell state gradient flows with minimal transformation across time steps, preserving long-range dependencies that vanilla RNNs lose.

## Q9: What is the difference between SGD and Adam?
**A**: SGD uses a fixed learning rate for all parameters, which can be slow to converge. Adam combines momentum (accelerating in consistent directions) with adaptive learning rates (per-parameter scaling from RMSProp), converging faster and requiring less hyperparameter tuning.

## Q10: How do you prevent overfitting in deep learning?
**A**: Common techniques include data augmentation, dropout, L1/L2 regularization, early stopping, reducing model capacity, and using pre-trained models with fine-tuning. Cross-validation and monitoring the gap between training and validation loss help detect it early.
