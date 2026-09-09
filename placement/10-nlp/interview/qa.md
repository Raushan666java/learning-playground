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

## Q31: What is causal masking in decoder-only Transformers and why does it matter?
**A**: Causal (look-ahead) masking ensures that when predicting token at position t, the model can only attend to tokens at positions 0 through t-1 — never future tokens. Without this mask, the model could "cheat" by seeing the answer during training. The mask is applied as an additive matrix of -inf before softmax, zeroing out attention to future positions. This is what makes GPT autoregressive: each token prediction depends only on the past. During training, all positions are processed in parallel (teacher forcing); during inference, tokens are generated one at a time.

```python
# Causal mask: upper triangle is -inf
seq_len = 5
mask = torch.triu(torch.ones(seq_len, seq_len), diagonal=1).bool()
scores = scores.masked_fill(mask, float('-inf'))
```

## Q32: What is semi-supervised learning in NLP and when should you use it?
**A**: Semi-supervised learning leverages a small labeled dataset combined with a large unlabeled corpus. Techniques: 1) Self-training — train on labeled data, predict pseudo-labels on unlabeled data, add high-confidence predictions to the training set. 2) Consistency regularization — apply different augmentations to unlabeled data and encourage consistent predictions. 3) Language model pre-training — the unlabeled corpus trains a language model (BERT-style) that is then fine-tuned on the small labeled set. Use when labels are expensive to obtain (medical, legal, specialized domains) and unlabeled text is abundant.

## Q33: What is knowledge distillation and how is it applied in NLP?
**A**: Knowledge distillation trains a smaller "student" model to mimic the output distribution of a larger "teacher" model. The student learns from the teacher's soft probability distributions (which contain more information than hard labels) using a KL-divergence loss combined with the standard task loss. Temperature scaling softens the probability distribution to reveal inter-class relationships. Applied in NLP: DistilBERT (66M params, 97% of BERT performance), TinyBERT, and ALBERT. Essential for deploying NLP models where latency or model size is constrained.

```python
import torch.nn.functional as F
def distillation_loss(student_logits, teacher_logits, labels, temperature=2.0, alpha=0.5):
    soft_loss = F.kl_div(
        F.log_softmax(student_logits / temperature, dim=-1),
        F.softmax(teacher_logits / temperature, dim=-1),
        reduction='batchmean'
    ) * (temperature ** 2)
    hard_loss = F.cross_entropy(student_logits, labels)
    return alpha * soft_loss + (1 - alpha) * hard_loss
```

## Q34: What is LoRA and how is it applied to language models?
**A**: LoRA (Low-Rank Adaptation) freezes the pre-trained model weights and injects trainable low-rank decomposition matrices into attention layers. Instead of updating all parameters, LoRA adds `B * A` matrices (rank r << d_model) to the query and value projections. This trains only ~0.1-1% of parameters while matching full fine-tuning quality. For NLP tasks, LoRA is applied to the attention weight matrices of transformer layers. After training, the adapter can be merged into the base weights for zero-overhead inference or kept separate for multi-tenant serving.

```python
from peft import LoraConfig, get_peft_model
config = LoraConfig(r=16, lora_alpha=32, target_modules=["q_proj", "v_proj"], lora_dropout=0.05)
model = get_peft_model(model, config)
print(f"Trainable params: {model.print_trainable_parameters()}")
```

## Q35: What is the difference between N-gram models and neural language models?
**A**: N-gram models compute the probability of the next word from the counts of the last N-1 words — sparse, high-dimensional, no generalization beyond seen contexts, and exponential data needs as N grows. Neural language models (RNN/Transformer) learn a dense continuous representation and produce a probability for the next token from context — they generalize to unseen combinations, share statistical strength across contexts, and scale better. The key conceptual jump: neural models learn smooth similarities (dog~hound) so they can estimate probabilities for contexts they never saw, while n-gram models literally cannot back off beyond fixed context. Modern LLMs are neural LMs scaled with enormous data and compute, trained on next-token prediction.

## Q36: How do you handle rare or unseen words with an embedding model?
**A**: Rare/OOV words break vocabulary-based embeddings. Options: 1) Subword tokenization (BPE/WordPiece) — decompose unknown words into known subword pieces; this is why modern Transformers rarely hit a true OOV. 2) Train/fine-tune on a vocabulary that includes your domain tokens (domain-specific names, product codes). 3) Character-level fallback — represent truly unknown strings at character/subword level. 4) FastText subword embeddings — also handle OOV by summing subword vectors for words absent from the training vocab. 5) Contextual embeddings (BERT/GPT) still represent unseen words as their seen subwords with contextual meaning. In practice: BPE subwords + fastText fallback covers nearly everything; never fall back to a random token.

