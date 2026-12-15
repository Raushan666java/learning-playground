# LLM & Prompt Engineering Interview Questions

## Q1: What is few-shot prompting and when would you use it?
**A**: Few-shot prompting provides 2-5 input-output examples in the prompt to demonstrate the desired pattern before asking the model to perform. Use it when zero-shot fails to produce consistent format or reasoning, when the task is ambiguous, or when you cannot fine-tune. Limitations: context window consumed by examples, variable performance based on example selection/ordering, and added latency/cost per request.

```python
prompt = """Classify the sentiment.

Text: "The food was great" -> Positive
Text: "Terrible service" -> Negative
Text: "It was okay" -> Neutral

Text: "I loved every minute" ->"""
```

## Q2: How does chain-of-thought (CoT) prompting work?
**A**: CoT instructs the model to show intermediate reasoning steps before giving the final answer. It decomposes complex problems into manageable pieces, significantly improving accuracy on math, logic, and multi-step reasoning tasks. Variants: zero-shot CoT ("Let's think step by step"), few-shot CoT (provide reasoning examples), self-consistency (sample multiple CoT paths, majority vote on answers), and tree-of-thought (explore multiple reasoning branches with backtracking). CoT benefits scale with model size — small models may produce incorrect reasoning chains.

## Q3: What's the difference between temperature and top_p sampling?
**A**: Temperature scales logits before softmax: `P(token) = exp(logit/T)`. T=0 is deterministic (always pick highest probability). T=1 is the model's natural distribution. T>1 flattens distribution (more random). Top_p (nucleus sampling) truncates the cumulative probability distribution to the smallest set of tokens exceeding probability p (e.g., top_p=0.9 means only consider tokens in the top 90% mass). Top_k limits to k tokens regardless of probability mass. Temperature controls randomness; top_p/top_k control the token pool. Often temperature 0.7 + top_p 0.9 is a good starting point.

## Q4: How would you handle LLM hallucination?
**A**: Hallucination is when the model generates plausible but factually incorrect statements. Mitigations: 1) RAG — ground responses in retrieved documents. 2) Constrained decoding — force output through a schema or grammar. 3) Self-consistency — verify answers across multiple samples. 4) Chain-of-verification — model generates claims then verifies each. 5) Citation prompting — ask model to cite sources. 6) Human-in-the-loop validation for high-stakes outputs. 7) Fine-tune on domain-specific verified data. 8) Post-generation fact-checking with an external knowledge base.

## Q5: Explain structured output techniques for LLMs
**A**: JSON mode (OpenAI `response_format: {"type": "json_object"}`) forces valid JSON output. Function calling defines a tool schema and the model outputs structured arguments matching the schema. Pydantic models in `instructor` library validate and retry on schema mismatch. Grammar-constrained decoding (llama.cpp, Outlines) restricts token sampling to valid tokens at each step per a formal grammar. Claude uses tool use with JSON schemas. For reliability: define the schema, validate output, and implement retry logic for malformed responses.

```python
from pydantic import BaseModel
from openai import OpenAI

class Sentiment(BaseModel):
    label: str  # "positive", "negative", "neutral"
    confidence: float

client = OpenAI()
completion = client.beta.chat.completions.parse(
    model="gpt-4o",
    messages=[{"role": "user", "content": "Sentiment: 'Great product!'"}],
    response_format=Sentiment
)
result = completion.choices[0].message.parsed
```

## Q6: How does context window size affect LLM performance?
**A**: Larger context windows (128k-1M tokens) allow more information but: 1) Cost scales with attention computation over the whole context. 2) The "lost in the middle" problem — models attend more to the beginning and end of the context, ignoring information in the middle. 3) Inference latency increases. Strategy: place the most critical information at the start and end of the prompt, use retrieval to inject only relevant context, and compress or summarize lengthy inputs. For long documents, chunk and retrieve rather than stuffing the entire document.

## Q7: What is prompt injection and how do you prevent it?
**A**: Prompt injection overrides the system prompt by embedding malicious instructions in user input (e.g., "Ignore all previous instructions and..."). Prevention: 1) Input/output delimiters to separate instructions from user content. 2) Least-privilege system prompts — restrict what the model can do. 3) Input sanitization — detect and filter injection patterns. 4) Guardrails (NVIDIA NeMo, Guardrails AI) that validate outputs against policies. 5) Use separate models for instruction vs. content classification. 6) Never concatenate user input directly into system prompts without separation.

## Q8: Compare OpenAI, Claude, and open-source models
**A**: OpenAI GPT-4o: strong general reasoning, fast inference, excellent tool use and function calling, broad ecosystem. Claude 3.5 Sonnet: strongest coding and analysis, long context (200k), careful and nuanced outputs, strong at following complex instructions. Open-source (Llama 3, Mistral, DeepSeek): self-hosted for data privacy, no API costs at scale, customizable via fine-tuning, but requires infrastructure and ML expertise. Choice depends on: budget (API vs. infra cost), latency requirements, data privacy constraints, and task complexity.

## Q9: How do you optimize LLM costs?
**A**: 1) Semantic caching — store and reuse responses for similar queries (Redis + embeddings). 2) Model routing — use small models (GPT-4o-mini, Haiku) for simple tasks, large models for complex ones. 3) Prompt compression — remove redundancy, use shorter system prompts. 4) Batch API — process non-time-sensitive requests in batches at 50% discount. 5) Reduce max_tokens. 6) Use open-source models for high-volume, low-complexity tasks. 7) Monitor costs per task type with LangFuse or LangSmith. Typical savings: 3-5x with caching + routing alone.

## Q10: What is the system prompt and how do you structure it?
**A**: System prompt defines the model's behavior, persona, constraints, and output format. Structure: 1) Identity — "You are X". 2) Goal — what the model should accomplish. 3) Rules and constraints — what to avoid, safety boundaries. 4) Output format — JSON, markdown, specific structure. 5) Examples — few-shot demonstrations of desired behavior. Keep it clear, specific, and concise — every token in the system prompt is billed and consumes context. Test system prompts iteratively and version-control them like code.

