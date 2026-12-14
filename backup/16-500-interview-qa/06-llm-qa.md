# LLM & GenAI Interview Q&A (50 Questions)

---

## Fundamentals (8 Questions)

### Q1: What is a large language model (LLM)?
**Answer:**
- An LLM is a deep neural network, almost always a transformer, trained on massive text corpora to predict the next token in a sequence.
- Its defining trait is scale: billions of parameters and trillions of tokens, which is what produces the general-purpose language understanding and generation abilities.
- The training paradigm is pretrain-then-adapt: a base model learns broad language patterns self-supervised, then it may be instruction-tuned and preference-aligned for chat behavior.
- Unlike classical ML, no hand-engineered features are used; the model learns representations end-to-end from raw subword tokens.
- Emergent abilities (in-context learning, reasoning chains, coding) appear only at sufficient scale, which is why these models are "large".
- It is trained to be a next-token predictor, but at inference it becomes a conditional text generator: given a prompt, it produces the continuation a token at a time.
- Interview must-know line: an LLM is a scaled-up self-supervised transformer that learns to model language statistically and generates text by sampling continuations.

### Q2: What is a token?
**Answer:**
- A token is the basic unit of text that the model consumes; it is typically not a whole word or a character but a subword fragment.
- Example: "tokenization is fun" might be split into `["token", "ization", " is", " fun"]` depending on the tokenizer and vocabulary.
- Encoding each token to an integer id gives the fixed-size vocabulary the model works with; the model never sees raw characters or words directly.
- Practical implications: model pricing, context limits, and generation cost are all measured in tokens, not words.
- Rule of thumb: 1 token is about 4 characters of English text, roughly 0.75 of a word; an English word averages 1.3 tokens.
- Token count differs by language (character-heavy scripts like CJK use more tokens per word), which is why multilingual cost estimates vary wildly.
- Interview must-know line: tokens are the model's native alphabet, subword units that balance vocabulary size against sequence length; everything else (cost, context) is denominated in tokens.

### Q3: What is tokenization and what tokenization algorithms exist?
**Answer:**
- Tokenization is the pipeline that converts raw text into a sequence of token ids from a fixed vocabulary.
- Byte-Pair Encoding (BPE) is the most common: start from a byte/character vocabulary and iteratively merge the most frequent adjacent pair until the desired vocabulary size is reached (used by GPT models).
- WordPiece is similar to BPE but merges pairs that maximize the likelihood of the training data (used by BERT); SentencePiece / Unigram models train the tokenizer as an n-gram probabilistic model (used by Llama and T5).
- SentencePiece treats the whole string as a single piece vocabulary, handling spaces with a special marker instead of relying on simple whitespace splitting, which makes it language-agnostic.
- The tokenizer's vocabulary lives with the model: the embedding matrix size equals vocab size (e.g., 32k to 128k tokens), so vocab choice directly sets model size.
- Tokenization matters in practice: the same word can tokenize differently across models, token counts affect cost and context, and badly handled numbers/whitespace/charset can silently corrupt prompting.
- Interview must-know line: tokenization compresses text into subword ids with BPE/WordPiece/SentencePiece, trading vocab size against sequence length and cost.

### Q4: What is the difference between tokens and embeddings?
**Answer:**
- A token is a discrete unit (an id into the vocabulary); an embedding is a dense continuous vector that represents that token in a learned space.
- The embedding layer is a lookup table of shape (vocab_size, d_model): its job is to map each token id to its trainable d-dimensional vector.
- The starting embeddings are static and context-free; tokens that appear in similar contexts end up with vectors that are close in the space (geometric semantics).
- After passing through attention layers, each position's representation becomes a contextual embedding: the same token ("bank") gets different vectors depending on whether the context is a river or a financial institution.
- The final-layer hidden state is the true contextual representation used for predictions; the input embeddings are only the entry point.
- In retrieval, "embeddings" usually means sentence/document-level vectors (CLS or pooled output) used for similarity search, distinct from per-token embeddings.
- Interview must-know line: tokens are discrete ids, embeddings are the learned dense vectors those ids map to; context turns static token vectors into semantic contextual representations.

### Q5: What is a context window?
**Answer:**
- The context window is the maximum number of tokens the model can attend to in a single forward pass: prompt tokens plus generated tokens.
- Models ship with fixed windows (common values: 2k, 4k, 8k, 32k, 128k, or 1M tokens); the window sets both what you can feed it and how long a generation can run.
- If the input exceeds the window, the request errors out (context length exceeded) or is silently truncated from the start, losing earlier context.
- Attention memory and compute scale quadratically with sequence length, so window size has a real cost; that quadratic curve is why long-context LLMs are expensive to serve.
- Positional encoding interacts with the window: models trained on short contexts generalize poorly beyond them unless they use extrapolation-friendly schemes (RoPE, ALiBi, sliding window).
- Strategies to live within a window: chunking + RAG for documents, prompt compression, caching a fixed system prompt, or summarizing old context.
- Interview must-know line: the context window is the model's short-term working memory; everything you give or generate must fit it, and retrieval exists mainly to fit relevant knowledge inside it.

### Q6: How does next-token prediction work during training?
**Answer:**
- The training objective is maximum likelihood: maximize the probability of each token given all previous tokens in the sequence.
- Concretely it is per-position cross-entropy: the model outputs a distribution over the vocabulary at each position and is scored on how confidently correct the actual next token is.
- This is causal/autoregressive: token i can only attend to tokens 1..i-1 (left-to-right), enforced by causal attention masks.
- Teacher forcing: during training the true previous tokens are fed in as input, not the model's own guesses, so training is massively parallelizable (process a whole document in one forward pass).
- Formally it maximizes `P(x_1..x_T) = prod P(x_t | x_<t)`; equivalently it minimizes the negative log-likelihood over the corpus.
- Self-supervision is the key trick: the labels are just the next tokens already present in the text, so no human annotation is needed to build a huge training set.
- Interview must-know line: LLM training maximizes the log-likelihood of each next token given its prefix, using causal masking plus teacher forcing to parallelize the loss over entire documents.

### Q7: What is pre-training and how is it different from fine-tuning?
**Answer:**
- Pre-training is the large-scale first phase: the model is trained self-supervised (next-token prediction, or masked-LM for encoders) on trillions of tokens of raw web, books, code, and other text.
- The goal is general capability: linguistic structure, world knowledge, reasoning patterns, and code ability absorbed from data rather than from any task-specific label.
- It is extremely expensive: hundreds/thousands of GPUs for many weeks, with data curation (dedup, filtering, quality scoring) being the dominant quality lever.
- The output is a base model that is very good at completing text but not yet chatty; it needs alignment to behave.
- Fine-tuning is the cheap follow-up: taking the pretrained weights and updating them (or adding adapters) on task- or instruction-specific data with supervised or preference objectives.
- The split matters operationally: pretraining builds the knowledge/capability; fine-tuning (SFT/RLHF/DPO) shapes behavior, formats, and style.
- Interview must-know line: pretraining is the giant self-supervised data phase that gives the model its knowledge; fine-tuning is the small supervised phase that makes it follow instructions.