## Q37: What is the difference between language modeling and text classification pretraining?
**A**: Language modeling (next-token prediction) is a self-supervised pretraining objective: predict the next token given past tokens — it needs only raw unlabeled text and teaches the model grammar, facts, and reasoning patterns, but it does not directly optimize any downstream task. Text classification trains on labeled (text, class) pairs with cross-entropy on the class — it optimizes the task directly but needs labels and transfers poorly to other tasks. The modern pattern: pretrain/fine-tune a large LM on unlabeled data first (self-supervised), then task-fine-tune (supervised) on labeled data, or prompt the pretrained model. This is the transfer-learning paradigm that made LLMs possible — one shared pretrained model powers unlimited downstream tasks.

## Q38: How do you choose the number of layers and heads in a Transformer?
**A**: These are design parameters with no universal optimum: 1) More layers = deeper representations + more compute and harder training; standard stacks are 6-12 (BERT-base 12, GPT-2 12-48). 2) Heads per layer (8-16 in most models) let each layer attend to multiple relationship types; too few heads capture only coarse patterns, too many add compute with diminishing gains. 3) Head dimension is typically ~64, so embedding dim = num_heads x head_dim. The job-specific guidance is empirical: start from a published architecture (BERT-base: 12 layers, 12 heads, 768 hidden; GPT-2: 12 layers, 12 heads), then scale layers/hidden by your data/compute budget, and evaluate to decide. In interviews, name the sizes you know and treat them as tuning knobs driven by eval.

## Q39: What is the difference between spaCy and Transformers for NLP production?
**A**: spaCy is a fast, production-grade pipeline for classic NLP — tokenization, POS tagging, NER, dependency parsing, rule-based matching (Matcher, EntityRuler) with small, fast, pretrained models; ideal when you need deterministic, millisecond-level text processing and structured output. Transformers (HuggingFace) provide state-of-the-art models (BERT, GPT, etc.) for understanding and generation — more accurate on complex semantics, but heavier and sometimes slower to serve. The pragmatic combination: use spaCy for text normalization, tokenization, and rule-based extraction where they are exact and cheap, and Transformers where deep semantics matter (classification, generation, QA). Many pipelines do both: rules+spaCy for the mechanical part, a Transformer for the semantic part.

## Q40: What is the difference between hard attention and soft attention?
**A**: Soft attention computes a weighted average of all values, with learned weights summing to 1, and lets gradients flow to every position — used in standard Transformers (the "attention is all you need" mechanism). Hard attention picks exactly one (or a few) positions via argmax/sampling — cheaper at inference and more interpretable, but non-differentiable (needs REINFORCE/st-ann tricks for training) and harder to optimize. In practice, modern Transformers use soft attention everywhere; hard attention appears in specialized research or efficiency designs. Interviewers use the contrast to check whether you understand the weights are learnable distributions, not fixed switches.

## Q41: What is the difference between multilingual tokenization and language-specific tokenization?
**A**: A shared multilingual tokenizer (used by mBERT, XLM-R, mT5) maps all supported languages through one subword vocabulary — the model shares words across languages, enables transfer (e.g., knowledge learned in English helps Spanish), and simplifies handling code-switching; the cost is that rare-language words fragment into more subword tokens (longer sequences, sometimes worse per-token quality). Language-specific tokenizers (one per language, e.g., separate BERT variants) keep each language's vocabulary compact and accurate but prevent cross-lingual sharing and complicate routing. Choose a shared multilingual tokenizer when you serve many languages with one model; choose per-language when one language dominates and quality/cost matters.

## Q42: What is gradient clipping and why is it important for RNNs?
**A**: Gradient clipping caps the norm of the gradient before the optimizer step (e.g., clip to norm 5.0) — it prevents exploding gradients, most dangerous in RNNs/LSTMs where repeated weight multiplication across many timesteps makes the gradient grow or shrink exponentially (vanishing/exploding). Exploding gradients manifest as NaN losses or divergence; clipping bounds the update so training stabilizes. It also protects against pathological loss spikes on outlier batches. Vanishing gradients (the gradient shrinking toward zero) are NOT fixed by clipping — they need gating (LSTM/GRU), residual connections, or better activations. Know the difference: clipping fixes explosion; architecture fixes vanishing.