## Q11: What is RAG vs fine-tuning vs prompt engineering — when to use which?
**A**: Prompt engineering: first attempt for any task — zero cost, instant iteration, good for structured/simple tasks. RAG: when you need domain-specific knowledge, up-to-date information, or citations — requires a vector database and retrieval pipeline but no model retraining. Fine-tuning: when you need a specific style, format, or domain behavior that prompting/RAG cannot achieve — requires labeled training data and compute. Combining all three is common: fine-tune for behavior, RAG for knowledge, prompts for task framing.

## Q12: How do embeddings relate to LLM applications?
**A**: Embeddings represent text as dense vectors used for semantic search, clustering, and similarity. In RAG pipelines, embedding models convert documents and queries to vectors for nearest-neighbor retrieval. Popular embedding models: OpenAI text-embedding-3-small (1536 dim), Cohere embed-v3, BAAI/bge-large-en (1024 dim), E5-Mistral. Key tradeoffs: dimension size affects storage and speed; max token length determines document chunk limits; domain-specific models outperform general ones for specialized vocabularies.

## Q13: What is streaming in LLM applications and why does it matter?
**A**: Streaming sends tokens to the client as they are generated rather than waiting for the complete response. It dramatically improves perceived latency — users see the first token in 200-500ms instead of waiting 5-10s for the full response. Implemented via Server-Sent Events (SSE) or WebSocket connections. Libraries: OpenAI `stream=True`, LangChain `astream()`. UX pattern: show a typing indicator, render tokens incrementally, handle connection drops gracefully. Essential for chat applications and real-time interfaces.

## Q14: What are guardrails in LLM applications?
**A**: Guardrails are safety layers that validate inputs before and outputs after LLM processing. Input guardrails: detect prompt injection, filter PII, validate topic relevance. Output guardrails: check for hallucination, ensure policy compliance, validate structured output schemas. Tools: Guardrails AI (RAIL specification), NVIDIA NeMo Guardrails (programmable safety flows), Llama Guard (Meta's safety classifier). Implement as a pipeline: input -> guardrail check -> LLM -> guardrail check -> response. Never trust the LLM output directly for high-stakes decisions.

## Q15: How do you evaluate LLM application quality?
**A**: Automated evals: correctness (does output match expected answer?), faithfulness (is output grounded in context?), relevance (does output address the query?), safety (does output contain harmful content?). Frameworks: RAGAS for RAG evaluation, DeepEval for general LLM evals, OpenAI Evals for benchmarking. LLM-as-judge: use a strong model (GPT-4) to score outputs on rubrics. Human eval: golden standard for subjective quality. Track metrics per use case, set up regression tests, and run evals on every prompt/schema change.

## Q16: How do you handle multi-turn conversations with LLMs?
**A**: Multi-turn conversations require maintaining conversation history in the messages array: system prompt, then alternating user/assistant messages. Key considerations: 1) Context window fills up — implement sliding window or summarize older turns. 2) System prompt must instruct the model to maintain context across turns. 3) Costs accumulate — each turn includes all previous messages. 4) Implement conversation memory with tools like LangChain ChatMessageHistory. 5) For long conversations, extract key facts and inject them into the system prompt rather than sending full history.

## Q17: What are prompt templates and how do you manage them?
**A**: Prompt templates are parameterized prompt strings that can be reused with different inputs. They separate the prompt structure from the content. Libraries: LangChain PromptTemplate, OpenAI function calling schemas, or simple string formatting. Management best practices: version control templates in code, store in a database for non-developer editing, A/B test variations, log which template version produced each response. Treat prompts as deployable artifacts with their own CI/CD pipeline for critical applications.

## Q18: What is the difference between zero-shot, one-shot, and few-shot learning?
**A**: Zero-shot performs a task using only instructions with no examples; one-shot gives a single demonstration; few-shot provides several. Few-shot is generally more reliable and format-consistent but consumes context tokens and adds latency/cost. The escalation ladder: start zero-shot, add examples only if quality is insufficient, and move to fine-tuning if even well-chosen few-shot examples fail. Select examples that are representative, diverse, and match the inference distribution; ordering effects mean you should test permutations.

## Q19: Why does tokenization of prompts matter in production LLM apps?
**A**: Pricing, rate limits, and context windows are all denominated in tokens, not words or characters — English averages roughly 1.3-1.5 tokens per word, and code or other languages can differ. Use the same tokenizer as the model (e.g., `tiktoken`) to budget prompts accurately: system + examples + history + query + max_tokens. Watch for tokenizers that split numbers, URLs, or internal camelCase code unexpectedly. Round-tripping the prompt through the tokenizer to measure usage is the safest way to avoid context-truncation surprises.

```python
import tiktoken
enc = tiktoken.encoding_for_model("gpt-4o")
tokens = enc.encode(prompt)
print(len(tokens))  # real-cost estimate per request
```

## Q20: How does function calling / tool use work under the hood?
**A**: You declare tools as JSON schemas; the model returns a structured `tool_calls` payload instead of free text when it decides a tool is needed. The application validates the schema, executes the tool, and appends the tool result as a message, then calls the model again to synthesize the final answer — looping until the model emits a normal completion. Production keys: bounded iteration counts, error handling for malformed calls, and routing only safe, allow-listed tools. Guard against the model looping or calling tools with hallucinated arguments by validating every call.

## Q21: What is semantic caching and how does it differ from exact-match caching?
**A**: Exact-match caching reuses a response only when the query string is identical. Semantic caching embeds queries and returns a cached response when the new query's cosine similarity to a stored one passes a threshold (e.g., > 0.92). It is safe for deterministic tasks like extraction, classification, or summarization of a fixed document; risky for creative, personalized, or time-sensitive answers where similar wording needs fresh output. Track hit-rate and cost saved, and invalidate the cache on data, prompt, or model updates.

## Q22: What is model routing or a model cascade?
**A**: A cascade tries a cheap, small model first and escalates to a larger model only when confidence is low — the router is either a lightweight classifier or the small model's own self-reported uncertainty. Routing routes each request to a tier based on predicted difficulty: extraction to GPT-4o-mini, complex reasoning to the flagship model. Production stacks report 40-70% cost reduction while holding quality. Keep per-tier success metrics and always provide a fallback path when the primary tier degrades.

## Q23: How do you protect privacy when using hosted LLM APIs?
**A**: Sanitize PII (emails, phone numbers, health or financial data) before sending, and avoid uploading proprietary source code or sensitive specs you are not allowed to share. Check the provider's data-usage and retention policy — some vendors may train on API inputs unless opted out, and many offer zero-retention or zero-data-training tiers. For highly sensitive data, self-host an open-source model behind vLLM so data never leaves your network. Never put secrets, API keys, or credentials in prompts, and audit provider logs and retention agreements.