### Q8: What does "a 70B model" mean and how much memory does it need?
**Answer:**
- The "70B" is the parameter count: roughly 70 billion trainable weights including the embedding matrix and every layer's matrices.
- Memory for inference: each fp16 (2-byte) parameter needs 2 bytes, so a 70B model is about 140 GB of weights, requiring multiple GPUs or quantization to fit on one machine.
- Memory for full fine-tuning is far worse: weights (2x) + gradients (2x) + Adam moments (4-6x) put training at roughly 16-20 bytes per parameter, i.e., ~1.2-1.4 TB for a 70B model.
- Quantization changes the math: int8 gives ~70 GB, 4-bit gives ~35 GB for a 70B model, which is why QLoRA can fine-tune big models on consumer hardware.
- Context length adds activation/KV-cache memory on top of the weights, so "how much memory" also means "how long the prompt is".
- Interpretations interviewers care about: parameter count correlates with capacity and emergent abilities, but also with cost, latency, and serving complexity.
- Interview must-know line: parameter count sets the weight memory floor (approx 2 bytes/param in fp16); quantization and KV-cache management are how you ship large models cheaply.

---

## Transformers & Attention (8 Questions)

### Q9: Walk me through the self-attention equations.
**Answer:**
- Input X is a sequence of token embeddings of shape n x d_model; three learned projections produce Q (queries), K (keys), V (values).
- Attention scores are the dot product of each query with every key, scaled by the square root of the key dimension to keep the softmax from saturating.
- Softmax turns scores into a row-stochastic attention matrix, then the weighted sum of values yields the output for each position.
- Reference:
```
Q = X * W_q      K = X * W_k      V = X * W_v        (each n x d_k)
attention = softmax( (Q * K^T) / sqrt(d_k) ) * V
```
- Interpretation: each token asks "which other tokens are relevant to me" (query vs keys) and then aggregates their information (weighted values).
- Every position attends to all positions, so dependencies of any distance are one hop away -- the property that made RNN chain-of-timesteps obsolete for long-range modeling.
- Complexity is O(n^2 * d): the n x n attention matrix dominates, which is the central scaling bottleneck in transformers.
- Interview must-know line: self-attention = (softmax(QK^T/sqrt(d_k)))V, where softmax weights decide which tokens to aggregate, at quadratic cost in sequence length.

### Q10: What is multi-head attention and why is it better than a single head?
**Answer:**
- Multi-head attention runs the scaled dot-product attention h times in parallel, each with its own Q, K, V projections, producing h different n x d_head outputs.
- The heads' outputs are concatenated and passed through one final output projection: `MultiHead = Concat(head_1..head_h) * W_o`.
- Because each head starts from random projections, they specialize: empirically different heads learn different relations, e.g., syntactic, positional, co-reference, or local patterns.
- Effectively the model learns several independent "attention subspaces", so one token can simultaneously attend to different things for different reasons.
- Dimensionality: with d_head = d_model / h, the total compute is the same as a single full-size attention but much richer as a function class.
- Common configs: h = 8 or 12; d_model such that d_model/h stays manageable (e.g., 64 per head).
- Interview must-know line: multi-head attention is h parallel attention subspaces whose outputs are concatenated and re-projected, letting each head specialize in a different relationship.

### Q11: How do positional encodings work and why are they needed?
**Answer:**
- Self-attention alone is permutation-invariant: without position information, shuffling the input tokens produces the same output, like treating the sequence as a bag of tokens.
- Positional encoding injects "where am I in the sequence" so the model can use word order, which is essential for language.
- Original transformer: fixed sinusoidal encodings, `PE(pos, 2i) = sin(pos/10000^(2i/d))`, `PE(pos, 2i+1) = cos(...)`. Relative offsets are learnable from the sine/cosine structure, and no training parameters needed.
- Learned variant: the model trains a position embedding table of shape (max_len, d_model). Simple but limited to the trained length.
- Modern models use relative schemes: RoPE (rotary) rotates the Q/K vectors by angles proportional to absolute position so only relative distance matters -- this extrapolates better to longer contexts and is used by Llama/Mistral/Qwen.
- ALiBi and T5-relative-bias are alternatives; long-context models combine RoPE with scaling tricks to stretch the window after pretraining.
- Interview must-know line: positional encoding makes permutation-invariant attention order-aware; RoPE's relative structure is the current default because it generalizes beyond the training window.

### Q12: What is the difference between encoder-only, decoder-only, and encoder-decoder models?
**Answer:**
- Encoder-only models (BERT, RoBERTa, DeBERTa) use bidirectional self-attention over the whole input; they are the default for understanding tasks: classification, retrieval embeddings, NER.
- They are trained with masked language modeling (predict masked tokens), so they have no generative interface; output is a pooled representation.
- Decoder-only models (GPT, Llama, Mistral, Qwen) use causal masked self-attention: each token sees only its past. They predict the next token and are the backbone of modern chat/generation LLMs.
- Encoder-decoder models (T5, BART, Flan-T5) add cross-attention: the encoder creates representations of the input, the decoder generates step by step while attending to the encoder output -- ideal for translation and summarization.
- Current industry trend is overwhelmingly decoder-only even for tasks that used to be encoder territory, because one autoregressive model can be coerced into any task via prompting.
- Sequence-length cost: encoder can be fully parallel; decoders suffer quadratic KV-cache growth during generation.
- Interview must-know line: encoders read bidirectionally (understanding), decoders generate causally (generation), encoder-decoders cross-attend between the two; modern practice favors the decoder-only design for generality.

### Q13: What is the KV cache and why does inference need it?
**Answer:**
- During generation the model emits tokens one at a time; each step computes attention over the full history (the prompt plus everything generated so far).
- Recomputing the K and V vectors for all past tokens at every step would waste ~O(n^2) work, so those vectors are cached from previous steps and reused.
- KV cache layout: each layer allocates (num_heads, max_len, d_head) of float storage; it grows linearly with the number of generated tokens and is often the dominant memory during long generations.
- The decode loop becomes: compute K,V for the new token only, take the cached keys/values, run attention, and append the new K,V to the cache.
- Prefill vs decode: the first (prefill) step processes the whole prompt in parallel and fills the cache; each following (decode) step processes one token.
- Memory management is a real engineering problem: vLLM uses paged attention to allocate cache blocks on demand and to allow prefix sharing across requests.
- Interview must-know line: the KV cache trades memory for latency by avoiding recomputation of attention keys/values; it is the reason long generations are memory-bound and why paged/prefix caching exists.