---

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
- **Forgetting to set pad_token_id for batched inference**: Many models (GPT-2) have no default pad token, causing errors or silent misalignment during batched generation. Set `tokenizer.pad_token = tokenizer.eos_token`.
- **Not handling variable-length sequences properly**: Truncating long sequences loses information; padding wastes computation. Use dynamic padding (pad to longest in batch) and stride-based processing for long documents.

## Q43: What is attention masking and why is it essential in Transformers?
**A**: Attention masking prevents tokens from attending to positions they should not see. Two main types: 1) Padding mask — prevents attention to padding tokens added for batch processing (set those positions to -inf before softmax). 2) Causal/look-ahead mask — prevents decoder tokens from attending to future positions (upper triangular -inf mask). Without padding masks, padding tokens corrupt attention scores. Without causal masks, the decoder "cheats" by seeing the answer during training. In encoder-decoder models, a third mask prevents the decoder from attending to encoder padding tokens. All masks are additive matrices applied before the softmax in scaled dot-product attention.

```python
def create_causal_mask(seq_len):
    mask = torch.triu(torch.ones(seq_len, seq_len), diagonal=1)
    return mask.masked_fill(mask == 1, float('-inf'))

def create_padding_mask(attention_scores, pad_token_id):
    padding_mask = (input_ids == pad_token_id).unsqueeze(1).unsqueeze(2)
    return attention_scores.masked_fill(padding_mask, float('-inf'))
```

## Q44: What is tokenization alignment and why does it matter for NER?
**A**: When using subword tokenization (BPE, WordPiece), a single word may be split into multiple tokens ("unbreakable" -> ["un", "##break", "##able"]). For sequence labeling tasks like NER, you need to align subword token predictions back to word-level labels. Strategy: assign the label to the first subword token and ignore (-100) subsequent subword tokens during loss computation. At prediction time, aggregate subword predictions by taking the label of the first subword for each word. Failing to handle this alignment causes incorrect entity boundaries and degraded F1 scores. HuggingFace tokenizers provide `word_ids()` to map tokens back to original words.

## Q45: How do you handle out-of-vocabulary (OOV) words in NLP?
**A**: OOV words are tokens not seen during training. Solutions: 1) Subword tokenization (BPE/WordPiece) decomposes unknown words into known subwords — "chatgpt" -> ["chat", "g", "##pt"]. 2) Character-level models handle any word by processing characters. 3) fastText uses character n-gram embeddings, so any word is the sum of its n-gram vectors. 4) `<UNK>` token — replace OOV words with a special token (baseline, loses information). 5) Contextual embeddings (BERT) rarely encounter true OOV because the vocabulary is large and subword-based. For production systems, always use subword tokenization and pre-tokenize domain-specific terms into the vocabulary.

## Q46: What is text normalization and what are its key steps?
**A**: Text normalization standardizes text before processing: 1) Lowercasing — reduces vocabulary size but may lose information (named entities, acronyms). 2) Punctuation handling — remove or tokenize separately. 3) Number normalization — replace with a `<NUM>` token or keep as-is depending on task. 4) Stop word removal — remove common words (the, is, at) for bag-of-words models; keep them for Transformer models that need full context. 5) Stemming (Porter, Snowball) — crude suffix removal ("running" -> "run"); faster but less accurate. 6) Lemmatization (spaCy, WordNet) — dictionary-based ("better" -> "good"); slower but more accurate. The right normalization depends on the task: sentiment analysis needs negation handling; search needs lemmatization; Transformers often need minimal normalization.

## Q47: What is sparse attention and when would you use it?
**A**: Standard self-attention is O(n^2) in sequence length — quadratic memory and compute. Sparse attention patterns reduce this by limiting which positions can attend to which: 1) Local/sliding window — each token attends only to nearby tokens (Longformer, BigBird). 2) Strided/dilated — attend to every k-th token. 3) Random — random subset of attention connections. 4) Combined — local + global + random (Longformer). Use sparse attention for long documents (>4k tokens) where full attention is prohibitive. Flash Attention (Dao 2022) is a different optimization — it computes the exact same attention but with IO-aware tiling, achieving 2-4x speedup and O(n) memory without approximating the result.