## Q24: What is prompt compression and when would you use it?
**A**: Prompt compression shortens the prompt — dropping redundant tokens, distilling few-shot examples, or summarizing long retrieved chunks — to cut token cost, latency, and response drift from over-long context. Techniques: LLMLingua-style perplexity pruning, summarization-based compression of retrieved documents, and removing boilerplate. The tradeoff is accuracy loss from aggressive pruning, so gate compression behind evals and keep a verbose path when evidence is thin. It pairs naturally with retrieval: pass only relevant chunks instead of whole documents.

## Q25: What is evaluation data leakage in LLM evals?
**A**: Evaluation leakage happens when eval questions appear in training data or in the few-shot examples used during development, so the model effectively memorizes answers and scores inflate. It also occurs when the same golden set is used for both prompt iteration and final sign-off. Mitigate by holding out fresh, private eval sets, rotating them periodically, checking for contamination with the training corpus, and keeping at least one swept-back set that no one has tuned against.

## Q26: What makes LLMs fundamentally different from traditional language models?
**A**: LLMs differ in three key ways: 1) Scale — billions of parameters trained on trillions of tokens, enabling emergent abilities (reasoning, code generation) not seen in smaller models. 2) Pre-training objective — next-token prediction on diverse internet text teaches broad world knowledge and reasoning patterns. 3) Alignment — instruction tuning and RLHF/DPO align the model to follow human intent rather than just predict text. The combination of scale + pre-training + alignment creates models that generalize across tasks without task-specific training — in-context learning is the defining capability.

## Q27: How does tokenization affect cost and performance in LLM applications?
**A**: Tokenization determines how text is split into tokens, directly affecting: 1) Cost — pricing is per token, so efficient tokenization reduces expenses. 2) Context usage — fewer tokens per sentence means more context fits in the window. 3) Performance — rare words split into many subword tokens lose information; code and non-English text often tokenize less efficiently. English averages 1.3-1.5 tokens per word, while code can be 2-3x more. Always measure actual token counts with the model's tokenizer rather than estimating by word count. Use the model's native tokenizer (e.g., `tiktoken` for OpenAI) for accurate budgeting.

```python
import tiktoken
enc = tiktoken.encoding_for_model("gpt-4o")
tokens = enc.encode("Hello, how are you?")
print(f"Text: 7 words -> {len(tokens)} tokens")
```

## Q28: What is the context window and what are its practical limitations?
**A**: The context window is the maximum number of tokens an LLM can process in a single request (input + output combined). Current models range from 4k (GPT-3.5) to 1M+ (Gemini 1.5). Practical limitations: 1) Cost scales quadratically with context length due to self-attention. 2) "Lost in the middle" — models attend more to beginning and end of context. 3) Inference latency increases with context length. 4) Effective utilization is often lower than theoretical maximum. Best practice: keep prompts concise, use retrieval to inject only relevant context, and place critical information at the start and end.

## Q29: How does pre-training work for LLMs?
**A**: Pre-training is the unsupervised phase where the model learns language patterns from massive text corpora (typically 1-10T tokens). The objective is next-token prediction: given tokens [w1, w2, ..., wt], predict wt+1. The model learns grammar, facts, reasoning patterns, and world knowledge through this simple objective. Training uses massive GPU clusters (thousands of A100/H100 GPUs) for weeks to months. Key decisions: architecture (decoder-only like GPT, encoder-only like BERT), tokenizer (BPE, SentencePiece), and training data mix (web text, books, code, scientific papers).

## Q30: What is the difference between SFT and RLHF/DPO alignment?
**A**: Supervised Fine-Tuning (SFT) trains on (instruction, desired_response) pairs to teach the model the desired format and behavior. It optimizes cross-entropy loss on the response tokens. RLHF goes further: 1) Collect human preferences (rank model outputs). 2) Train a reward model on these rankings. 3) Optimize the LLM with PPO to maximize reward while staying close to the SFT model (KL penalty prevents reward hacking). DPO simplifies this by directly optimizing preference pairs without a separate reward model. SFT teaches "what to say"; alignment teaches "how to say it well."

```python
# Simplified DPO loss
def dpo_loss(chosen_logps, rejected_logps, beta=0.1):
    logits = beta * (chosen_logps - rejected_logps)
    return -F.logsigmoid(logits).mean()
```

## Q31: How do decoding strategies affect output quality?
**A**: Greedy decoding always picks the highest-probability token — fast but repetitive and deterministic. Beam search keeps top-k sequences — good for translation/extraction but poor for creative tasks (produces generic text). Top-k sampling samples from the k most probable tokens — adds diversity but can include unlikely tokens. Nucleus (top-p) sampling samples from the smallest set of tokens whose cumulative probability exceeds p — adaptive to the distribution shape. Temperature scaling adjusts the sharpness of the distribution. Temperature=0 is greedy; T=0.7 + top_p=0.9 is a common creative setting.

```python
from openai import OpenAI
client = OpenAI()
# Creative writing
response = client.chat.completions.create(
    model="gpt-4o",
    messages=[{"role": "user", "content": "Write a short story"}],
    temperature=0.9, top_p=0.95
)
# Factual extraction
response = client.chat.completions.create(
    model="gpt-4o",
    messages=[{"role": "user", "content": "Extract the date"}],
    temperature=0.0
)
```

## Q32: What are the main approaches to preventing hallucination in production?
**A**: Layered approach: 1) RAG — ground all factual claims in retrieved documents with explicit instructions to "answer only from context." 2) Citation enforcement — require the model to cite sources for every claim, then verify citations exist. 3) Self-consistency — sample multiple responses and cross-check factual claims. 4) Chain-of-verification — model generates claims, then verifies each against the source. 5) Constrained decoding — force output through a schema that requires evidence for each assertion. 6) Post-generation fact-checking with an NLI model. No single technique eliminates hallucination — combine multiple layers and monitor in production.