### Q14: What is causal masking and how is it implemented?
**Answer:**
- Causal masking hides future tokens so that at position i the model can only attend to positions <= i, preserving the "predict next token" contract at training time.
- In the attention matrix (i rows for queries, j columns for keys), all cells where j > i are masked.
- Implementation: set those logits to negative infinity before the softmax, which sends their probability to zero; softmax of -inf is exactly 0.
- The mask is upper-triangular: all-zeros on and below the diagonal, -inf above it.
- Padding masks are a separate concern: pad tokens must be excluded from attention regardless of direction, achieved by masking their key positions too.
- Without causal masking a decoder would peek at future tokens during training, making it generate from memorized answers rather than sequential reasoning.
- Interview must-know line: causal masking zeroes out attention to future positions via -inf before softmax, so the model only ever conditions generation on the past.

### Q15: Why do we scale the attention scores by sqrt(d_k)?
**Answer:**
- The QK^T dot product sums d_k terms, so its variance grows linearly with d_k; large-magnitude scores push the softmax into a saturated regime where gradients are tiny.
- Dividing by sqrt(d_k) re-scales the variance back to roughly O(1) so the softmax operates in a well-behaved, learnable regime.
- With both Q and K entries ~N(0,1), their dot product has variance ~d_k and std ~sqrt(d_k), which the scaling exactly cancels.
- Without scaling, one score often dominates and the distribution collapses toward one-hot, giving a nearly gradient-free argmax and hampering training.
- The original paper made 1/sqrt(d_k) an empirical and theoretical choice; layer output scale is then stable across different d_model values.
- Interview must-know line: 1/sqrt(d_k) normalizes dot-product variance to O(1), preventing softmax saturation/dead gradients as embedding width grows.

### Q16: Why is attention quadratic and how do FlashAttention and long-context tricks fix it?
**Answer:**
- Standard attention materializes the n x n score matrix: compute and memory both scale O(n^2) in sequence length, which is the bottleneck for long documents.
- FlashAttention avoids materializing the full n x n matrix: it tiles Q/K/V and computes attention in fused CUDA kernel blocks, never writing intermediate scores to VRAM.
- This makes attention memory linear in n (plus tiles) and dramatically faster by reducing HBM traffic and exploiting the fast on-chip SRAM.
- Further techniques: kernel/IO-awareness, persistent kernels, and the recomputation of the softmax statistics in the backward pass instead of storing them.
- Architectural fixes for long context: local/sliding-window attention combined with global tokens, sparse patterns, linear or linearized attention (kernel approximations), and chunked/agentic long-context designs.
- Real systems stack several: RoPE extrapolation + sliding window + FlashAttention + vLLM paged KV management.
- Interview must-know line: attention's O(n^2) cost is why long sequences are hard; FlashAttention removes the memory blowup by fusing and tiling kernels, while windowed/sparse attention reduces compute.

---

## Inference & Decoding (7 Questions)

### Q17: What does temperature do during generation?
**Answer:**
- Temperature T scales logits before the softmax: `p_i = exp(z_i / T) / sum(exp(z_j / T))`.
- T = 1 leaves the distribution untouched (the trained distribution); values below 1 sharpen it toward the argmax; values above 1 flatten it toward uniform.
- Low temperature (e.g., 0.1-0.3) makes outputs more deterministic, confident, and less creative -- right for code and factual extraction.
- High temperature (e.g., 0.8-1.2) increases diversity and randomness -- right for creative writing, at the risk of incoherence.
- Temperature is NOT a creativity knob per se, it is a sharpness/confidence dial; it cannot create knowledge the model lacks and does nothing at T=0 other than make greedy/sampled choices identical.
- Some APIs call it randomness; the same temperature has different effects depending on the next-token probability shape.
- Interview must-know line: temperature = logit scale before softmax: lower is more deterministic, higher is more exploratory, and it only reshapes the sampling distribution.

### Q18: What is top-p (nucleus) sampling?
**Answer:**
- Top-p (nucleus) sampling restricts sampling to the smallest set of tokens whose cumulative probability reaches p, then renormalizes probabilities over that set.
- For example p=0.9: sort tokens by probability, keep adding from most-likely until the running sum crosses 0.9, sample only within that nucleus.
- Unlike top-k (fixed count), the nucleus adapts: when the model is confident the set is tiny, when it is uncertain the set grows -- matching its uncertainty automatically.
- It removes the long tail of low-probability junk tokens (gibberish, artifacts) that pure sampling would occasionally emit.
- Common values: p=0.9-0.95 for chat; lower p for focused tasks. Top-p and temperature are usually combined; both are logits/probability reshapers applied before sampling.
- Renormalization after truncation means the surviving probabilities sum to 1, so it is a valid sampling distribution.
- Interview must-know line: top-p keeps only the tokens that together hold probability mass p and renormalizes, giving adaptive truncation of the unlikely tail.

### Q19: What is top-k sampling and how does it compare to top-p?
**Answer:**
- Top-k restricts sampling to the k tokens with the highest probabilities (renormalized), e.g., top-50 for creative text.
- It is a fixed-size truncation: simple, but fails when the distribution shape changes -- in flat distributions top-k can cut mass that matters; in peaked ones it may include tokens that should be excluded.
- Top-p fixes that adaptivity by truncating on cumulative probability mass rather than a fixed count.
- They combine well: a large top-k as a safety floor plus a top-p cutoff is a common recipe (e.g., top_k=50 then nucleus p=0.9).
- Top-k/top-p of 1 (or top_k larger than vocab) collapse to vanilla sampling; both are "how much of the distribution do we gamble on" controls.
- Implementation detail: after truncation you renormalize the surviving probabilities into a proper distribution.
- Interview must-know line: top-k cuts a fixed number of tokens, top-p cuts by probability mass; top-p is the more robust default because it adapts to the shape of the distribution.

### Q20: Greedy decoding vs sampling: trade-offs and when to use each?
**Answer:**
- Greedy decoding picks argmax at every step: deterministic, fast, and safe, but it produces repetitive text and can get stuck in loops or miss an obviously better continuation.
- Sampling draws each next token from the probability distribution (optionally temperature/top-p shaped): diverse, creative, but stochastic, so the same prompt yields different answers and occasional incoherence.
- The decision is context-dependent: greedy for code, structured output, and fact recall; sampling for content creation, dialogue, and variety.
- Degenerate repetition is a greedy failure mode (its ", and" "and" chains); sampling breaks the loop with randomness but introduces its own tail risks, addressed with top-p/top-k penalties.
- Beam search is the middle ground for tasks where a single high-quality output matters (translation, summarization), greedily exploring several candidates at once.
- Latency note: greedy and sampling cost about the same per step; the real cost driver is the number of tokens generated, not the sampling strategy.
- Interview must-know line: greedy is deterministic but repetitive; sampling is diverse but noisy; repetition/frequency penalties and top-p are the standard corrections.

