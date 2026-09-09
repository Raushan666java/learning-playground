# NLP & Transformers — Interview Q&A

## Q1: How does tokenization work in NLP?
**A**: Tokenization splits raw text into tokens — words, subwords, or characters. Word-level tokenization creates large vocabularies and cannot handle out-of-vocabulary (OOV) words. Subword tokenization (BPE, WordPiece, SentencePiece) balances vocabulary size and coverage: common words stay whole; rare words decompose into known subwords like "un##able" or "playing". Byte-pair encoding iteratively merges the most frequent character pairs. HuggingFace `AutoTokenizer` handles this automatically per model.

## Q2: What are embeddings and why are they better than one-hot encoding?
**A**: One-hot vectors are sparse, high-dimensional (vocab_size), and have zero notion of similarity — cosine similarity between any two distinct words is 0. Embeddings are dense, low-dimensional vectors (768-4096 dim) learned from data that capture semantic relationships: `king - man + woman ~= queen`. Word2Vec (skip-gram/CBOW), GloVe (global co-occurrence matrix factorization), and fastText (subword-enriched) are static embeddings. Contextual embeddings (BERT, GPT) produce different vectors for the same word in different contexts.

## Q3: Explain the self-attention mechanism in Transformers
**A**: For each token, compute a query (Q), key (K), and value (V) vector via linear projections. Attention scores = `softmax(Q @ K^T / sqrt(d_k))` — dot product measures relevance between every pair of tokens, scaled by `sqrt(d_k)` to prevent large values. Output = `scores @ V` — a weighted sum of all value vectors. Self-attention captures long-range dependencies in O(1) sequential operations (vs O(n) for RNNs), enabling full parallelization.

```python
import torch
def self_attention(Q, K, V, mask=None):
    d_k = Q.size(-1)
    scores = torch.matmul(Q, K.transpose(-2, -1)) / (d_k ** 0.5)
    if mask is not None:
        scores = scores.masked_fill(mask == 0, float('-inf'))
    weights = torch.softmax(scores, dim=-1)
    return torch.matmul(weights, V)
```

## Q4: What's the difference between BERT and GPT?
**A**: BERT is an encoder-only Transformer with bidirectional self-attention — each token attends to all other tokens. Trained with masked language modeling (predict 15% masked tokens) and next-sentence prediction. GPT is a decoder-only Transformer with causal (masked) self-attention — each token can only attend to previous tokens. Trained autoregressively to predict the next token. BERT for understanding (classification, NER, extraction); GPT for generation (chat, completion, reasoning). BERT typically has 110M-340M params; GPT-4 class models have hundreds of billions.

## Q5: What is positional encoding and why is it needed?
**A**: Self-attention is permutation-invariant — it treats the input as a set with no inherent order. Positional encodings are added to token embeddings to inject sequence order information. Original Transformer uses sinusoidal encodings (fixed, generalizable to longer sequences). BERT uses learned positional embeddings. ALiBi (Attention with Linear Biases) adds position-dependent bias to attention scores, enabling length extrapolation. RoPE (Rotary Position Embeddings) encodes position by rotating Q/K vectors — used in LLaMA, Mistral.

## Q6: Explain multi-head attention
**A**: Instead of one attention function, split Q, K, V into h heads of dimension d_model/h, compute attention independently per head, then concatenate and project. Different heads learn different relationship patterns — head 1 might capture syntax, head 2 semantic similarity, head 3 positional relationships. Multi-head attention improves representational power without increasing total parameters (since each head has d_model/h dimensions). The original Transformer uses 8 heads with d_model=512 (64 per head).

## Q7: What is the difference between encoder, decoder, and encoder-decoder Transformers?
**A**: Encoder-only (BERT): bidirectional attention, all tokens see each other. Best for classification, NER, similarity. Decoder-only (GPT): causal attention, each token sees only previous tokens. Best for generation, chat. Encoder-decoder (T5, BART, mT5): encoder processes input bidirectionally; decoder attends to encoder output (cross-attention) and its own previous tokens (masked self-attention). Best for translation, summarization, QA where input and output are different modalities.