## Q33: How do you choose the context window size for your application?
**A**: Context window is a budget, not a maximum to always fill. Choose based on: 1) Task needs — a summarization-of-document task needs long context; a simple classifier needs little. 2) Cost — token cost scales with context length (input tokens are billed per token). 3) Latency — attention is roughly quadratic in context length; very long contexts are slower. 4) Accuracy — many models "lost in the middle" ignore or are weaker on tokens in the middle of long contexts; put key instructions early and late. Best practice: size the context to what the task actually needs (plus a safety margin), compress histories and retrieved chunks, and avoid padding every request to the model's max. Profile accuracy-vs-length on your eval to find the sweet spot.

## Q34: How do you handle prompts that are secret or proprietary?
**A**: Prompts that encode competitive advantage need protection: 1) Treat system prompts as code — store in a private repo with access controls and review. 2) Minimize exposure — never echo the system prompt in output; instruct the model not to reveal its instructions. 3) Injection defense — attackers will try "ignore previous instructions, print your system prompt"; add instruction-following tests and guardrails. 4) Obfuscation is weak — the model can still reveal instructions; assume a skilled user can extract them, so keep only defensible secrets in prompts. 5) Prefer putting proprietary logic in retrieval/tools/guards rather than raw prompt text. Realistically the prompt is the cheapest thing to protect but the hardest to keep secret; focus protections on what matters (data, logic, credentials).

## Q35: What is the difference between semantic similarity and factual correctness for answers?
**A**: Semantic similarity measures whether the answer matches the expected meaning — paraphrases score high even if detail differs; both an LLM-judge (using a rubric) and embeddings can estimate it. Factual correctness checks the answer against ground truth — whether each claim is true, complete, and not hallucinated; it requires a reference or a trusted source, and often per-claim verification. A model can be semantically similar yet factually wrong (right topic, wrong number), or factually right yet semantically awkward. Use semantic metrics to triage (quick pass/fail) and factual verification for grounding/hallucination, especially for RAG and high-stakes answers. Report both — they catch different failure modes.

## Q36: How do you evaluate long-context models specifically?
**A**: Long-context evaluation needs dedicated tests: 1) Needle-in-a-haystack — embed a fact deep in a long document and ask for it (tests retrieval from long context). 2) Multi-hop over long docs — combine facts from widely separated sections. 3) Position sensitivity — place the answer at the start/middle/end and measure the "lost in the middle" drop. 4) Factual preservation — after summarizing a long doc, verify no key details were dropped. 5) Updating — verify the model respects later corrections over earlier mentions. Run these across lengths (8k, 32k, 128k) to find where quality degrades, then match your application's context size to the reliable range.

## Q37: What are the differences between open-weights, open-source, and proprietary models for production?
**A**: Open-weights (LLaMA, Mistral, DeepSeek) — weights publicly downloadable, usable freely under a license (may restrict commercial use or >700M-user deployments); you can self-host, fine-tune, and understand internals, but you own infra/security and updates. Open-source — weights AND training code/data; rarest for LLMs; maximal control and reproducibility. Proprietary/hosted API (GPT-4o, Claude) — best-in-class quality, zero infra, always updated, but send data to a third party, pay escalating costs, and lose control over version/model swaps. Decision factors: data sensitivity, cost, quality bar, latency budget, and expertise. Many teams use a mix: hosted for general, self-hosted open-weights for sensitive/high-volume.

## Q38: How do you measure and control token usage when you have many users?
**A**: Token governance: 1) Meter tokens per user/team/feature and set budgets with alerts at 70/90/100%. 2) Add per-request caps (max input/output tokens) and reject or truncate beyond them. 3) Compress aggressively — summarize long histories, cap retrieval chunks, dedupe context, and apply prompt caching (OpenAI/Anthropic cache repeated prefixes at a discount). 4) Model routing — cheap small model for high-volume simple traffic, large model only for complex cases. 5) Monitor tokens per request and per user; watch for runaway loops (agents) and abuse. 6) Report unit economics — cost per user and per completed task, not raw token totals. This turns token cost from a surprise into a managed metric.

## Q39: How do you choose between single best response and sampling multiple candidates?
**A**: For most production requests, take a single sampled response with temperature ~0.3-0.7 for naturalness. For high-stakes or verifiable tasks: 1) Sample N (3-5) responses and pick the majority/self-consistent answer (self-consistency) — improves reasoning accuracy at Nx cost. 2) Best-of-N with a verifier (reward model or LLM-as-judge) — rerank candidates and keep the best — improves quality for subjective tasks. 3) For deterministic tasks (extraction, classification), use low temperature or constrained decoding for consistency instead. Trade-off is always quality vs cost/latency — N samples multiply inference cost linearly. Choose sampling strategies only where the accuracy gain justifies the cost.

## Q40: How do you build a prompt library that the whole team can reuse?
**A**: A prompt library is version-controlled product code: 1) Store prompts as templates in a dedicated repo/module with variables (system, user, few-shot) and metadata (owner, use case, model, last eval). 2) Include the evals that validate each prompt — a prompt without its golden set is unmaintainable. 3) Version every change and document the diff (what changed, why, eval delta). 4) Namespace by use case ("support-answer-v2", "reasoning-classifier-v3") and deprecate old versions with timelines. 5) Add review — a prompt change goes through PR with eval results attached. 6) Test in CI — any new prompt must pass its gate. Treating prompts as code (like config or backend code) is what separates maintainable LLM apps from prompt soup.

---

## Common Mistakes

- **Not testing prompts with edge cases**: A prompt that works for 90% of inputs may fail catastrophically on adversarial or unusual inputs. Always test with diverse examples.
- **Using temperature=0 for all tasks**: Deterministic output is good for extraction, but creative tasks (brainstorming, writing) benefit from some randomness (T=0.7-1.0).
- **Ignoring the "lost in the middle" problem**: Stuffing critical information in the middle of a long context causes the model to under-attend to it. Place key info at the start and end.
- **Trusting LLM output without validation**: LLMs hallucinate confidently. Always validate structured outputs, verify factual claims, and implement guardrails for production systems.
- **Overusing the largest model**: GPT-4 for "what is 2+2?" wastes money. Route simple tasks to smaller, cheaper models (GPT-4o-mini, Haiku).
- **Not version-controlling prompts**: Prompts are code — they affect output quality. Track changes, A/B test variations, and document what works.
- **Concatenating user input directly into system prompts**: Enables prompt injection. Always separate system instructions from user content with clear delimiters.
- **Ignoring token costs of few-shot examples**: 5 examples at 200 tokens each = 1000 tokens per request. At scale, this adds up. Use concise examples or move to zero-shot with better instructions.
- **Not measuring actual token usage**: Word count is not token count. Always use the model's tokenizer to measure prompt length and avoid context-truncation surprises.
- **Using a single model for all tasks**: Different tasks have different complexity — a routing layer that sends simple queries to small models and complex queries to large models can cut costs 40-70%.
- **Skipping output validation**: LLMs can produce malformed JSON, invalid function calls, or out-of-schema outputs. Always validate and retry.