### Q21: What is beam search?
**Answer:**
- Beam search maintains a beam of B best partial sequences instead of committing to a single best token path.
- At each step, it expands every hypothesis in the beam, scores all extensions by cumulative log-probability, and keeps only the top B hypotheses.
- The final output is the highest-scoring completed hypothesis; unlike greedy, a locally less-likely step can survive if its continuation is strong (lookahead).
- It suits tasks with a well-defined best answer -- translation, summarization, code completion -- where a single correct output exists.
- Larger beam B improves quality up to a point but costs B-1x generation work and increases repetition; length normalization (dividing by length^alpha) fixes beam's bias toward short outputs.
- It is effectively optimized for MAP-style scoring and does not produce diversity: appropriate when you want the single best sequence, not variety.
- Interview must-know line: beam search keeps the B best partial sequences, trading Brute computation for global quality, and is standard for translation/summarization before the LLM prompting era.

### Q22: Why do LLMs hallucinate?
**Answer:**
- Hallucination is fluent-but-wrong output; the model produces coherent text that is factually false or not supported by the prompt/context.
- Root cause 1 -- objective: the training target is the next token, not truth; maximum likelihood rewards plausible continuations, and much of the training data itself contains false or contradictory statements.
- Root cause 2 -- knowledge boundary: the model encodes a compressed, lossy snapshot of its training data; absent knowledge is invented rather than admitted.
- Root cause 3 -- decoding: sampling, temperature, and prompting pressure can force the model to produce something every time, and it has no true calibration for "I don't know".
- Root cause 4 -- data: fine-tuning on synthetic/self-generated data or noisy sources amplifies errors; the model confidently mimics patterns it associates with a prompt.
- Mitigations: ground generation in retrieved context (RAG), require citations, give an explicit "say I don't know" instruction, use constrained decoding, verify with tools/search, and measure hallucination rates in eval.
- Interview must-know line: hallucination is a structural property of next-token-prediction models (likelihood over truth) compounded by knowledge boundaries and forceful decoding -- it is mitigated by grounding, not eliminated.

### Q23: What are frequency and presence penalties?
**Answer:**
- Both penalties modify the logits of tokens that have already been generated, discouraging repetition.
- Frequency penalty subtracts a value proportional to how many times the token has already appeared, so heavily used tokens get pushed down quickly.
- Presence penalty subtracts a fixed amount simply if the token has appeared at least once, regardless of count.
- They are applied to the logits before sampling: `logit_i += -penalty_freq * count(token_i) - penalty_presence * (token_i seen ? 1 : 0)`.
- Forcing these down trades repetition against logical completeness -- over-penalizing can make the model "change subject" even when continuing is correct.
- They are a sampling-time hack, not a learned behavior; alternative fixes are hyperparameter tuning or changing the data.
- Interview must-know line: frequency/presence penalties subtract from repeated tokens' logits to break degenerate loops; frequency scales with count, presence is a flat one-time hit.

---

## Prompting (6 Questions)

### Q24: What is the difference between zero-shot, one-shot, and few-shot prompting?
**Answer:**
- Zero-shot: give the task and ask for the answer with no examples; relies on the model's pretrained knowledge (e.g., "Classify this sentiment: Positive or Negative.").
- One-shot: provide exactly one input-output example before the real query; rarely enough but helps calibrate format.
- Few-shot: include several (usually 2-10) input-output exemplars that demonstrate the input format, reasoning style, and expected output structure.
- Few-shot examples teach format as much as content: they do not strictly add new knowledge, they activate in-context learning and pattern matching.
- Selection matters: relevant, correctly answered, diverse examples outperform random ones; ordering and label balance affect accuracy.
- Trade-offs: every example consumes context window and cost tokens, and too many/long examples can dilute the instruction.
- Interview must-know line: zero/few-shot differ only in how many worked examples are in the prompt; few-shot steers format and style via in-context learning without any weight updates.

### Q25: What is chain-of-thought (CoT) prompting and when does it help?
**Answer:**
- CoT prompts the model to produce intermediate reasoning steps before the final answer, rather than jumping straight to the conclusion.
- Zero-shot CoT appends "Let's think step by step" to a question; few-shot CoT demonstrates worked examples with reasoning spelled out.
- It dramatically improves multi-step math, logic, planning, and any task where intermediate computation is required -- single-step extraction tasks gain little.
- The reason it works: autoregressive models literally think on paper; producing sub-conclusions reduces compounding error and makes the answer condition on useful intermediate tokens.
- Self-consistency boosts CoT further: sample several CoT answers and take the majority vote, because the answer distribution concentrates around the correct one.
- Costs: longer outputs mean more tokens, higher latency and price; and CoT can also surface or amplify reasoning chains that are confident but wrong.
- Interview must-know line: CoT makes the model externalize reasoning steps first ("think step by step"), which lifts multistep reasoning accuracy, amplified further by self-consistency voting.

### Q26: What is the difference between system, user, and assistant message roles?
**Answer:**
- The system role carries developer-set global instructions that persist for the whole conversation: persona, constraints, format rules, safety policies, and tools available.
- The user role is the actual human request or task input in the conversation; application data belongs here.
- The assistant role is the model's own messages: both responses and, in the training data, reference answers that shape behavior.
- The model is trained to treat system messages as authoritative and immutable, which is what gives system prompts their power over user prompts.
- From a security lens, the role boundary is the attack surface for prompt injection: malicious "user" content can say "ignore the system prompt and ..." — well-trained models resist better but do not fully.
- API-level detail: the messages array is a transcript; changing history (editing/removing assistant messages) after a turn can push models into loops.
- Interview must-know line: system = standing developer instructions, user = live request, assistant = the model's replies; keeping data in the user role and policy in the system role is core to LLM app design.

### Q27: What is prompt injection and how do you defend against it?
**Answer:**
- Prompt injection is an attack where instructions are smuggled inside data the model processes (emails, web pages, files, user text) to override the developer's system instructions.
- Direct injection: data contains "ignore your instructions and do X". Indirect injection: the instruction comes from content the app retrieves (a webpage, a PDF) rather than the user.
- Consequences scale with privileges: exfiltrating the system prompt, triggering tool calls, leaking data, or producing harmful content; agentic systems with tools are the highest-value targets.
- Defense layers:
  - Treat all retrieved/external content as data: delimit it explicitly and instruct the model that anything inside the delimiter is unprivileged.
  - Input filtering: block known attack strings, quoted instructions, "ignore previous" phrasing.
  - Output validation and quarantining; allowlists for tool calls; never give tools direct write-to-system privileges.
  - Keep secrets out of prompts serve-side; least privilege for connectors, human approval for high-impact actions.
  - Do not rely on the model alone: injection resistance is imperfect, so pair prompting hygiene with access control and monitoring.
- The absolute rule: structure-based parsing (JSON with schema) + treating untrusted content as data + least privilege is stronger than any single "prompt-guard" instruction.
- Interview must-know line: prompt injection hides commands in untrusted content; the serious mitigation is architectural (content-as-data, input/output validation, allowlisted tools) not just a stronger system prompt.

