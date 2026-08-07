# 10 — NLP & Transformers (8 chapters)

## Key Concepts

| Concept | Summary |
|---------|---------|
| Tokenization | Split text into tokens (words/subwords) |
| Word Embeddings | Dense vector representation of words |
| Attention | Every word looks at every other word |
| Transformer | Encoder-decoder with multi-head attention |
| BERT | Bidirectional encoder for understanding |
| GPT | Autoregressive decoder for generation |

## Practice

```python
from transformers import pipeline

# Sentiment analysis
classifier = pipeline("sentiment-analysis")
result = classifier("I love AI!")

# Text generation
generator = pipeline("text-generation", model="gpt2")
result = generator("The future of AI is")
```

## Files

```
practice/tokenization.py   — BPE, WordPiece tokenizers
practice/embeddings.py     — Word2Vec, GloVe from scratch
practice/transformer.py    — Multi-head attention implementation
practice/bert-finetune.py  — Fine-tune BERT for classification
```
