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