## Q48: How do you build a text classification pipeline from scratch?
**A**: 1) Data collection and labeling (1000+ samples per class minimum). 2) Text preprocessing (lowercasing, removing HTML, normalizing unicode). 3) Tokenization (BPE/WordPiece for transformers, word-level for classical ML). 4) Feature extraction: TF-IDF for baselines, embeddings for neural models. 5) Model: start with logistic regression + TF-IDF (strong baseline), then try fine-tuned BERT. 6) Train/validation/test split (80/10/10 stratified). 7) Hyperparameter tuning on validation set. 8) Evaluate with classification report (precision, recall, F1 per class) and confusion matrix. 9) Error analysis — examine misclassified examples to find patterns. 10) Deploy with monitoring for data drift.

```python
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report

pipeline = Pipeline([
    ('tfidf', TfidfVectorizer(max_features=10000, ngram_range=(1, 2))),
    ('clf', LogisticRegression(C=1.0, max_iter=1000))
])
pipeline.fit(X_train, y_train)
y_pred = pipeline.predict(X_test)
print(classification_report(y_test, y_pred))
```

## Q49: What is sentence similarity and how do you compute it?
**A**: Sentence similarity measures how semantically close two sentences are. Approaches: 1) Cosine similarity of sentence embeddings — encode each sentence with a model (Sentence-BERT, OpenAI embeddings) and compute cosine distance. 2) Cross-encoder — feed both sentences into BERT jointly for a similarity score (more accurate but O(n^2) for pairs). 3) Token overlap — Jaccard similarity, BLEU score (surface-level, misses semantics). 4) NLI-based — fine-tune a model on natural language inference datasets to predict entailment/contradiction. For production, use Sentence-BERT (bi-encoder) for speed and cross-encoder for re-ranking. Applications: semantic search, paraphrase detection, deduplication, and clustering.

## Q50: What is text-to-SQL and how is it used in modern NLP?
**A**: Text-to-SQL converts natural language questions into SQL queries: "How many orders in Q4?" -> `SELECT COUNT(*) FROM orders WHERE quarter = 'Q4'`. Approaches: 1) Schema-linked prompting — provide the LLM with database schema (tables, columns, types) and ask for the SQL. 2) Fine-tuned models — domain-specific text-to-SQL models (SQLCoder, CodeLlama variants). 3) Retrieval-augmented — retrieve similar question-SQL pairs from a vector DB for few-shot examples. 4) Constrained decoding — restrict output to valid SQL tokens. Challenges: schema ambiguity, domain-specific terms, and query-guidance (the model must know the database structure). For production, validate the generated SQL on a test database before executing on live data.

## Q51: What is prompt-based text classification?
**A**: Prompt-based classification transforms a classification task into a language modeling problem. Instead of training a classifier head, you construct a template: "The sentiment of the review 'X' is ___. The answer is ___. Options: [positive, negative, neutral]." The model then fills in the blank or selects from the options. Benefits: 1) Zero-shot — works without training data. 2) Few-shot — add examples to improve. 3) Adaptable — no fine-tuning needed for new labels. 4) Leverages pre-trained knowledge. Limitations: slower and more expensive than a fine-tuned classifier, less consistent on ambiguous cases, and sensitive to template design. Use fine-tuned classifiers for high-volume production; use prompt-based for dynamic label sets or rapid prototyping.

## Q52: How do you handle code in NLP tasks (code generation, code review)?
**A**: Code introduces challenges distinct from natural language: 1) Tokenization — code tokenizes differently (operators, identifiers, strings, comments). 2) Syntax — indentation and brackets are semantically meaningful. 3) Long-range dependencies — functions reference variables defined far away. 4) Structured output — must generate valid, compilable code. Approaches: 1) Use code-specialized models (CodeLlama, StarCoder, DeepSeek-Coder) pre-trained on code corpora. 2) Fine-tune on commented code pairs. 3) AST-based representation for analysis tasks. 4) Prompt with the surrounding function/class context, not just the current line. 5) Validate generated code by compiling/executing it. Evaluation: pass@k (fraction of problems solved by k samples), test case accuracy, and human review.

