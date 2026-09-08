# AI Evaluation & Observability — Interview Q&A

## Q1: What metrics do you use to evaluate LLM outputs?
**A**: Core metrics: accuracy, precision, recall, F1 for classification; BLEU, ROUGE, METEOR for generation; faithfulness, relevance, helpfulness for RAG. Use LLM-as-judge for open-ended quality assessment. Always evaluate on multiple dimensions rather than relying on a single metric.

## Q2: How does LLM-as-judge evaluation work?
**A**: Use a strong LLM (GPT-4, Claude) to score another model's outputs on criteria like helpfulness, harmlessness, and honesty. Provide a detailed rubric with scoring guidelines (1-5 scale). Cheaper and faster than human evaluation but can have position bias and self-enhancement bias. Mitigate by randomizing output order and using multiple judges.

## Q3: What is LangFuse and how do you use it?
**A**: Open-source observability platform for LLM apps. It traces the full request lifecycle: prompt, LLM call, response, with latency, cost, and token usage. Enables debugging, cost analysis, prompt versioning, and dataset creation for fine-tuning. Instrument your code with the LangFuse SDK to capture traces automatically.

```python
from langfuse import Langfuse
langfuse = Langfuse()
@langfuse.observe()
def answer_question(query: str) -> str:
    return llm.generate(query)
```

## Q4: How do you evaluate RAG pipelines?
**A**: Metrics: context precision (are retrieved docs relevant?), context recall (are all needed docs retrieved?), answer faithfulness (is answer grounded in context?), answer relevance (does answer address the query?). Use tools like RAGAS or TruLens. Evaluate retrieval and generation separately to isolate failures.

## Q5: What is a golden dataset and how do you create one?
**A**: A curated set of (input, expected_output) pairs covering edge cases, common queries, and failure modes. Typically 100-1000 examples. Used to auto-evaluate changes before deployment. Update as new issues are discovered. Source from production logs, user feedback, and domain experts.

## Q6: How do you detect and measure hallucination?
**A**: Check factual consistency between output and retrieved context using NLI models, self-consistency checks (ask the same question multiple ways and compare), or LLM-as-judge with a faithfulness rubric. Track hallucination rate over time and per domain. Tools: Vectara HHEM, Guardrails AI checkers.

## Q7: What's the difference between unit tests and eval tests for AI?
**A**: Unit tests check specific deterministic behavior (output format, no profanity, correct tool selection). Eval tests measure quality on benchmark datasets with fuzzy correctness. Both are needed: unit tests catch regressions fast in CI, evals measure overall performance. Run unit tests on every commit, evals on a schedule.

## Q8: How do you monitor LLM apps in production?
**A**: Track latency p50/p99, token usage, cost per request, error rate, user feedback (thumbs up/down), and automated eval scores. Set up alerts for drift in response quality or hallucination rate spikes. Tools: LangFuse, Weights & Biases, Datadog LLM Observability, Promptfoo.

## Q9: What is A/B testing for LLM prompts?
**A**: Serve prompt variant A to 50% of users and variant B to the other 50%. Compare eval metrics, user engagement, and business KPIs. Ensure statistical significance (p-value < 0.05) before declaring a winner. Run for sufficient duration to account for day-of-week effects.

## Q10: How do you handle eval dataset leakage?
**A**: Ensure eval examples do not overlap with training data. Use temporal splitting (train on older data, eval on newer). Hash and deduplicate across datasets. Periodically refresh eval sets to prevent overfitting to benchmarks. Track eval set version alongside model version.

## Q11: What is regression testing for LLM apps?
**A**: A golden test suite that runs before every deployment. If any test fails (output quality drops below threshold, format breaks, latency spikes), the deployment is blocked. Regression tests catch unintended side effects of prompt changes, model updates, or infrastructure changes. Keep the suite updated with new edge cases.

## Q12: How do you build an evaluation pipeline?
**A**: (1) Curate a golden dataset with diverse examples. (2) Define metrics per use case (accuracy, faithfulness, format compliance). (3) Run automated evals with LLM-as-judge or reference-based metrics. (4) Compare against baseline scores. (5) Gate deployment on eval pass. (6) Log results for trend analysis. Tools: Promptfoo, DeepEval, custom scripts.

## Q13: What is eval drift and how do you handle it?
**A**: Eval drift occurs when the eval set becomes outdated or no longer reflects real-world usage. Production data distributions shift over time. Mitigation: continuously sample production data to refresh eval sets, monitor automated eval scores for downward trends, and re-calibrate thresholds quarterly.

## Q14: How do you set up CI for LLM evaluations?
**A**: Run eval suites in CI pipelines (GitHub Actions, GitLab CI) on every PR. Define quality gates: minimum scores on key metrics, maximum latency, cost budget. Use caching to avoid re-running expensive evals. Fail the PR if any gate is breached. Publish eval results as PR comments for visibility.