## Q8: How does BPE tokenization work step-by-step?
**A**: 1) Start with character-level vocabulary. 2) Count all adjacent symbol pairs in the corpus. 3) Merge the most frequent pair into a new symbol. 4) Add new symbol to vocabulary. 5) Repeat steps 2-4 until desired vocabulary size is reached (e.g., 32k-100k tokens). GPT-2/3/4 uses BPE. WordPiece (used by BERT) is similar but merges pairs that maximize language model likelihood rather than raw frequency. Unigram (SentencePiece) starts with a large vocabulary and prunes to the most informative subwords.

## Q9: What is beam search and when does it fail?
**A**: Beam search keeps the top-k (beam width) most probable sequences at each decoding step, exploring multiple paths simultaneously. Width 1 = greedy decoding. Larger beams find higher-probability sequences but increase compute linearly. Fails for: open-ended generation (produces generic, repetitive text), creative tasks (restricts diversity), and long sequences (probability decreases, beams converge). Nucleus sampling (top_p) or top_k sampling are preferred for creative/open-ended generation.

## Q10: How do you evaluate an NLP model?
**A**: Classification: accuracy, precision, recall, F1 (macro/micro/weighted), confusion matrix. Generation: BLEU (precision-oriented, n-gram overlap with reference), ROUGE (recall-oriented, for summaries), METEOR (considers synonyms/stems), perplexity (exponential of cross-entropy — lower is better for language models). Task-specific: exact match for QA, entity-level F1 for NER, WER for speech. Human evaluation remains gold standard for fluency, coherence, and helpfulness of generated text.

## Q11: What is the attention formula in the original Transformer?
**A**: `Attention(Q, K, V) = softmax(QK^T / sqrt(d_k)) * V`. The scaling factor `sqrt(d_k)` prevents dot products from growing too large in high dimensions (which would push softmax into regions with tiny gradients). Without it, when d_k=64, dot products can reach magnitude ~8, causing softmax to be nearly one-hot and gradients to vanish.

## Q12: How do word2vec and GloVe differ?
**A**: Word2Vec (skip-gram) learns embeddings by predicting context words from a target word (or vice versa for CBOW) — a local, predictive approach. GloVe constructs a global word-word co-occurrence matrix from the entire corpus and factorizes it — combining global statistics with local context. Both produce static embeddings (one vector per word regardless of context). fastText extends Word2Vec by representing words as sums of character n-gram embeddings, handling OOV words and morphological variants.

## Q13: What is transfer learning in NLP?
**A**: Pre-train a large model on massive unlabeled text (masked LM, next-token prediction), then fine-tune on a smaller labeled task-specific dataset. This was revolutionized by BERT (2018): pre-training on BooksCorpus + Wikipedia, fine-tuning with a single classification layer for downstream tasks. Modern approach: instruction tuning followed by RLHF/DPO for alignment. Few-shot and in-context learning (GPT) avoid fine-tuning entirely by performing tasks through prompting.

## Q14: What is named entity recognition (NER) and how is it modeled?
**A**: NER identifies and classifies entities (person, organization, location, date) in text. Typically modeled as a token-level sequence labeling task using BIO tagging: B-PER (begin person), I-PER (inside person), O (outside any entity). Architectures: BiLSTM-CRF (bidirectional LSTM with conditional random field for structured prediction), or fine-tuned BERT with a token classification head. Evaluate with entity-level precision, recall, and F1 (exact match required). Remember to map subword token predictions back to word-level entities.

## Q15: What is the difference between language modeling and text classification?
**A**: Language modeling predicts the next token given previous tokens (autoregressive, GPT-style) or predicts masked tokens given bidirectional context (masked LM, BERT-style). It is an unsupervised/self-supervised objective trained on raw text. Text classification assigns a label to an entire sequence — a supervised task requiring labeled data. Language models can be adapted for classification by adding a classification head and fine-tuning, or by using prompts that frame classification as a language modeling problem.

