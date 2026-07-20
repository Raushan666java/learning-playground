# AI Evaluation & Observability Interview Questions

## Q1: What metrics do you use to evaluate LLM outputs?
**A**: Core metrics: accuracy, precision, recall, F1 for classification; BLEU, ROUGE, METEOR for generation; faithfulness, relevance, helpfulness for RAG. Use LLM-as-judge for open-ended quality assessment.

## Q2: How does LLM-as-judge evaluation work?
**A**: Use a strong LLM (GPT-4, Claude) to score another model's outputs on criteria like helpfulness, harmlessness, honesty. Provide a rubric with scoring guidelines. Cheaper than human eval but can have position bias and self-enhancement bias.

## Q3: What is LangFuse and how do you use it?
**A**: Open-source observability platform for LLM apps. Traces prompt → LLM call → response with latency, cost, token usage. Enables debugging, cost analysis, and dataset creation for fine-tuning.

## Q4: How do you evaluate RAG pipelines?
**A**: Metrics: context precision (are retrieved docs relevant?), context recall (are all needed docs retrieved?), answer faithfulness (is answer grounded in context?), answer relevance (does answer address query?). Use tools like RAGAS or TruLens.

## Q5: What's the difference between unit tests and eval tests for AI?
**A**: Unit tests check specific behavior (output format, no profanity). Eval tests measure quality on benchmark datasets. Both are needed: unit tests catch regressions fast, evals measure overall performance.

## Q6: How do you detect and measure hallucination?
**A**: Check factual consistency between output and retrieved context. Use NLI models, self-consistency checks (ask same question multiple ways), or LLM-as-judge with a faithfulness rubric. Track hallucination rate over time.

## Q7: What is a golden dataset and how do you create one?
**A**: Curated set of (input, expected_output) pairs covering edge cases, common queries, and failure modes. Typically 100-1000 examples. Used to auto-evaluate changes before deployment. Update as new issues are discovered.

## Q8: How do you monitor LLM apps in production?
**A**: Track latency, token usage, cost per request, error rate, user feedback (thumbs up/down), and automated eval scores. Set up alerts for drift in response quality. Tools: LangFuse, Weights & Biases, MLflow.

## Q9: What is A/B testing for LLM prompts?
**A**: Serve prompt variant A to 50% of users and variant B to the other 50%. Compare eval metrics, user engagement, and business KPIs. Ensure statistical significance before declaring a winner.

## Q10: How do you handle eval dataset leakage?
**A**: Ensure eval examples don't overlap with training data. Use temporal splitting (train on older data, eval on newer). Hash and deduplicate. Periodically refresh eval sets to prevent overfitting to benchmark.

## Practice Checklist
- [ ] Can set up LangFuse tracing on an LLM app
- [ ] Can write LLM-as-judge evaluation rubrics
- [ ] Can calculate RAGAS metrics
- [ ] Can design a golden dataset
- [ ] Can build a production monitoring dashboard