## Q15: What tools exist for LLM evaluation?
**A**: LangSmith (LangChain's tracing + eval platform), LangFuse (open-source observability), Promptfoo (CLI-based eval with LLM-as-judge), DeepEval (Python eval framework with 14+ metrics), RAGAS (RAG-specific eval), Weights & Biases (experiment tracking). Choose based on stack: Promptfoo for quick CLI evals, LangFuse for production observability.

## Q16: How do you evaluate prompt changes?
**A**: Before changing a prompt, run the current prompt against the eval set and record baseline scores. Run the new prompt against the same set. Compare metric deltas. If metrics improve, deploy. If mixed results, analyze failure cases to understand trade-offs. Never deploy a prompt change without running evals.

## Q17: What is human evaluation and when is it needed?
**A**: Human evaluators rate model outputs on quality dimensions (accuracy, tone, helpfulness). Needed when: automated metrics cannot capture nuance (creative writing, safety), LLM-as-judge shows bias, or the application is high-stakes (medical, legal). Use inter-annotator agreement (Cohen's kappa) to measure evaluator consistency.

## Q18: How do you measure latency and cost in LLM evaluation?
**A**: Track time-to-first-token (TTFT), time-to-last-token, total latency, and tokens per second. Calculate cost as: input_tokens * price_per_input + output_tokens * price_per_output. Set budgets per endpoint. Use streaming to improve perceived latency. Compare latency across model providers and prompt versions.

## Q19: How do you evaluate edge cases in LLM apps?
**A**: Build an edge case catalog: empty inputs, very long inputs, adversarial prompts, multi-language inputs, ambiguous queries, contradictory instructions, and domain-specific jargon. Run each through the eval pipeline and verify graceful handling. Add edge cases that fail to the golden dataset after fixing.

## Q20: What is context precision and context recall in RAG eval?
**A**: Context precision measures what fraction of retrieved documents are actually relevant to the query (precision@k). Context recall measures what fraction of needed information was retrieved. High precision with low recall means the retriever is conservative. Low precision with high recall means it is noisy. Both should be optimized together.

## Q21: How do you evaluate multimodal outputs?
**A**: Use task-specific metrics: caption quality (BLEU, METEOR), VQA accuracy, detection mAP, segmentation IoU. For multimodal LLMs, use benchmarks like MMMU, MMBench, and MathVista. Human eval is especially important for subjective multimodal tasks. Test for hallucination in image descriptions.

## Q22: What is a scoring rubric for LLM-as-judge?
**A**: A detailed scoring guide that defines each score level (1-5) with concrete criteria and examples. For example, score 5 = "directly answers the question with accurate details and no irrelevant information." Include examples of each score level. Share the rubric with evaluators (human or LLM) for consistency.

## Q23: How do you handle evaluation of safety and toxicity?
**A**: Use toxicity classifiers (Perspective API, OpenAI Moderation) on outputs. Test with adversarial inputs designed to elicit unsafe responses. Track refusal rate on known-harmful queries. Set zero-tolerance thresholds for high-severity categories (violence, PII). Evaluate both input filtering and output filtering separately.

## Q24: What is the cost of running evals at scale?
**A**: LLM-as-judge evals cost API calls per example. 1000 examples with GPT-4 judge at ~$0.03/query = ~$30 per full eval run. Budget for 2-3 runs per week. Use cheaper models (GPT-4o-mini, Claude Haiku) for routine evals and GPT-4 for critical assessments. Cache judge responses where possible.

## Q25: How do you choose the right eval metrics for your use case?
**A**: Match metrics to business goals: customer support needs helpfulness + safety; search needs relevance + precision; code generation needs correctness + compilation rate. Start with 3-5 core metrics, not 20. Automate what you can, supplement with human eval for quality. Review metrics quarterly as use cases evolve.

---

## Common Mistakes

- Relying on a single metric to evaluate model quality — always use multiple dimensions (accuracy, latency, safety, cost)
- Not having a golden dataset before deploying — you need a baseline to measure regression
- Running evals only once at launch — eval must be continuous in CI/CD to catch drift
- Using the same LLM as both generator and judge without bias mitigation — randomize order, use multiple judges
- Ignoring retrieval quality in RAG eval — a perfect generator with bad retrieval produces bad answers
- Not testing with adversarial inputs — safety evals must include edge cases and attack attempts
- Treating eval as a one-time project — production data shifts; refresh eval sets regularly
- Confusing latency evaluation with throughput evaluation — measure both p99 latency and requests/second
- Not versioning eval datasets — if you cannot reproduce eval results, you cannot trust them
- Skipping eval on small prompt changes — even one-word changes can break output format or quality

---

## Chapter Quiz (5 MCQ)

**Q1: What does RAGAS evaluate in a RAG pipeline?**
A. Only the LLM generation quality
B. Only the retrieval quality
C. Both retrieval quality and generation faithfulness/relevance
D. Only the embedding model quality

**Answer: C**

**Q2: What is the main risk of using LLM-as-judge without mitigation?**
A. It is too expensive
B. Position bias and self-enhancement bias affecting scores
C. It cannot score open-ended outputs
D. It requires human annotators

**Answer: B**

**Q3: Why should eval datasets be refreshed periodically?**
A. To increase storage costs
B. Because production data distributions shift and eval sets become stale
C. Because LLMs forget old data
D. To make the eval pipeline faster

**Answer: B**

**Q4: What should an LLM CI pipeline gate on?**
A. Only code compilation
B. Eval quality scores, latency budgets, and cost limits
C. Only the number of commits
D. Only the size of the PR diff

**Answer: B**

**Q5: What does context precision measure in RAG evaluation?**
A. How fast the retriever returns results
B. What fraction of retrieved documents are actually relevant to the query
C. How many tokens the LLM generates
D. The embedding dimension size

**Answer: B**

---

## Next

- [16-mlops/interview/qa.md](../16-mlops/interview/qa.md) — MLOps and production deployment
- [14-fine-tuning/interview/qa.md](../14-fine-tuning/interview/qa.md) — Evaluating fine-tuned models
- [13-agents/interview/qa.md](../13-agents/interview/qa.md) — Evaluating agent systems
- [12-rag/interview/qa.md](../12-rag/interview/qa.md) — RAG pipeline evaluation
- [17-security/interview/qa.md](../17-security/interview/qa.md) — Safety evaluation and guardrails