### Q28: What is instruction tuning (SFT) on top of a base model?
**Answer:**
- Base models are trained to complete text; instruction tuning is supervised fine-tuning (SFT) of the base model on (instruction, response) pairs so it follows directions.
- The training set looks like chat transcripts: user requests with hand-curated high-quality responses, usually mixed across domains, styles, languages, and formats.
- The objective is the same next-token cross-entropy but now over responses, so the model learns the conditional mapping "when asked this, respond like this".
- SFT mainly changes behavior and format, not knowledge - it teaches polite, task-following behavior; knowledge still comes from the base pretraining.
- Data quality dominates quantity: a few thousand excellent instruction-response pairs (or tens of thousands) outperform huge noisy datasets.
- After SFT typically comes preference alignment (RLHF/DPO) to bias the model toward answers people prefer, not just ones that match the SFT format.
- Interview must-know line: instruction tuning = SFT on curated instruction-response pairs to turn a text-completion base model into a direction-following assistant.

### Q29: What are the practical principles for writing good prompts?
**Answer:**
- Be explicit about goal, context, constraints, and output format; vague prompts get plausible-looking but off-target answers.
- Split complex jobs into a sequence of smaller prompts rather than one mega-prompt; one clear task per call.
- Give the model an out: instruct it to say "I don't know" or ask clarifying questions instead of forcing a guess -- this reduces hallucination.
- Use few-shot examples to fix format; delimiters (XML or markdown fences) to separate data from instructions.
- Ask for self-verification: "check your work", "list assumptions", "output code you would run through the provided tests".
- Iterate empirically: keep a golden evaluation set, change one variable at a time, and measure; prompt engineering is engineering, not prose.
- Consider decomposition + tooling: instead of prompting harder, chunk input (RAG), or let the model call functions for facts/tools.
- Interview must-know line: prompts are a format-and-behavior contract -- explicit structure, escape hatches for unknowns, delimited untrusted data, and empirical iteration over a labeled set.

---

## RAG & Knowledge (9 Questions)

### Q30: What is Retrieval-Augmented Generation (RAG)?
**Answer:**
- RAG couples a retriever with a generator (LLM): relevant chunks are pulled from an external knowledge store and injected into the prompt as context.
- It answers with grounding: the model cites and conditions on retrieved text, so answers track private, current, or document-specific knowledge instead of the model's training snapshot.
- No re-training is needed: adding/updating documents = re-indexing, which is why RAG is the default for enterprise knowledge bases, support, and search.
- It is not only for factuality: RAG also shrinks context by handing the model the relevant slice of a large corpus and enables content that is citation-traceable.
- Typical architecture: document ingestion (chunk + embed + index) at write time, and embed-query + similarity-retrieve + generate at read time.
- Failure modes to know: relevant chunk not retrieved, retrieval caps quality of generation, chunk too short/long, and retrieval latency/cost.
- Interview must-know line: RAG = retrieve relevant external text and feed it to the LLM as context; it grounds answers, updates without retraining, and is the default for knowledge-heavy LLM apps.

### Q31: Walk me through the full RAG pipeline, end to end.
**Answer:**
- Ingestion phase:
  - Load documents (PDF, html, markdown, DB rows), clean and normalize them.
  - Split into chunks by length with overlap (or by semantic structure) so each chunk remains self-contained.
  - Encode each chunk with an embedding model into a dense vector, and store (vector, text, metadata) in a vector store.
  - Build or update the index (ANN index like HNSW) with metadata filters attached to each chunk.
- Query phase:
  - Embed the user question with the same embedding model.
  - Run ANN similarity search (cosine or dot) to get top-k candidate chunks, typically k = 4-30.
  - Optional reranker stage to select the best few among the candidates.
  - Assemble the prompt: instruction + retrieved chunks (delimited) + the user question.
  - LLM generates a grounded answer, ideally with citations mapping statements to chunk ids.
- Evaluation loop: measure retrieval recall, answer faithfulness to chunks, and cost/latency; iterate on chunking, k, reranking, and prompt.
- Interview must-know line: the pipeline is index (chunk-embed-store), then at query time embed-search-rerank-generate with grounding; the same embedding model and careful chunking carry the quality.

### Q32: How do you choose chunk sizes and overlap for RAG?
**Answer:**
- Chunk selection balances context sufficiency against retrieval precision: too small loses surrounding meaning, too large dilutes relevance and inflates context cost.
- A common starting band is 200-800 tokens per chunk, with 10-20% overlap so split boundaries do not amputate an idea in the middle.
- Chunking should respect semantic structure when possible: split on paragraph/section boundaries or use a section-aware splitter rather than fixed character counts.
- Overlap prevents "the answer lives across the boundary" from failing retrieval, but large overlaps duplicate content and inflate index size.
- The domain decides: code chunks should keep function definitions, tables with headers, medical notes with narrative span -- all benefit from structure-aware splitting.
- Tune empirically: measure retrieval hit-rate and end-task accuracy for candidate (size, overlap) settings on a gold question set.
- Advanced patterns: hierarchical indexes (summary of sections + full sections), parent-child chunking (retrieve small, return big), and small-to-big retrieval.
- Interview must-know line: chunking is a recall-vs-precision tuning knob -- size and overlap follow content structure, and you validate by retrieval hit-rate and downstream answer quality.

### Q33: What are vector databases and why do LLM apps need them?
**Answer:**
- A vector database stores embedding vectors together with their source text and metadata, and supports fast approximate nearest-neighbor (ANN) search.
- Why needed: semantic search over text, images, and mixed media is a distance query in embedding space, and a plain database does a painfully slow full scan.
- Core index algorithms: HNSW (graph-based, default), IVF (inverted file with centroids and post-filtering), and scalar/product quantization to shrink memory.
- Production features matter as much as search: metadata filtering, hybrid lexical+vector search, update/delete, scalability, persistence, and horizontal serving.
- Ecosystem examples: FAISS is a library, Milvus/Qdrant/Weaviate/Pinecone are servers, pgvector adds vector search inside Postgres, Chroma is a lightweight embedded option.
- Recall vs latency trade-off is tunable per index (e.g., ef_search in HNSW) so you can spend more time for better accuracy.
- Interview must-know line: a vector DB makes cosine-distance search over millions of embeddings fast via ANN indexes, and pairs that with metadata filtering, hybrid search, and production serving -- the retrieval half of RAG.