## Q53: What are the differences between ROUGE-1, ROUGE-2, and ROUGE-L?
**A**: ROUGE measures overlap between generated and reference summaries. ROUGE-N counts n-gram overlap: ROUGE-1 uses unigrams (single words), ROUGE-2 uses bigrams (word pairs). Bigram match requires both the exact word sequence, making it a stronger test of fluency and ordering but more brittle to paraphrasing. ROUGE-L uses the longest common subsequence (LCS) — it measures the longest sequence of words present in both in the same order, capturing sentence-level structure without requiring contiguous matches. In practice, report ROUGE-1 and ROUGE-L (and often ROUGE-2) together. ROUGE-2 is hardest to game; ROUGE-L is more robust to rephrasing. All ROUGE variants are recall-oriented and imperfect proxies for human judgment.

## Q54: What are the differences between encoder-only, decoder-only, and encoder-decoder Transformers?
**A**: Encoder-only (BERT, RoBERTa, ALBERT): bidirectional self-attention, all tokens attend to each other. Best for understanding tasks: classification, NER, sentence similarity, extraction. Decoder-only (GPT, LLaMA, Mistral): causal (masked) self-attention, each token attends only to past tokens. Best for generation: chat, completion, reasoning. Encoder-decoder (T5, BART, mT5): encoder reads the input bidirectionally, decoder generates the output with cross-attention to the encoder. Best for conditional generation: translation, summarization, QA where input and output differ. Choosing the right architecture matters: use encoder-only for classification/extraction, decoder-only for open-ended generation, encoder-decoder for transformation tasks.

## Q55: What is negative sampling in word2vec and why does it exist?
**A**: In the skip-gram model, the softmax over the full vocabulary is computationally expensive (O(V) per update, V = vocab size). Negative sampling approximates the softmax: instead of computing the true probability of every word, it trains the model to distinguish the correct context words (positive examples) from a small set of randomly sampled "negative" words. For each positive example, sample k negative words (typically 5-20) not in the context and optimize a binary classification objective. This makes training O(k) instead of O(V). The choice of negative words matters — sample proportional to their frequency (with tempering) to avoid rare words dominating. This trick scales word2vec to huge vocabularies.

## Q56: What is the difference between word-level and character-level models for text?
**A**: Word-level models treat words as tokens — good for capturing meaning and syntax, but suffer from OOV words, large vocabularies, and cannot handle typos or novel words. Character-level models process each character — no OOV problem, handle any word and typo, but have very long sequences (5-6x more tokens) and difficulty capturing word-level semantics. Subword models (BPE, WordPiece) are the middle ground: common words are whole tokens, rare words decompose into known subwords. Use word-level for classic NLP (TF-IDF, bag-of-words), subword for modern Transformers, and character-level only for special cases (language identification, generating names from scratch, handling noisy/creative text).

## Q57: What is syntactic parsing and why is it still relevant?
**A**: Syntactic parsing analyzes the grammatical structure of a sentence — dependency parsing generates a tree showing how words relate (subject-verb-object, modifier relationships); constituency parsing builds phrase-structure trees (noun phrases, verb phrases). While modern neural models (BERT, GPT) implicitly learn syntax, which makes explicit parsing less critical, it remains relevant for: 1) Rule-based systems and domain-specific grammars. 2) Interpretability — explaining why the model believes something. 3) Low-resource or structured settings where grammar matters (SQL generation, clinical notes). 4) Spacy and Stanford CoreNLP still provide high-quality parsers. Understanding parse trees helps you debug errors in tasks like NER, relation extraction, and question answering.

## Q58: What are the main biases in NLP systems and how do you mitigate them?
**A**: NLP systems inherit biases from training data: 1) Gender bias — occupation stereotypes ("nurse" associated with female, "engineer" with male); embeddings and models absorb these correlations. 2) Racial/ethnic bias — sentiment or toxicity scorers disproportionately flag text from certain dialects (AAVE). 3) Representation bias — under-representation of minority groups or low-resource languages in training data. 4) Selection bias — training on a specific source (news, Wikipedia) skews the model toward that style. Mitigation: 1) Use debiasing techniques (gender-neutral debiasing, removing bias directions from embeddings). 2) Diversify training data. 3) Audit models with bias benchmarks (BBQ, WinoBias, CrowS-Pairs). 4) Monitor for disparate impact in deployment. 5) Use content moderation and human review for sensitive applications.

---

## Practice Problems and Worked Examples