## Q16: What is sentiment analysis and what approaches exist?
**A**: Sentiment analysis classifies text as positive, negative, or neutral (or a continuous score). Approaches: 1) Lexicon-based — use sentiment dictionaries (VADER, TextBlob) that score words and aggregate. 2) Classical ML — bag-of-words features + logistic regression/SVM. 3) Deep learning — fine-tune BERT with a classification head. 4) LLM-based — zero-shot or few-shot prompting for nuanced sentiment (aspect-based, sarcasm detection). Challenge: negation ("not bad"), sarcasm, implicit sentiment, and domain-specific language.

## Q17: What is word sense disambiguation?
**A**: Word sense disambiguation (WSD) determines which meaning of a polysemous word is intended in context. "Bank" could mean financial institution or river bank. Traditional approaches use WordNet senses and supervised classifiers. Modern approach: contextual embeddings (BERT) inherently encode different representations for different senses — fine-tune on WSD benchmarks. WSD is largely handled by contextual models but remains challenging for rare senses and cross-lingual settings.

## Q18: What are the main text classification architectures in NLP?
**A**: 1) Bag-of-words + TF-IDF + SVM/Logistic Regression — fast, interpretable, strong baseline. 2) TextCNN — parallel conv filters of different sizes (3,4,5) capturing n-gram patterns. 3) BiLSTM with attention — sequential encoding with attention pooling. 4) Fine-tuned BERT/RoBERTa — current state-of-the-art for most tasks. 5) LLM zero-shot — no training data needed but slower and more expensive. For production, start with TF-IDF + linear model as baseline, then escalate to transformers if needed. DistilBERT provides a good speed-accuracy tradeoff.

## Q19: What is the role of attention in seq2seq models?
**A**: In vanilla seq2seq, the encoder compresses the entire input into a fixed-size context vector — a bottleneck for long sequences. Attention (Bahdanau 2014, Luong 2015) allows the decoder to look at all encoder hidden states at each step, computing weighted alignments between source and target tokens. This resolves the bottleneck, improves translation quality, and provides interpretable alignment visualizations. Attention was the key insight that led to the Transformer architecture, which replaced recurrence entirely with self-attention.

## Q20: How do you handle multilingual NLP tasks?
**A**: Multilingual models (mBERT, XLM-RoBERTa) are pre-trained on 100+ languages and share a vocabulary. Zero-shot cross-lingual transfer: fine-tune on English data, predict on other languages — works surprisingly well for related languages. For production: 1) Use language detection to route to language-specific models if needed. 2) Subword tokenization handles different scripts. 3) Evaluate per-language — performance varies significantly by language family and resource availability. 4) Low-resource languages may need targeted data collection and fine-tuning.

## Q21: What is the difference between context-free and contextual embeddings?
**A**: Context-free embeddings (Word2Vec, GloVe, fastText) assign a single fixed vector to each word regardless of context — "bank" in "river bank" and "investment bank" share the same vector. Contextual embeddings (BERT, GPT, ELMo) produce different vectors for the same token depending on surrounding words — the hidden state of "bank" in a sentence encodes that specific sense and syntactic context. Contextual embeddings were a major breakthrough because polysemy and syntactic variation are captured naturally, leading to large gains on downstream tasks.

## Q22: What is perplexity and how do you interpret it?
**A**: Perplexity measures how well a language model predicts a test set: `PP = exp(cross-entropy)`. Lower is better — it represents the "average branching factor" or the effective number of equally-likely choices the model considers at each step. A perplexity of 10 means the model, on average, is as uncertain as if it were choosing among 10 uniformly-distributed tokens. Caveats: perplexity depends on tokenization (BPE gives artificially lower perplexity than word-level), on vocabulary size, and on domain. It correlates with quality but is not a complete measure — a model can have low perplexity yet produce repetitive or unhelpful text.