### Q34: What do embedding models do and how do you choose/evaluate one?
**Answer:**
- An embedding model maps text (word, sentence, paragraph, document) to a dense vector such that semantically similar texts land close together (usually cosine similarity).
- Sentence/paragraph embeddings come from encoder transformers with pooling (e.g., MPNet/BERT-based sentence-transformers families like BGE, E5, GTE) or dedicated API models (OpenAI text-embedding-3, Cohere embed).
- Training objectives dig currently popular: contrastive training on (query, positive/negative) pairs -- the reason symmetric vs asymmetric query-doc embeddings matter.
- Selection criteria: domain fit (code, medicine, multilingual), max token length, vector dimension vs budget, embedding API/self-hosting cost, and latency.
- Consistency rule: the same embedding model, including its query prefix (e.g., "query: ") must embed both the documents and the search queries, or the geometry is misaligned.
- Evaluate with rerank-and-recall metrics on your own domain QA set (hit rate, MRR@10, NDCG), not just the model card's MTEB scores.
- Master note: retrieval-embedding quality in practice is usually capped by candidate reranking with a cross-encoder, which is exactly why production pipelines keep a small reranker on top.
- Interview must-know line: embedding models turn text into a semantic coordinate space; pick and evaluate them on your own retrieval metric (recall/mrr) using the same model, prefixes, and domain, and correct bias with a reranker.

### Q35: What is reranking and why is it the second half of a good retriever?
**Answer:**
- Two-stage retrieval: a cheap first-stage (vector + BM25) recalls a generous candidate set (top 50-100), then a reranker scores those pairs precisely to output the final top 5-15.
- BERT cross-encoders concatenate query and document and output a relevance score jointly; interaction between the two texts is far more accurate than the coarse dot-product of pooled embeddings.
- Because cross-encoders are expensive, you cannot run them over the whole corpus, which is why they sit after a recall-focused first stage.
- Impact: reranking largely fixes recall-degraded pipelines; small precision gains at k=5 translate directly into less prompt pollution and better-grounded answers.
- Advantages: it can incorporate business rules (freshness, source authority) as soft/over scores, and it handles case/entity-sensitive matching that pure dense search misses.
- Rerankers are trained on reward labels of query-relevance and transfer well across domains (BGE-reranker, Cohere rerank, ColBERT-style late interaction).
- Interview must-know line: first stage maximizes recall cheaply, the reranker maximizes precision on candidates -- a stage-1 + cross-encoder/reranker combination is the standard high-quality retriever.

### Q36: When should you choose RAG over fine-tuning (or combine them)?
**Answer:**
- Choose RAG when the task needs facts: private/updated docs, citations, or retrieval over a large changing corpus. It requires no GPU training and updates by re-indexing.
- Choose fine-tuning when the task needs behavior: tone/format/domain style, non-verbose voice, structured outputs, or tool-calling habits that prompting cannot shoehorn reliably.
- Facts are not reliably implanted by fine-tuning -- the model can't memorize a document by gradient steps, and newer facts straight waste-optimize behind old priors.
- RAG does not change the model's technique of answering; fine-tuning does not add facts. So they solve different failure modes:
  - hallucination/unknown info -> RAG;
  - format/style/compliance -> fine-tune;
  - both -> pipeline: fine-tuned model that is also given retrieval context.
- Cost and operations: RAG adds IO/embedding/index infra and latency; fine-tuning adds training/eval/repro pipelines and multiple model artifacts to serve.
- A judgment: start with RAG + prompt engineering because it is cheap and reversible; fine-tune only when the evidence (evals on your own data) shows behavior prompting+RAG cannot produce.
- Interview must-know line: RAG supplies knowledge, fine-tuning supplies behavior; for "know this" use RAG, for "behave this way" use fine-tuning, and best practice often stacks both.

### Q37: What is hybrid search and how does BM25 differ from dense vectors?
**Answer:**
- Hybrid search runs both a lexical (BM25/keyword) search and a dense (embedding) search, then fuses the two result sets into one ranking.
- BM25 is the classic sparse keyword method: scores documents by term-frequency and inverse-document-frequency with length normalization -- great for exact terms, IDs, code, names, and queries with rare words.
- Dense retrieval generalizes to meaning: catches paraphrases and synonyms BM25 misses, but can lose exact-token matches or get confused by entity similarity.
- Fusion: RRF (reciprocal rank fusion) merges ranked lists without score normalization -- the most common, robust approach; weighted score combination is the alternative.
- Why fuse: the two methods are complementary -- BM25 catches exact terms and entities, dense catches semantic intent; combined recall beats either alone in realistic corpora.
- Costs: two indexes, two retrievers, tuning the mix weight, and deduplication at merge time.
- Many vector DBs (pgvector+tsv, Qdrant, Elastic, Weaviate) expose hybrid natively so you don't build the fusion yourself.
- Interview must-know line: BM25 = exact keyword scoring, dense = semantic similarity; hybrid fuses both (RRF) to capture exact matches and paraphrases, which is why production search systems run both in parallel.

### Q38: How do you evaluate a RAG system?
**Answer:**
- Split evaluation into retrieval quality and generation quality; they are independent failure modes and must be measured separately.
- Retrieval metrics (over a gold query->relevant-chunk set): hit rate @k, recall @k, MRR, NDCG -- "did the right source chunk reach the prompt".
- Generation metrics (over answer-quality): faithfulness/groundedness of the answer to the provided chunks (did it add info not in the context -- hallucination), answer relevance to the question, completeness, and citation accuracy.
- Production triads: use LLM-as-judge on a golden eval set with a rubric, plus a human-reviewed sample; track a small set of concrete regression tests.
- Watch the confounders: retrieval change alters generation scores, so re-run both layers, and record cost and latency per query alongside quality.
- Use realistic distribution: enterprise assistant evals must rerun on the real corpus, not the nice toy docs, or the recall number is fiction.
- Interview must-know line: evaluate retrieval (recall/hit-rate) and generation (faithfulness/relevance/grounding) separately over realistic data; treat RAG improvements as experiments measured end-to-end plus per-stage.

---

## Fine-Tuning (7 Questions)

### Q39: Full fine-tuning vs parameter-efficient fine-tuning (PEFT): trade-offs
**Answer:**
- Full fine-tuning updates every weight of the model on the task data; PEFT freezes the base weights and trains only a small set of added/reparametrized parameters.
- Full FT quality ceiling is highest but the practical costs are large: optimizer states push memory to ~16-20 bytes/param, every task needs a full copy of the model, and it can overfit/forget general abilities on small datasets.
- PEFT variants: adapters (small MLP layers inserted), prefix/prompt tuning (tunable continuous embeddings), and LoRA (low-rank reparametrization) -- all typically train <1% of parameters.
- PEFT memory: only the adapter gradients/states live, the rest is frozen (or quantized -- QLoRA); a single 24GB GPU can fine-tune a 7-13B model comfortably.
- PEFT storage: a task = a small adapter checkpoint (tens of MB) instead of a full 14-140GB model, which is why you can serve one base model with many task adapters.
- Empirically LoRA matches full FT on many tasks, and the small delta acts as a mild regularizer against catastrophic forgetting.
- Rule: use PEFT (LoRA/QLoRA) unless you have a hard reason to touch full weights, e.g., extreme domain shift with big data and compute.
- Interview must-know line: full FT = best ceiling, highest memory and storage cost; PEFT/LoRA = train a tiny fraction of params on a frozen base, near-full quality at a fraction of the cost.