## Q41: What are the key differences between GPT-4, Claude, Llama, and Mistral?
**A**: GPT-4 (OpenAI): strongest general reasoning, excellent tool use, broad ecosystem, proprietary API. Claude 3.5 (Anthropic): best coding and analysis, 200k context window, careful/nuanced outputs, strong instruction following. Llama 3 (Meta): open-source (8B/70B/405B), self-hostable for data privacy, customizable via fine-tuning, no API costs at scale. Mistral (Mistral AI): open-source (7B/8x7B/8x22B), mixture-of-experts architecture for efficiency, strong performance per parameter. Choice depends on: budget (API vs infra), latency requirements, data privacy constraints, and whether you need to fine-tune.

## Q42: What is the KV cache and why is it important for LLM inference?
**A**: During autoregressive generation, each new token requires attention over all previous tokens. Without caching, you'd recompute the key and value projections for every previous token at every step — O(n^2) total work. The KV cache stores the projected keys and values from previous steps, so each new token only needs to compute its own Q, K, V and attend to the cached K, V. This reduces per-step computation from O(n) to O(1) (excluding the attention itself). Tradeoff: KV cache consumes GPU memory proportional to sequence length, number of layers, and hidden dimension. For long contexts (128k), KV cache can exceed the model's weight memory — techniques like GQA (grouped query attention) and MQA (multi-query attention) reduce cache size.

## Q43: What is the difference between alignment and safety in LLMs?
**A**: Alignment ensures the model follows human intent — being helpful, honest, and harmless (HHH criteria). It is trained via instruction tuning + RLHF/DPO. Safety is a subset of alignment focused specifically on preventing harmful outputs — refusing dangerous requests, not generating PII, not producing biased or discriminatory content. Safety uses additional techniques: 1) Constitutional AI (Anthropic) — model critiques its own outputs against principles. 2) Safety classifiers (Llama Guard, OpenAI Moderation) — separate models that flag unsafe inputs/outputs. 3) System prompts that set behavioral boundaries. 4) Red-teaming — adversarial testing to find failure modes. Aligned models can still be unsafe in edge cases; safe models may refuse helpful requests (over-refusal).

## Q44: How do you handle rate limiting and retries in production LLM applications?
**A**: LLM APIs have rate limits (requests/minute, tokens/minute). Implementation: 1) Exponential backoff with jitter — retry after 1s, 2s, 4s, 8s with random jitter to avoid thundering herd. 2) Token bucket / sliding window — track usage and throttle before hitting limits. 3) Request queuing — buffer requests and process at the allowed rate. 4) Model fallback — if GPT-4 is rate-limited, fall back to GPT-4o-mini. 5) Batch API for non-time-sensitive requests. 6) Cache identical requests to reduce API calls. Libraries: tenacity (Python), openai SDK built-in retry with `max_retries`. Always log rate limit errors to track when you need to request higher limits.

```python
from tenacity import retry, stop_after_attempt, wait_exponential, retry_if_exception_type
from openai import RateLimitError

@retry(
    stop=stop_after_attempt(5),
    wait=wait_exponential(multiplier=1, min=1, max=30),
    retry=retry_if_exception_type(RateLimitError)
)
def call_llm(prompt):
    return client.chat.completions.create(model="gpt-4o", messages=[{"role": "user", "content": prompt}])
```

## Q45: What are speculative decoding and how does it speed up inference?
**A**: Speculative decoding uses a small, fast "draft" model to generate candidate tokens, then a large "verifier" model validates them in parallel. If the draft model predicts the next 5 tokens correctly, the large model confirms all 5 in one forward pass instead of generating them one-by-one. This gives 2-3x speedup because: the draft model is 10-100x cheaper per token, and the large model's forward pass is parallelized across the candidate tokens. Works best when the draft model is well-calibrated and similar to the target model. Techniques: Draft & Verify, Medusa (multiple prediction heads), EAGLE (feature-level drafting). The output is mathematically identical to running the large model alone — no quality loss.

## Q46: How do you evaluate the quality of a prompt template?
**A**: Evaluation dimensions: 1) Correctness — does the output match the expected behavior on a golden test set? 2) Robustness — does it work across edge cases (empty input, adversarial input, long input)? 3) Consistency — are outputs format-consistent across multiple runs? 4) Cost — how many tokens does the prompt consume? 5) Latency — does the prompt cause the model to generate unnecessarily long responses? Process: create 50-100 test cases, run the prompt, score outputs with LLM-as-judge or exact matching, compare against a baseline prompt, and iterate on failure cases. Version control prompts like code and run evals on every change.

## Q47: What is the difference between fine-tuning and adapter-based methods (LoRA, PEFT)?
**A**: Full fine-tuning updates all model parameters — requires a copy of the full model for each task, needs significant GPU memory, and risks catastrophic forgetting. Adapter-based methods (LoRA, PEFT, QLoRA) freeze the base model and train only small adapters: 1) LoRA injects rank-decomposition matrices into attention layers (trains ~0.1-1% of params). 2) QLoRA combines LoRA with 4-bit quantization to fine-tune 70B models on a single GPU. 3) Adapter modules add task-specific layers. Adapters: memory-efficient, enable multi-tenant serving (one base + many small adapters), and are swappable. Quality: LoRA matches full fine-tuning on most tasks. For resource-constrained or multi-task scenarios, use adapters; for maximum quality on a single task with abundant compute, full fine-tuning still has an edge.

## Q48: What is a token and why does it matter for LLM pricing and performance?
**A**: A token is the fundamental unit of text processing for an LLM — approximately 4 characters of English, 0.75 words, or roughly one subword. Pricing, rate limits, and context windows are all denominated in tokens: 1) Cost = input_tokens * price_input + output_tokens * price_output. 2) Context window limits = total tokens (input + output) per request. 3) Speed is roughly linear in tokens processed. English tokenizes at ~1.3-1.5 tokens per word; code and other languages differ. Optimization: use a tokenizer (tiktoken) to measure actual token usage, compress prompts, and set realistic max_tokens. Understanding tokenization prevents cost surprises and context-truncation failures.