## Q23: What is fine-tuning vs in-context learning vs prompt tuning?
**A**: Fine-tuning updates model weights on labeled task data — most accurate but requires data, compute, and re-serving the model. In-context learning (few-shot prompting) demonstrates the task with examples inside the prompt — no training required but uses context tokens and is less reliable. Prompt tuning (soft prompts, PEFT like LoRA) learns a small set of continuous prompt vectors via gradient descent — cheaper than full fine-tuning and can be combined with task-specific adapters. Hierarchical choice: try prompts first, then LoRA/PEFT fine-tuning, then full fine-tuning for maximum control.

## Q24: Explain TF-IDF and why it is still used alongside embeddings
**A**: TF-IDF = term frequency * inverse document frequency, where `tf` is the term count in the document (optionally normalized) and `idf = log(N / df_t)` down-weights terms appearing in many documents. It highlights informative terms while suppressing stopwords-like noise. Formula: `TF-IDF(t, d) = tf(t, d) * log(N / df(t))`. It remains a strong, interpretable baseline for classification and an exact-term retrieval signal in hybrid search, complementing dense embeddings which capture semantics but miss rare technical tokens.

```python
from sklearn.feature_extraction.text import TfidfVectorizer
vec = TfidfVectorizer(max_features=5000, ngram_range=(1, 2))
X = vec.fit_transform(documents)
```

## Q25: What are n-grams and how are they used in NLP?
**A**: An n-gram is a contiguous sequence of n tokens — unigrams, bigrams, trigrams, etc. They capture short-range lexical context for bag-of-words models ("not" + "bad" flips sentiment) and define the conditioning range for classical n-gram language models: `P(w_n | w_{n-1}, ..., w_{n-k})`. Their value: cheap, interpretable features. Their limitation: combinatorial sparsity as n grows, requiring smoothing (Laplace/Good-Turing) and pruning. Neural models subsume n-gram statistics but n-grams remain useful in feature engineering and spelling correction.

## Q26: Compare BERT, RoBERTa, ALBERT, and DistilBERT in one take
**A**: RoBERTa re-trains BERT with more data, longer training, and dynamic masking while dropping next-sentence prediction — a clear improvement on understanding benchmarks. ALBERT shrinks memory ~10x via cross-layer parameter sharing and factorized embeddings, roughly matching BERT quality at a fraction of the size. DistilBERT distills BERT to ~40% of parameters at ~95-97% of the performance, ideal for latency-bound deployment. The decoder-only GPT family dominates generative tasks, so pick encoder-only variants when you only need understanding and want speed or a smaller footprint.

## Q27: What is cross-attention and how does it differ from self-attention?
**A**: In self-attention, Q, K, and V all come from the same sequence. In cross-attention — used in encoder-decoder Transformers (T5, BART) — Q comes from the decoder's previous layer while K and V come from the encoder's output, so the decoder "queries" the source sequence to decide which input positions matter when producing the current output token. Every cross-attention head produces an alignment between target and source positions — the modern descendant of Bahdanau's alignment. This is what lets translation or summarization attend to the correct source words for each generated word.

## Q28: How do you measure semantic similarity and where is it used?
**A**: Represent both texts as vectors — embeddings, TF-IDF, or bag-of-words — then compute cosine similarity = `dot(a, b) / (||a|| * ||b||)`. Cosine ignores vector magnitude, making it robust to normalized embeddings; Euclidean (L2) distance is an alternative but is scale-sensitive. Used for semantic search, paraphrase detection, deduplication, and document clustering. Similarity thresholds are only meaningful when both vectors were produced by the same embedding model — always benchmark thresholds on your own data.

## Q29: How is BERT adapted to different downstream tasks?
**A**: You swap the output head per task while keeping the encoder. Classification: the `[CLS]` token representation -> linear layer -> softmax. Sequence tagging (NER, POS): each token's final hidden state -> linear -> BIO label per token. Extractive QA: two linear heads predict start and end span logits over the context tokens. Sentence-pair tasks (NLI, paraphrase): `[CLS]` of the concatenated pair -> classifier. Only the head plus a few upper layers are fine-tuned; lower layers stay frozen or use a much smaller learning rate when data is scarce.