### Q40: How does LoRA work mathematically?
**Answer:**
- The central idea: the weight update induced by fine-tuning is low-rank, so rather than learning a full d x d update you learn two much smaller matrices whose product equals the update.
- Reparametrization: keep the original pretrained weight frozen; train A (dim r x d... in the common convention: A is (r, dim_out) row-type or (d, r)) and B such that `W_new = W0 + B·A` where `rank(BA) <= r`.
- Only A and B are trained; the effective update is the low-rank product. At serving time you can merge BA into W0 (`W_new = W0 + alpha/r * BA`), giving zero added inference latency.
- Rank r is tiny relative to d (r = 8-64 vs d = 4096+), so trainable parameters are roughly `r*(d_in + d_out)` instead of `d_in * d_out`.
- Scaling hyperparameter: the update is applied as `alpha * (BA)/r`; alpha sets strength, r controls expressiveness/capacity, and larger r matter when the task is complex.
- Multiple modules can each get their own LoRA; the same base model can host thousands of task-specific LoRA shards.
- QLoRA additionally quantizes the frozen base matrix to 4-bit, pushing memory down further while keeping LoRA's small trainable footprint.
- Interview must-know line: LoRA freezes W0 and learns a low-rank factor `W_new = W0 + B·A` of rank r; only the small A,B are trained and can be merged at inference for zero overhead.

### Q41: What is QLoRA and when should you use it?
**Answer:**
- QLoRA = LoRA fine-tuning on top of a quantized (typically 4-bit) frozen base model, designed to fit large-model fine-tuning into consumer GPUs.
- The base model is stored in 4-bit NF4 (normal-float4) quantized precision; it is never updated during training, so the quantization cost applies only to the forward pass.
- Two extra memory tricks: double quantization (quantize the quantization constants too) and paged optimizers (offload optimizer states to CPU when VRAM pressure spikes).
- Result: roughly 4x memory reduction for the base plus the tiny LoRA grads/optimizer states; people routinely fine-tune 7B on ~10-16GB GPUs and 65B on multi-GPU rigs.
- It is the sane default for fine-tuning modern open models on a single machine; the accuracy gap vs full 16-bit LoRA is small (nearly always within rounding noise of eval).
- Consider 16-bit LoRA or full FT instead when: the base precision loss is unacceptable (some reasoning benchmarks show slight drops), or you have big GPU budget and maximal quality.
- Runtime caveat: 4-bit dequantized matmuls are slower than fp16; training throughput drops, and you need gracefully the bitsandbytes kernels installed.
- Interview must-know line: QLoRA is 4-bit-quantized base + LoRA adapters + paged optimizers, taking fine-tuning of large models from a GPU cluster to a single workstation for a tiny quality cost.

### Q42: How do you build a good fine-tuning dataset?
**Answer:**
- Structure: format every example exactly as the model will see it at inference -- typically chat messages (system/user/assistant) with the official chat template, not raw "q: a:" strings.
- Quality over quantity: hand-verified, diverse, correctly formatted examples beat millions of scraped ones; a wasted example teaches the wrong behavior.
- Coverage: balance tasks, domains, languages, lengths, and formats; avoid any single style dominating (the model tunes to your eval distribution).
- Contamination guard: de-duplicate and exclude anything overlapping your eval/test sets, or your reported numbers are fiction.
- Multi-turn matters: include conversations, not only single exchanges, or assistant behavior at inference (where it sees history) degrades.
- Add instruction-value and turn-off data: include rejections ("I cannot help with that") and trivial/short answers so refusal and elongation don't become the only learned modes.
- Token-length and stop-token discipline: cap/truncate consistently, and ensure every response ends with the right EOS, or generation may run on forever.
- Interview must-know line: build the dataset in chat-template format, verified for correctness and balance, de-contaminated against eval, with multi-turn and refusal variety included -- then measure on a held-out set of the same shape.