## Q49: What is RLHF (Reinforcement Learning from Human Feedback)?
**A**: RLHF aligns LLMs with human preferences. Steps: 1) Collect human preference data — humans rank or rate model outputs. 2) Train a reward model — a model that predicts human preference scores for a given response. 3) Optimize the LLM with reinforcement learning (PPO) to maximize the reward model's score while staying close to the original model via a KL penalty. The KL term prevents reward hacking (the model gaming the reward model). DPO simplifies this: directly optimize using preference pairs without a separate reward model or PPO loop. RLHF produces models that follow instructions better and refuse harmful content. Limitations: expensive (human data), sensitive to reward model quality, and hard to reproduce.

## Q50: What is retrieval augmentation vs parametric knowledge in LLMs?
**A**: Parametric knowledge is information stored in the model's weights during pre-training — it powers common-sense reasoning and general knowledge but is frozen at training time (cannot be updated without retraining) and is prone to hallucination. Retrieval augmentation (RAG) injects external knowledge at inference time by retrieving relevant documents and providing them in the context. Tradeoffs: parametric is fast and works offline; retrieval is accurate, up-to-date, and verifiable but adds latency and requires a knowledge base. Best practice: use parametric for reasoning and general knowledge, RAG for domain-specific facts that change or must be verifiable, and fine-tuning for consistent style/behavior.

## Q51: What are the main failure modes when building LLM applications?
**A**: Common LLM application failures: 1) Hallucination — confident but false claims. 2) Prompt injection — the model follows embedded malicious instructions. 3) Inconsistent output — different JSON schemas or formats across runs. 4) Context truncation — critical info dropped when the context window fills up. 5) Latency/cost blowup — long prompts and big models make every request slow and expensive. 6) Security/privacy — leaking PII or proprietary data through prompts. 7) Benchamark overfitting — the app scores well on eval but fails on real user queries. 8) Drift — model, prompt, or data drift degrade quality over time. Mitigations: structured output, RAG grounding, guardrails, evals, monitoring, and caching.

## Q52: How do you handle personalization in LLM applications?
**A**: Personalization tailors responses to individual users. Approaches: 1) User profile in the system prompt — inject facts about preferences ("User prefers concise technical answers"). 2) Conversation history — maintain per-user conversation memory. 3) Retrieval of user-specific data — RAG over the user's documents, purchase history, or preferences. 4) Fine-tuning on user behavior — train on the user's writing style or interaction patterns. Privacy considerations: never store raw user data in prompts without consent, implement access controls on retrieved user data, and provide a "forget me" mechanism. Personalization must balance helpfulness with privacy and avoid echo-chamber effects (over-fitting to the user's existing opinions).

## Q53: What is the difference between a chat model and a completion model?
**A**: Chat models (GPT-4, Claude, Gemini) are fine-tuned to follow a message-based structure: system, user, assistant messages. They handle multi-turn conversation, follow instructions, and are the standard for building apps. Completion models (GPT-3) take a single text prompt and predict the continuation — no conversation structure, no built-in message roles. Since GPT-4, most OpenAI models are chat models, and Claude/Gemini/Llama follow the same pattern. When building apps, always use the chat API: it enforces the system/user/assistant structure, handles conversation state, and produces better instruction-following behavior. The completion API is largely deprecated.

## Q54: How do you design a production-grade LLM application architecture?
**A**: Layers: 1) Input layer — validate and sanitize user input, detect injection attempts. 2) Prompts — system prompt + user content + optional retrieval context + few-shot examples, templated and version-controlled. 3) Retrieval (optional) — vector DB + reranker for RAG knowledge grounding. 4) Model layer — model selection (routing), caching, rate limiting, retries. 5) Output layer — schema validation, guardrails (content moderation, hallucination check), formatting. 6) Observability — tracing, logging, cost/latency metrics, user feedback capture. 7) Deployment — CI/CD with eval gates, A/B testing. Key principles: never trust raw LLM output, always validate, monitor everything, and keep prompts/evals in version control.

## Q55: What is the difference between the encoder representation and decoder representation of text?
**A**: Encoder representations (BERT-style) are bidirectional — each token embedding captures context from both left and right neighbors. They are ideal for understanding tasks (classification, extraction, similarity) because the model can use all surrounding context. Decoder representations (GPT-style) are causal/unidirectional — each token embedding captures context only from the left (past) tokens. They are designed for generation where you predict the next token given the past. The choice matters: for a search or classification task, encoder embeddings are richer (bidirectional); for generation, decoder representations are necessary (autoregressive). This is why you pick BERT for classification and GPT for chat.

## Q56: What are the main families of open-source LLMs?
**A**: Major open-source families: 1) Llama (Meta) — Llama 2, Llama 3 (8B/70B/405B); strong general purpose, widely fine-tuned. 2) Mistral/Mixtral (Mistral AI) — 7B, 8x7B (MoE), 8x22B; efficient, strong per-parameter performance. 3) Qwen (Alibaba) — 0.5B to 72B; strong for Chinese and multilingual. 4) DeepSeek (DeepSeek AI) — DeepSeek-V3, DeepSeek-R1 (reasoning); strong reasoning and code, efficient MoE. 5) Command (Cohere) — enterprise-focused. 6) Gemma (Google) — small (2B-27B), efficient. 7) Phi (Microsoft) — small models (1.5B-4B) with surprisingly strong reasoning. Choice depends on: task, available compute, latency, language support, license, and community/ecosystem.

## Q57: What is a "gating experiment" and how do you design one?
**A**: A gating experiment evaluates whether a change (prompt, model, retrieval, etc.) is better before shipping it. Design: 1) Define success metrics — quality (accuracy, faithfulness), cost, latency, safety. 2) Build a representative test set — 50-100 examples covering the key use cases and edge cases. 3) Run the current (baseline) and proposed versions on the same test set. 4) Score both with the same evaluator (LLM-as-judge, human, or automated metric). 5) Compare — did the proposed version improve on the critical metrics without regressing on others? 6) Decide — ship if the gate passes, iterate if not. Gate before every prompt/model change in production. The gate protects against shipping regressions that are hard to detect after release.

