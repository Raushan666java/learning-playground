# LLM & Prompt Engineering Interview Questions

## Q1: What is few-shot prompting and when would you use it?
**A**: Provide 2-5 examples in the prompt to guide the model's response. Use when zero-shot fails, you can't fine-tune, or you need consistent output format.

## Q2: How does chain-of-thought prompting work?
**A**: Ask the model to reason step-by-step before answering. Improves accuracy on math, logic, and multi-step problems. Variants: CoT, self-consistency, tree-of-thought.

## Q3: What's the difference between temperature and top_p sampling?
**A**: Temperature controls randomness (0 = deterministic, 1 = creative). Top_p (nucleus sampling) picks from smallest set of tokens whose cumulative probability > p. Often used together.

## Q4: How would you handle LLM hallucination?
**A**: RAG (ground in retrieved docs), constrained decoding, self-consistency checks, ask model to cite sources, chain-of-verification, human-in-loop validation.

## Q5: Explain structured output techniques
**A**: JSON mode, function calling, grammar-constrained decoding, regex patterns. Use Pydantic for schema validation. Claude supports tool use, GPT supports response_format.

## Q6: How does context window size affect LLM performance?
**A**: Larger context = more information but higher cost, slower inference, and potential "lost in the middle" problem. Strategy: put most important info at start and end.

## Q7: What is prompt injection and how do you prevent it?
**A**: Attacker injects instructions to override system prompt. Prevention: input sanitization, delimiters, least privilege, guardrails (NVIDIA NeMo, Guardrails AI), output validation.

## Q8: Compare OpenAI vs Claude vs open-source models
**A**: OpenAI GPT-4o: best tool use, fast. Claude 4 Sonnet: best coding, long context. Open-source (Llama 3, DeepSeek): self-host, lower cost, data privacy. Choose based on budget, latency, privacy needs.

## Q9: How do you optimize LLM costs?
**A**: Cache common responses, use smaller models for simple tasks, batch requests, reduce max_tokens, use prompt compression, implement semantic caching, monitor with LangFuse.

## Q10: What is the system prompt and how do you structure it?
**A**: System prompt sets model behavior, persona, constraints. Structure: identity → goal → rules → output format → examples. Keep it clear, specific, and concise.

## Practice Checklist
- [ ] Can write effective system prompts
- [ ] Can design few-shot examples
- [ ] Can implement structured output parsing
- [ ] Can build cost-optimized LLM pipelines
- [ ] Can defend against prompt injection