## Q30: What is the difference between extractive and abstractive summarization?
**A**: Extractive summarization picks the most informative sentences from the source verbatim — techniques like TextRank or BERT-based sentence scoring; always faithful to the source but prone to choppy, repetitive output. Abstractive summarization generates new sentences that compress and rephrase content — typically encoder-decoder models (BART, Pegasus) or LLM prompting; more fluent and controllable but risks hallucination. Production systems often combine them: extract candidate sentences first, then let an abstractive model rewrite while constraining to the extracted evidence.

## Common Mistakes

- **Using word-level tokenization for production NLP**: Cannot handle OOV words, spelling errors, and morphological variants. Use subword tokenization (BPE/WordPiece).
- **Confusing BLEU and ROUGE**: BLEU is precision-oriented (how much of the generated text is in the reference?); ROUGE is recall-oriented (how much of the reference is in the generated text?).
- **Ignoring positional encoding in Transformers**: Without it, self-attention treats the input as a bag of words — "dog bites man" and "man bites dog" are identical.
- **Using softmax + CrossEntropyLoss together**: PyTorch's `nn.CrossEntropyLoss` applies log-softmax internally. Passing softmax output double-applies it.
- **Fine-tuning all layers from scratch on small data**: Freeze early layers and only fine-tune the last few layers — prevents catastrophic forgetting and reduces overfitting.
- **Assuming bigger models are always better**: A distilled model (DistilBERT) often matches the full model's performance at 40% the size and 60% the speed for task-specific deployment.
- **Not lowercasing text consistently**: Mismatched casing between training and inference causes vocabulary mismatches and degraded performance.
- **Ignoring tokenization alignment in NER**: Subword tokens don't align 1:1 with words — must aggregate subword token predictions to word-level entities.
- **Using raw similarity scores across different embedding models**: Cosine thresholds are only valid within a single model — mixing models makes thresholds meaningless. Normalize embeddings and benchmark thresholds on your own corpus.
- **Applying one decoding strategy to every task**: Greedy/beam search fits extraction and translation; top-k/top-p sampling fits open-ended generation. Greedy decoding on creative tasks produces repetitive text, while sampling on factual tasks causes inconsistency.

## Chapter Quiz (5 MCQ)

**Q1**: In the Transformer's scaled dot-product attention, why do we divide by `sqrt(d_k)`?

- A) To normalize the output to sum to 1
- B) To prevent dot products from growing too large and causing vanishing gradients in softmax
- C) To reduce the number of parameters
- D) To make attention symmetric

**Answer: B**

**Q2**: Which architecture is used by GPT models for text generation?

- A) Encoder-only with bidirectional attention
- B) Decoder-only with causal (masked) attention
- C) Encoder-decoder with cross-attention
- D) Recurrent with LSTM cells

**Answer: B**

**Q3**: BERT is pre-trained with which objective?

- A) Next token prediction (autoregressive)
- B) Masked language modeling and next-sentence prediction
- C) Image-text contrastive learning
- D) Translation loss

**Answer: B**

**Q4**: In BIO tagging for NER, what does the sequence "B-PER I-PER O B-LOC" represent?

- A) A person followed by a location
- B) A two-token person entity followed by a one-token location entity
- C) Three separate single-token entities
- D) A person entity and a location entity with no boundary

**Answer: B**

**Q5**: What is the key advantage of subword tokenization (BPE) over word-level tokenization?

- A) It always produces shorter sequences
- B) It handles out-of-vocabulary words by decomposing them into known subwords
- C) It eliminates the need for embeddings
- D) It is faster to train

**Answer: B**

---

## Next

- `11-llms/interview/qa.md` — LLM prompt engineering and application design
- `09-dl/interview/qa.md` — Deep learning fundamentals (CNNs, RNNs, optimization)
- `12-rag/interview/qa.md` — RAG systems and vector databases
- `15-eval/interview/qa.md` — Evaluation frameworks and metrics for NLP/LLM systems
- `placement/10-nlp/practice/` — Hands-on NLP practice files