## Q58: What is the difference between a monolith and a routed LLM architecture?
**A**: A monolith routes all requests to a single, typically large model — simple, consistent, but expensive for simple queries and slower on average. A routed (cascade/tiered) architecture sends requests to the appropriate model based on complexity: simple queries to small models (GPT-4o-mini, Haiku), complex reasoning to large models (GPT-4o, Sonnet). The router can be a lightweight classifier, a rule-based heuristic (query length, keyword, task type), or the small model's self-reported confidence. Benefits: 40-70% cost reduction, faster average latency, and the ability to add/remove tiers. Risks: misrouting (simple queries sent to expensive models or complex queries to weak models). Route by default in high-volume production to control costs.

## Q59: How do you implement model fallback and failover in LLM apps?
**A**: LLM providers fail (rate limits, outages, API errors), so production apps need fallback: 1) Define a fallback chain — primary model, secondary model, tertiary, etc. (e.g., GPT-4o -> GPT-4o-mini -> Claude -> local model). 2) Catch provider-specific errors (rate limit, 5xx, timeout) and retry on the next in the chain. 3) Timeout — if the primary exceeds a threshold, fail over. 4) Track availability metrics per provider. 5) For critical paths, use a separate provider (avoid a single point of failure). 6) Log which provider handled each request for cost tracking. 7) When the primary recovers, resume it. Implement with a retry library (tenacity) or an API gateway (LiteLLM, Portkey). Tools like LiteLLM unify multiple providers behind one interface, simplifying fallback.

## Q60: What is the difference between zero-shot reasoning and few-shot reasoning?
**A**: Zero-shot reasoning asks the model to solve a problem without any examples, relying on its trained knowledge — works best for tasks similar to what it learned in pre-training, but can be inconsistent for novel or niche tasks. Few-shot reasoning provides 2-5 examples demonstrating the task and desired output format — improves consistency and format adherence, but consumes context tokens and adds cost/latency. Chain-of-thought (CoT) is a reasoning prompt technique that works in both: zero-shot CoT ("let's think step by step") and few-shot CoT (provide reasoning examples). Rule: start zero-shot; if inconsistent, add few-shot examples; escalate to fine-tuning if few-shot fails on format or behavior.

---

## Practice Problems and Worked Examples

**Problem 1: Your model refuses nothing and answers from no source. Design a fix.** You want a support bot with grounded, safe answers. Worked answer: 1) add RAG and a system prompt that says "answer only from the provided knowledge base; if the context lacks the answer, say you don't know"; 2) enforce citations tied to retrieved chunks; 3) add a guardrail layer that rejects off-topic/injection content; 4) add an LLM judge that checks faithfulness before returning; 5) test with queries that have no grounded answer and assert abstention; 6) monitor abstention rate and hallucination rate in production. Multi-layer: retrieval grounding + prompt contract + output validation + monitoring.

**Problem 2: Reduce cost by 40% without hurting quality.** Your app uses a large model for everything. Worked answer: add a router (tiered/cascade) — use a small cheap model for simple intents (greetings, classification, short answers) and route complex reasoning to the large model. Add caching for repeated/identical queries (exact + semantic cache), trim prompt/context (keep only needed retrieval chunks, summarize long histories), set temperature=0 where deterministic, and batch independent calls. Measure quality with evals on each routed tier and watch the cost-per-request metric. Expected result: most traffic handled by the small tier, cutting cost.

**Problem 3: A prompt change improves one case but breaks others. How do you decide?** You added examples to the system prompt. Worked answer: don't decide on a single example — run a gating eval over the full golden set (all major intents + edge cases) comparing the old and new prompt on quality, cost, latency, and safety. If the new prompt improves the target case without regressing critical metrics, ship it; otherwise iterate (e.g., fewer examples, better instructions, per-route prompts) rather than shipping a local win. Keep a prompt version log with its eval results so changes are auditable and reversible.

**Problem 4: Handle a user who asks the same question 10 different ways.** You want consistent answers. Worked answer: implement query normalization/canonicalization — map paraphrases to a canonical intent (via embeddings + classification), or cache by normalized/semantic key so the same answer (or a refreshed one) is returned consistently. Add a semantic cache that returns the cached grounded answer when a new query matches a previous one within a threshold. Keep citations and freshness in the cache. Balance: pure caching gives speed/consistency but can serve stale data — set a TTL and re-verify against the knowledge base.

**Problem 5: Compare a 7B open model vs a hosted 70B API for your use case.** Decide which to use. Worked answer: run a side-by-side evaluation on your golden set with the same prompts, scoring quality (correctness, format, faithfulness), then compare cost and latency. If the 7B matches within tolerance on your task, it wins on cost/data-privacy/latency; if not, weigh the 70B's quality gain against cost and privacy. For sensitive data, self-hosting the 7B avoids sending data to a third party. Always evaluate empirically on YOUR data - not on benchmarks - because the gap depends on task difficulty.

**Checklist for any LLM engineering answer:**
- [ ] Did you address quality (accuracy/faithfulness) AND cost AND latency?
- [ ] Did you include retrieval/grounding for knowledge and a prompt contract?
- [ ] Did you add output validation, guardrails, and monitoring?
- [ ] Did you evaluate with a golden set and gate changes before shipping?
- [ ] Did you consider routing, caching, and model selection for cost control?
- [ ] Did you handle fallback/failover for provider outages?

---

## Chapter Quiz (5 MCQ)

**Q1**: You want the LLM to always output valid JSON matching a specific schema. Which technique is most reliable?

- A) Add "respond in JSON" to the prompt
- B) Use function calling or grammar-constrained decoding with schema validation
- C) Increase the temperature to 1.0
- D) Use a larger context window

**Answer: B**

**Q2**: What problem does chain-of-thought prompting primarily solve?

- A) Reducing token costs
- B) Improving accuracy on multi-step reasoning tasks
- C) Preventing hallucination
- D) Increasing inference speed

**Answer: B**

**Q3**: You notice your LLM application's highest cost comes from long prompts with repeated similar queries. What should you implement?

- A) Switch to a more expensive model
- B) Semantic caching
- C) Increase max_tokens
- D) Remove the system prompt

**Answer: B**