**Problem 1: Pick a text representation for a sentiment classifier.** You have 50k customer reviews. Worked answer: start with TF-IDF + Logistic Regression as a fast, interpretable baseline, then try a fine-tuned small Transformer (e.g., DistilBERT) for accuracy. Why the escalation: TF-IDF captures word importance cheaply but misses word order and context; a Transformer captures context and negation ("not good") which TF-IDF gets wrong. Evaluate F1 (imbalanced sentiment), and use the baseline to set expectations before investing compute in a Transformer. In interviews, lead with the baseline, not the fanciest model.

**Problem 2: Your NER system misses multiword names.** Explain why and fix it. Worked answer: cause — a token-level/tag-per-token architecture that does not enforce entity boundaries (BIO/BIOES labeling) or is mistuned on long entities. Fixes: 1) use the BIO/BIOES tagging scheme so the model knows entity start/continuation; 2) ensure training data has enough multiword entities; 3) use a pretrained model/embeddings that handle context; 4) add a post-processing pass that merges adjacent entity tags or uses a CRF layer for label consistency; 5) evaluate with entity-level precision/recall, not token-level. Multiword failures often come from boundary errors and under-trained spans.

**Problem 3: Compute precision, recall, and F1 for a binary classifier.** You predicted 40 positives, 30 are truly positive-flagged, and there are 25 total true positives. Worked answer: TP = 30 (predicted pos and truly pos? given cross-check), compute from a confusion matrix: precision = TP/(TP+FP); recall = TP/(TP+FN); F1 = 2*P*R/(P+R). Reasoning: precision is how many predicted positives are correct; recall is how many true positives you captured. F1 balances both. Always draw the confusion matrix before computing — it prevents arithmetic errors on wordy questions.

**Problem 4: Your chatbot gives repetitive, nonsensical replies.** Diagnose it. Worked answer: likely causes — decoder sampling settings (greedy/too-low temperature repeats, too-high temperature becomes gibberish; use top-k/top-p sampling), a model that is too small or undertrained, or training on a low-diversity corpus. Fixes: tune decoding (temperature ~0.7, top-p ~0.9, repetition penalty, beam or nucleus sampling), increase data diversity, or switch to a larger/pretrained generative model. In production prefer nucleus sampling with a repetition penalty over pure greedy for coherent, non-repetitive text.

**Problem 5: Your language model needs to handle a new language with few resources.** Worked answer: leverage multilingual pretrained models (mBERT, XLM-R) that already share multilingual representations; use transfer learning with a small annotated set; apply subword tokenization (BPE) that handles the language's morphology; use language-identification to route to the right model; consider data augmentation/back-translation to expand the small training set; evaluate per-language so the new language does not drag down overall metrics. Pretrained multilingual models are the key — you rarely train language understanding from scratch.

**Checklist for any NLP answer:**
- [ ] Did you separate understanding (encoder) vs generation (decoder) needs?
- [ ] Did you choose tokenization/representation appropriate to the data?
- [ ] Did you evaluate with the right metric (F1 for imbalance, BLEU/ROUGE for generation)?
- [ ] Did you consider context (Transformers/attention) vs local (n-gram/word) features?
- [ ] Did you include a baseline before complex models?
- [ ] Did you address data scarcity, bias, and low-resource languages where relevant?

---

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

**Q6**: What is the purpose of causal masking in decoder-only Transformers?

- A) To allow bidirectional attention
- B) To prevent the model from attending to future tokens during autoregressive generation
- C) To reduce the number of parameters
- D) To improve training speed

**Answer: B**

**Q7**: In cross-attention (used in encoder-decoder models like T5), where do Q, K, and V come from?

- A) All from the decoder
- B) Q from the decoder, K and V from the encoder
- C) All from the encoder
- D) Q from the encoder, K and V from the decoder

**Answer: B**

**Q8**: What is the primary advantage of semi-supervised learning in NLP?

- A) It eliminates the need for any labeled data
- B) It leverages large unlabeled corpora to improve performance when labeled data is scarce
- C) It always outperforms fully supervised methods
- D) It requires less compute than supervised learning

**Answer: B**

**Q9**: When compressing a BERT model for production deployment, what technique preserves the most performance?

- A) Random pruning of weights
- B) Knowledge distillation to a smaller student model
- C) Reducing the embedding dimension only
- D) Using fewer training epochs

**Answer: B**

**Q10**: How does RoPE (Rotary Position Embeddings) encode position information?