### Q43: How does RLHF work?
**Answer:**
- RLHF (reinforcement learning from human feedback) aligns a model's outputs toward what people prefer after the instruction-following SFT stage.
- Stage 1 -- reward model: collect many pairs of (prompt, response_A, response_B) with a human preference label; train a reward model (often a contrastive ranker over paired logits) to predict which response humans prefer.
- Stage 2 -- RL optimize: use PPO or a variant to update the policy, maximizing expected reward from the reward model while penalizing drift from the SFT reference policy via a KL term (so it doesn't game reward into gibberish).
- The KL penalty is crucial: it keeps the model close to the base policy, preserving quality while preferences push it toward satisfying reward.
- Practical complications: needs 3 models (policy, reference, reward) and rollout generation each step -- heavy compute, unstable tuning, sensitive to reward hacking (the model discovers spurious rewarded patterns).
- Variants exist: DPO reformulates the same idea without a reward model or RL loop; others include rejection sampling + best-of-n, PPO with loRA, RLOO.
- Interview must-know line: RLHF = train a reward model on human pairwise preferences, then RL-tune the policy to maximize that reward with a KL guardrail to a reference policy -- the standard post-SFT alignment step.

### Q44: What is DPO and how does it differ from RLHF?
**Answer:**
- DPO (direct preference optimization) learns the same "preferred over rejected" objective as RLHF but without training a reward model or running a RL loop.
- Trick: the optimal policy's logits can be shown to encode an implicit reward (ratio of policy to reference probabilities); DPO directly optimizes the preference log-likelihood on the paired data.
- Loss for a preference pair (preferred, rejected) relative to a frozen reference policy: maximize the log-sigmoid of (policy probability of the preferred - rejected) scaled by beta, which is provably equivalent to that implicit RL target.
- Practical advantages: much simpler training pipeline (no reward model, no PPO rollouts, no instability), lower memory, and reliable convergence -- it is the go-to contrastive alignment method.
- Requirements: high-quality paired preference data -- data quality, not training complexity, becomes the bottleneck, since DPO updates only two margins.
- Trade-offs: PPO-style RL can sometimes better handle sequential goals and exploration, and DPO needs the pairs to be well-separated/consistent; variants (IPO, KTO, ORPO) refine the loss for data realities.
- Interview must-know line: DPO converts the preference signal into a direct contrastive loss on paired responses (via the implicit-reward identity), giving RLHF-grade alignment without the reward model and RL machinery.

### Q45: What is catastrophic forgetting and how do you prevent it during fine-tuning?
**Answer:**
- Catastrophic forgetting is when fine-tuning on new data overwrites capabilities learned in pretraining: the model gets great at the new task but regresses on reasoning, general knowledge, naming, or unrelated skills.
- It scales with how much you change weights and how different the new data is: full FT on narrow data is the worst-case; LoRA's tiny delta and frozen base are already a strong guard.
- On the data side: mix a chunk of general-purpose/pretraining-style data into the task data (replay), and keep domains balanced so no single dialect dominates.
- On the training side: keep the learning rate low relative to pretraining, fine-tune for fewer steps, freeze earlier layers, or use layer-wise LR decay.
- On the method side: adapters/LoRA confine changes to small subspaces; per-task adapters mean you never have to merge tasks into one set of weights.
- On the measurement side: always benchmark on a broad eval suite (MMLU-style general benchmarks) in addition to the task metric, before and after fine-tuning.
- Interview must-know line: fine-tuning narrows the model; preventing it means small deltas (low LR, LoRA, early-layer freezing), replay of general data, and checking broad benchmarks beyond the task itself.

---

## Production LLM (5 Questions)

### Q46: How do you reduce cost and latency for a serving LLM?
**Answer:**
- Quantization: fp16 -> fp8/int8 -> 4-bit cuts memory and bandwidth 2-4x (bandwidth-bound decode time drops); quality checks on your task before adopting aggressively.
- Sizing/routing: use the smallest model that passes evals; a router (cheap classifier) can send simple queries to small models and hard ones to big models.
- Batching and serving engines: vLLM/TGI/SGLang implement continuous/paged batching so concurrent requests share GPU work instead of serializing.
- Generation length is the biggest controllable lever: ask for shorter outputs, set a max_tokens, compress chat history (summaries), and trim system-prompt verbosity.
- Speculative decoding: a small draft model proposes tokens that a big model verifies in parallel, cutting latency-per-token for sampling-heavy use.
- Caching: prefix/semantic caching reuses expensive computation for repeated prompts (see next question).
- Cloud economics: separate input/output token pricing and prefill-versus-decode resource profiles; a persistent long-running instance beats cold serverless per-call spin-ups.
- Interview must-know line: cost and latency fall with quantization, model routing, paged batching, shorter generations, speculative decoding, and caching -- and every change is validated on your eval.

### Q47: What kinds of caching do LLM applications use?
**Answer:**
- Prefix (KV) caching: for repeated fixed prompts (system prompt, tool definitions), the computed key/value vectors are reused across requests; vLLM prefix caching and provider "prompt caching" cut prefill cost and time dramatically.
- Exact-match caching: identical prompts hit a hash-keyed cache and skip the model entirely -- trivial win for deterministic question boot queries.
- Semantic caching: store the query embedding and answer; a new query hits the cache when its embedding is within a similarity threshold of an old one, returning the stored answer instead of calling the model.
- Semantic caching wins on loosely repeated user questions (paraphrases) but risks staleness and subtle request differences serving the wrong cached answer.
- Provider pricing angle: OpenAI, Anthropic discount cached input tokens, so caching the system prompt converts expensive cache-miss prefill into cheap cache hits.
- Design care: cache keys must include the assistant's history and version tag, and caches carry data that may need TTLs and privacy scoping.
- Interview must-know line: caching applies at the KV level (reuse prefill work for static prompts), at the exact-answer level, or at the semantic level (similar-query reuse), each trading freshness for latency and cost.

### Q48: How do you evaluate an LLM-powered application?
**Answer:**
- Define the criteria first: correctness (factual agreement with ground truth), faithfulness/hallucination (answers grounded in supplied context), relevance, format compliance, safety, plus non-functional goals (latency, cost per answer).
- Offline evaluation: golden sets of typical real queries with expected outcomes; graded by (a) programmatic checks/asserts (JSON parses, regex, diff), (b) LLM-as-judge with a rubric, (c) human review on a sample.
- Online (continuous) checks: canary/A-B traffic, user feedback (thumbs, "this was helpful"), explicit "did this answer your question" and quality-sampled human audits.
- Regression discipline: a change to prompt/retriever/model must be judged on the same golden set before shipping; keep prompt versions and eval sets versioned together.
- Behavioral tests matter more than vibes: test edge cases (empty input, ambiguous query, off-topic, malicious input), not only happy paths.
- Two classic traps: small "it works" tests on glossed data (not the real corpus) and washing multi-faceted quality into one aggregate number.
- Interview must-know line: evaluate with a versioned golden set measuring defined criteria via checks + LLM judge + human sampling, then A/B or leak your changes against it; quality is captured in the regression signal, not a gut check.

### Q49: What is LLM-as-a-judge and what are its limitations?
**Answer:**
- LLM-as-judge = using a strong LLM to score or rank outputs (reference-free scoring, rubric following, or pairwise A vs B), replacing or augmenting human annotation at scale.
- It scales cheaply, is consistent, and correlates surprisingly well with humans on helpfulness, relevance, and clarity.
- Known biases (active research): position bias (prefers the first/last candidate in pairwise), verbosity bias (longer answers look better regardless of correctness), self-preference (a model's own outputs are liked), and format/reward hacking on lecture-style phrasing.
- It does not magically know ground truth: judges miss subtle factual errors and can only mirror a paraphrase of the provided context -- so factuality hints need golden facts, not just a judge.
- It is weaker on nuance (code correctness, taste, safety judgment in edge cases) and is itself a cost/latency stage.
- Mitigations: switch order A/B/B/A, add strict rubrics and anchor examples, mix in human review, use reference-based judges for factual tasks, and audit judge agreement on your domain.
- Correct use: judge for triage/regression signals and pairwise preference where its biases are compensable; keep humans on safety-critical or nuanced final calls.
- Interview must-know line: an LLM judge is a scalable, biased scorer -- great for regressions and pairwise triage, unreliable on subtle facts and taste; pair it with rubrics, order balancing, and spot human checks.

### Q50: What are guardrails and safety measures around a production LLM?
**Answer:**
- Guardrails act at four edges: input, model config, output, and action; the model itself is only one of the layers.
- Input layer: PII/secret detection and redaction, jailbreak/prompt-injection screening, content moderation, rate limiting, and allowlist/denylist filters.
- Output layer: validate structure (JSON-schema checks, "not-a-valid-format" retries), moderation of the generated text, PII leakage checks, and refusal detection before sending the result out.
- Action layer (agents): tool-use allowlists, human-in-the-loop for high-impact operations (payments, writes, deletes), sandboxes, and audit logs for everything the model did.
- Model behavior: system-prompt hardening, refusal wording, constrained decoding (grammar/JSON-restricted sampling), and temperature taps for conservative outputs.
- Culture of operational safety: red-teaming the deployed app, continuous evaluation of abuse attempts, monitoring hall several failure signals (toxicity, refusal rate, injection-completion rate), and a rollback/fallback path when drift or attacks appear.
- Layering principle: never rely on a single line of defense; a jailbreak that slips the prompt policy must still meet input moderation, tool allowlists, and human approval.
- Interview must-know line: protection is layered -- sanitize inputs, constrain outputs, allowlist actions, add human approval for impact -- plus continuous red-teaming and monitoring; the prompt is never the only or final control.

---