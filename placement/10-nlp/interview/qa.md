# NLP & Transformers — Interview Q&A

## Q1: How does tokenization work in NLP?
**A**: Tokenization splits raw text into smaller units (tokens)—words, subwords, or characters. Subword tokenizers like BPE or WordPiece balance vocabulary size and coverage: common words stay as whole tokens, while rare words break into known subword pieces like "un##able".

## Q2: What are embeddings and why are they better than one-hot encoding?
**A**: Embeddings are dense vectors (e.g., 768-dim) that capture semantic meaning—similar words have similar vectors. One-hot encoding creates sparse vectors as large as the vocabulary with no notion of similarity; embeddings learn relationships from data and reduce dimensionality drastically.

## Q3: Explain the self-attention mechanism in Transformers.
**A**: Self-attention computes weighted sums of all input tokens for each token, where weights (attention scores) come from query-key dot products scaled by `sqrt(d_k)`. This lets every token attend to every other token, capturing long-range dependencies without recurrence.

## Q4: What's the difference between BERT and GPT?
**A**: BERT uses a bidirectional encoder trained with masked language modeling (predict masked tokens), excelling at understanding tasks like classification and NER. GPT uses a unidirectional decoder trained with autoregressive next-token prediction, excelling at generation tasks like chat and text completion.

## Q5: What is positional encoding and why is it needed?
**A**: Transformers process all tokens in parallel with no inherent notion of order. Positional encodings (sinusoidal or learned) are added to token embeddings to inject position information, letting the model know where each token appears in the sequence.

## Q6: Explain the encoder-decoder architecture in Transformers.
**A**: The encoder processes input tokens with self-attention and feed-forward layers, producing context-rich representations. The decoder attends to both the encoder's output (cross-attention) and previously generated tokens (masked self-attention), auto-regressively producing output.

## Q7: What is a large language model (LLM)?
**A**: An LLM is a Transformer-based model with billions of parameters trained on massive text corpora. It learns general-purpose language understanding and generation, which can be adapted to diverse tasks via prompting, in-context learning, or fine-tuning.

## Q8: How does beam search differ from greedy decoding?
**A**: Greedy decoding picks the highest-probability token at each step, which can miss better sequences. Beam search keeps the top-k (beam width) candidate sequences at each step, exploring multiple paths and finding higher-probability sequences at the cost of more computation.

## Q9: What is the difference between zero-shot and few-shot learning?
**A**: Zero-shot asks the model to perform a task with only a natural language instruction (e.g., "Translate to French"). Few-shot provides a handful of examples in the prompt before asking the question, helping the model understand the pattern without weight updates.

## Q10: How do you evaluate an NLP model?
**A**: For generation tasks, use BLEU (n-gram overlap), ROUGE (recall-oriented summary quality), or perplexity (model confidence). For classification, use accuracy, precision, recall, and F1. Human evaluation remains the gold standard for open-ended generation quality.