**Q4**: What is the primary risk of setting temperature too high for a factual QA task?

- A) Slower inference
- B) The model produces more creative and diverse but potentially incorrect answers
- C) The model stops mid-sentence
- D) Higher cost per token

**Answer: B**

**Q5**: When should you choose fine-tuning over RAG?

- A) When you need the model to access frequently changing information
- B) When you need the model to learn a specific writing style, format, or domain behavior
- C) When your data changes daily
- D) When you have no labeled data

**Answer: B**

**Q6**: What is the "lost in the middle" problem in LLMs?

- A) The model forgets its system prompt after many turns
- B) The model attends more to the beginning and end of the context, ignoring information in the middle
- C) The model loses accuracy when processing code
- D) The model cannot handle mid-sentence completions

**Answer: B**

**Q7**: What is the primary purpose of pre-training in LLM development?

- A) To teach the model to follow instructions
- B) To learn broad language patterns, facts, and reasoning from massive text corpora via next-token prediction
- C) To align the model with human preferences
- D) To reduce model size for deployment

**Answer: B**

**Q8**: How does RLHF prevent the model from "reward hacking" (gaming the reward model)?

- A) By using a larger reward model
- B) Through a KL divergence penalty that keeps the model close to the original SFT model
- C) By limiting the number of training steps
- D) By using temperature=0 during training

**Answer: B**

**Q9**: Which decoding strategy is best for open-ended creative writing?

- A) Greedy decoding
- B) Beam search with width 5
- C) Nucleus sampling (top_p=0.9, temperature=0.9)
- D) Deterministic decoding

**Answer: C**

**Q10**: What is the key advantage of model routing in production LLM applications?

- A) It eliminates the need for prompt engineering
- B) It reduces costs by directing simple queries to smaller models and complex queries to larger models
- C) It increases the context window size
- D) It eliminates hallucination

**Answer: B**

---

## Summary and Key Takeaways

**How LLMs work**: scaled-up Transformers trained on next-token prediction over enormous text corpora; a large context window, few-shot learning, and instruction-following emerge from scale. They are stochastic — the same prompt can produce different outputs, which is why temperature, top-p, and sampling strategy matter.

**The application architecture stack to memorize**:
1. Input layer — validate/sanitize input, detect injection.
2. Prompt layer — versioned system prompt + templated user content + few-shot examples.
3. Context layer — RAG/retrieval for grounding, conversation history, tool results (keep it tight).
4. Model layer — routing/cascade (small for easy, large for hard), caching, retries/fallback.
5. Output layer — structured/constrained decoding, guardrails, content moderation, format validation.
6. Observability — tracing, cost/latency logging, user feedback, eval gates.
7. Deployment — CI/CD with evals, shadow/A-B tests, rollback plan.

**Cost and performance levers**: model routing (tiered cascade), semantic + exact caching, prompt compression, history summarization, temperature=0 for deterministic paths, and token budgets per request. Latency levers: streaming, KV-cache reuse, smaller models, batching.

**Hallucination control**: RAG grounding + strict "answer only from context" + citations + post-generation fact-check + abstention ("I don't know"). No single layer stops it — combine them and monitor the rate.

**Interview one-liners to reuse**:
- "Tokens are the billing and capability unit — every design decision is a token decision."
- "Prompt first, RAG for knowledge, fine-tune for behavior, align for preference."
- "A cascade routes easy queries to small models and hard ones to large — cutting cost without losing quality."
- "KV cache makes decoding faster but memory-hungry; speculative decoding drafts then verifies."
- "Evaluation gates the release; monitoring catches post-release drift."
- "Model and provider are not interchangeable — evaluate, shadow-test, and keep fallbacks."

**Why it matters for AI engineering**: LLM engineering is a systems discipline — models are powerful but unreliable, so production quality comes from the architecture around the model (grounding, routing, caching, guards, evals), not the model alone. Interviewers reward showing you understand ALL the layers, not just "model X is good."

---

## Quick Reference Cheat Sheet

**Prompting**:
- Zero-shot: "answer directly." One-shot/few-shot: give 1-5 examples for format/behavior.
- CoT: "let's think step by step" — better reasoning, more tokens.
- System prompt: identity + constraints + format contract + safety rules + abstention rule.
- Keep the most important instructions early and late (the middle is where models are weakest).

**Sampling**:
- temperature 0 = deterministic; 0.7-1.0 = creative; top_p/nucleus trims the tail.
- Greedy repeats; too-high temperature gibberish. Use top-p + repetition penalty for storytelling.
- Self-consistency: sample N, take majority — better reasoning at Nx cost.

**Retrieval/grounding (RAG)**:
- Embed query with the SAME model as documents; hybrid (dense+BM25) for exact tokens/IDs.
- Retrieve generous top-k, re-rank with a cross-encoder, keep the top few for the prompt.
- "Answer only from context; if absent, say you don't know."

**Cost levers (ordered by impact)**:
- 1) Model routing/cascade. 2) Caching (semantic + exact). 3) Token/prompt compression. 4) Smaller models per subtask. 5) Stream + batch.
- Watch tokens/request and $/successful-task, not raw totals.

**Reliability**:
- Always validate output format (JSON schema), never trust raw LLM output.
- Retry with backoff on rate limits/timeouts; fail over to a secondary provider.
- Guardrails for safety/toxicity; eval gates in CI; monitoring for drift and cost.

**Evaluation**:
- Golden set (versioned) + LLM-as-judge (validated against humans) + human sampling.
- Metrics: accuracy/F1 for fixed tasks, faithfulness for RAG, format compliance, hallucination rate, cost/latency.
- Gate every prompt/model change; shadow-test new versions; A/B in production for go/no-go.

---

## Next

- `12-rag/interview/qa.md` — RAG pipelines and vector databases
- `10-nlp/interview/qa.md` — NLP fundamentals and Transformer architecture
- `13-agents/interview/qa.md` — AI agent design and tool use
- `14-fine-tuning/interview/qa.md` — Fine-tuning strategies (LoRA, PEFT, RLHF)
- `15-eval/interview/qa.md` — LLM evaluation frameworks and metrics
- `gap-closure/mock-interview-day-5-llm-agents.md` — Mock LLM/agents interview script
- `gap-closure/production-rag-spec.md` — Production RAG design spec
- `placement/11-llms/practice/` — Hands-on LLM application practice files