- A) By adding a learned vector to each token embedding
- B) By rotating Q and K vectors based on their position in the sequence
- C) By using fixed sinusoidal functions added to the input
- D) By appending position tokens to the sequence

**Answer: B**

---

## Summary and Key Takeaways

**The NLP pipeline in three eras**:
1. Rule-based -> statistical (bag-of-words, TF-IDF, n-grams) — sparse, no meaning.
2. Neural embeddings (word2vec, GloVe) — dense vectors where similar words are close.
3. Transformers (BERT, GPT) — context-aware representations and generation.

**Core concepts to memorize**:
- Tokenization -> embeddings -> attention -> representation. Attention weighs how relevant each token is to every other token.
- Self-attention is parallel and global (every token attends to every token), unlike RNN's sequential local memory.
- Multi-head attention lets the model attend to multiple relationship types at once.
- Positional encoding gives the otherwise order-agnostic attention its sense of sequence order.
- BERT = bidirectional encoder (understanding); GPT = causal decoder (generation).

**Evaluation metrics**: accuracy, precision/recall/F1, Bleu (precision-based), ROUGE (recall-based), Perplexity (lower = better for language modeling).

**Interview one-liners to reuse**:
- "TF-IDF weighs words by frequency in a doc vs rarity across the corpus."
- "Word2vec learns embeddings by predicting context (CBOW) or target (skip-gram)."
- "BPE (byte-pair encoding) splits rare/unknown words into known subword tokens — the standard tokenizer."
- "Attention solves the long-dependency and parallelism limits of RNNs."
- "A Transformer layer = multi-head self-attention + feed-forward + residual connections + layer norm."

**Why it matters for AI engineering**: LLMs are scaled-up Transformers. Grasping tokenization, attention, and the encoder/decoder split is the difference between using models blindly and engineering them — prompt design, RAG, and fine-tuning all build on this.

---

## Quick Reference Cheat Sheet

**Text representation ladder**:
- Bag-of-words / TF-IDF — sparse counts, no semantics; good cheap baseline.
- Word2vec / GloVe — static dense vectors; similar words nearby; no context.
- ELMo — contextual static; BERT — bidirectional contextual; GPT — causal contextual/generation.
- Subword (BPE/WordPiece) — splits rare words into known pieces; the standard tokenizer today.

**Key model pieces**:
- Self-attention — weighted combination of all tokens (each token attends to every other).
- Multi-head — several attention views per layer (e.g., 12 heads), head dim ~64.
- Positional encoding — injects order into order-agnostic attention.
- Residual + LayerNorm — stabilizes deep stacks (called a "Transformer block").

**Architecture choice**:
- Encoder-only (BERT): classification, NER, similarity, extraction.
- Decoder-only (GPT): generation, chat, reasoning, code.
- Encoder-decoder (T5/BART): translation, summarization, conditional generation.

**Metrics**:
- Classification: accuracy (only if balanced), precision/recall/F1, AUC-ROC.
- Generation: BLEU (precision-style), ROUGE (recall-style), chrF, perplexity (lower better).
- Clustering/sim: purity, silhouette, cosine similarity.

**Important gotchas**:
- Token is not a word: 1 token ≈ 0.75 English word; watch token counts for cost and context.
- TF-IDF & embeddings give very different nearest neighbors — match the method to the task.
- Preprocessing (normalize, lowercase, segment) massively affects traditional NLP and barely affects Transformers.
- Diagnostics: check per-class F1, error samples, and calibration — not just the headline number.

**Interview one-liners to reuse**:
- "BPE tokenization is why Transformers can handle any word — rare ones split into known subwords."
- "Attention is all you need: every token sees every token, weighted; that's the parallelism and the long-range power."
- "Encoder for understanding, decoder for generating, encoder-decoder for transforming."
- "Perplexity is the exponential of next-token cross-entropy — lower means the model is less surprised."
- "Start with a TF-IDF baseline before a Transformer; know the delta you're paying for."

---

## Next

- `11-llms/interview/qa.md` — LLM prompt engineering and application design
- `09-dl/interview/qa.md` — Deep learning fundamentals (CNNs, RNNs, optimization)
- `12-rag/interview/qa.md` — RAG systems and vector databases
- `15-eval/interview/qa.md` — Evaluation frameworks and metrics for NLP/LLM systems
- `placement/10-nlp/practice/` — Hands-on NLP practice files
