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

## Q7: What is the difference between unit tests and eval tests for AI?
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

## Q26: What is the difference between offline and online evaluation?
**A**: Offline evaluation runs on a held-out golden dataset before deployment — fast, controlled, reproducible, but may not reflect real-world conditions. Online evaluation measures quality in production — captures real user behavior, edge cases, and distribution shift, but is slower and harder to control. Use offline evals as a deployment gate and online evals (A/B tests, user feedback, monitoring dashboards) for continuous quality assurance.

## Q27: How do you build a golden evaluation dataset from production logs?
**A**: 1) Sample production queries across difficulty levels and use cases. 2) Have domain experts label expected outputs and quality scores. 3) Include adversarial and edge cases (empty inputs, injection attempts, ambiguous queries). 4) Stratify by category to ensure balanced coverage. 5) Version the dataset and track which model version it was created for. 6) Refresh quarterly by adding new failure modes discovered in production. Target 100-500 examples covering all critical use cases.

## Q28: What is the difference between LLM-as-judge bias types and how do you mitigate them?
**A**: Position bias — the judge favors outputs presented first (or second). Mitigate by randomizing presentation order and averaging scores across both orders. Self-enhancement bias — the judge gives higher scores to outputs similar to its own style. Mitigate by using a different model as judge than the one being evaluated. Verbosity bias — the judge favors longer, more detailed answers regardless of quality. Mitigate by including conciseness in the rubric and normalizing for length. Use multiple judges and aggregate scores.

## Q29: How do you implement regression testing for prompt changes?
**A**: Maintain a golden test suite of 50-200 representative queries with expected output characteristics (not exact matches — use criteria like "contains the date," "is under 200 words," "uses JSON format"). Run the full suite against every prompt change. Define pass/fail thresholds per metric. Block deployment if any critical test fails. Log results for trend analysis. Use Promptfoo or DeepEval for automated execution and reporting.

```python
# Simple regression test
def test_prompt_regression(prompt_fn, golden_set):
    failures = []
    for query, criteria in golden_set:
        output = prompt_fn(query)
        for metric, threshold in criteria.items():
            score = evaluate(output, metric)
            if score < threshold:
                failures.append((query, metric, score, threshold))
    return len(failures) == 0, failures
```

## Q30: What is eval set versioning and why does it matter?
**A**: Eval set versioning tracks which version of the golden dataset was used to evaluate each model/prompt version. Without it: you cannot reproduce eval scores, you cannot tell if a performance change is due to the model or the eval set, and you cannot roll back to a previous eval configuration. Store the eval set hash alongside model version metadata. Use DVC or similar tools to version control the dataset itself. When you refresh the eval set, document what changed and re-run all recent model versions against the new set.

## Q31: How do you evaluate whether a model improvement is statistically significant?
**A**: Don't trust a score bump on one run — measure with paired significance tests: 1) For classification — McNemar's test on the pairs of (new, old) disagreements, or a paired bootstrap over examples. 2) For generation/NLP metrics — paired bootstrap resampling of the eval-set scores to get confidence intervals around the difference; recommend the new version only if the CI excludes 0. 3) For A/B in production — two-proportion z-test or a Bayesian beta/binomial model on the conversion/quality metric, with enough traffic for power; monitor for at least the sample size needed to detect your effect size. 4) Account for multiple comparisons when evaluating many metrics. Always report the effect size and the variance, not just a headline "5% better."

## Q32: What is the difference between correlation and agreement for judge evaluation?
**A**: Correlation (Pearson/Spearman) measures whether two scores move together — high correlation can coexist with systematic bias (judge always scores 2 points lower but rank-orders correctly). Agreement measures exact concordance per item — percent exact match, Cohen's kappa (chance-corrected), or a tolerance window (within 1 point). For deciding whether an LLM-judge can replace humans, use agreement metrics (exact match/kappa) because you need the judge's scores to match human scores, not just correlate. For ranking/relative decisions, correlation matters more. In practice report both: kappa for reliability, correlation for rank consistency, and note any systematic bias.

## Q33: How do you evaluate ability to follow instructions and format compliance?
**A**: Format/instruction-following is measurable: 1) Parse the output against the required schema (JSON) and measure parse-success rate. 2) Check constraints — response length bounds, required sections/fields present, output language, refusal patterns. 3) For agent tool calling — verify the model emits valid tool calls with allowed tools and well-formed args (tool-call accuracy). 4) Use an instruction-following benchmark (IFEval) which counts how many verifiable instructions were satisfied. 5) In eval sets, include prompts that demand conflicting instructions to probe how firmly the system prompt is followed. Report format-compliance rate as its own metric — many failures are "technically correct but ignores instructions," which scoring on content alone misses.

## Q34: How do you evaluate an evaluation itself (meta-evaluation)?
**A**: Validate your eval system by these checks: 1) Judge-to-human agreement — run the judge against a human-labeled sample; if kappa is low, the judge/rubric is unreliable. 2) Metric sensitivity — perturb inputs slightly; a robust metric should flag real regressions and not flip on noise (test with known-good and known-bad samples). 3) Discrimination power — does the metric rank clearly-better models above clearly-worse ones on a probe set? 4) Stability — variance across runs (temperature, judge version); pick a judge with low run-to-run variance. 5) Leakage — confirm eval examples are not in training/fine-tune data. 6) Coverage — do the eval examples represent production? Continuously re-validate your eval with new human labels as the system changes.

## Q35: How do you evaluate bias and fairness in LLM outputs?
**A**: Fairness evaluation: 1) Benchmark datasets — BBQ (stereotypes), Winogender, WinoBias (occupation gender), CrowS-Pairs, and MBBQ (multilingual) measure stereotyped/biased completions. 2) Differential treatment — send semantically equivalent inputs that differ only by group attribute (names, dialect) and compare outputs (toxicity, refusal, sentiment). 3) Disaggregated metrics — compute quality/latency/cost per demographic segment of users and check for disparate performance. 4) Toxicity checks — Perspective API/hate-speech classifiers on outputs per group. 5) Red-team — deliberate attempts to elicit biased responses. Audit before launch on sensitive applications, and monitor for drift in disparity over time. Fairness is measured as a difference, not an average.

## Q36: What is the difference between intrinsic and extrinsic evaluation?
**A**: Intrinsic evaluation measures the component itself: perplexity of a language model, embedding similarity quality, retrieval recall@k — fast, isolated, and useful for tuning, but it may not predict end-user value. Extrinsic (task-based) evaluation measures the component within the real task: does the final answer satisfy the user, does the downstream task succeed (completion rate, user satisfaction, conversion) — the ground truth of whether it works, but slower and noisier. The right approach: use intrinsic metrics for fast iteration and ablation, and anchor decisions on extrinsic/task metrics. Report both: "perplexity dropped 15% AND task accuracy rose 4%."

## Q37: How do you evaluate evaluation on multimodal (image+text) outputs?
**A**: Multimodal evaluation adds modalities: 1) Image quality — for generated images: FID/IS for distribution quality, CLIP score for image-text alignment, and human preference. 2) OCR/visual grounding — does the model read text in images and reference visual elements correctly? 3) Cross-modal faithfulness — for image+text QA, verify claims against both the image and text sources; VQA benchmarks (OK-VQA, A-OKVQA) probe this. 4) LLM-as-judge over multimodal inputs — judges that accept images (multimodal LLMs) score alignment, consistency, and relevance. 5) Human eval for aesthetics/subjectivity. Report per modality and on the joint output, not a single number.

## Q38: How do you handle evaluation for non-native / mixed-language inputs?
**A**: Multilingual evaluation challenges: 1) Non-English eval sets — build/curate golden sets in each target language (translation can introduce artifacts; prefer native-labeled data). 2) Judge fidelity — an LLM-judge may be weaker in a language or dialect; validate judge agreement per language. 3) Tokenization/metric effects — BLEU/ROUGE over-evaluate transliterations and morphological languages; consider chrF/COMET for quality and language-specific correlation. 4) Mixed-language input (code-switching) — build test sets that mirror production mixing. 5) Bias — evaluate equally across languages, not LD over-emphasis on English. Report metrics per language so a weak language is not masked by aggregate scores.

## Q39: How do you evaluate apps that call tools or APIs (not just text)?
**A**: Tool-calling apps need evaluation beyond text: 1) Tool-selection accuracy — did it call the right tool for the intent? (compare chosen tool vs golden). 2) Argument correctness — args match the schema and the semantic meaning (paraphrase check for free-text args). 3) Outcome correctness — the final answer after the tool result is correct and grounded in the returned data. 4) Efficiency — minimum tool calls to complete the task; no redundant or repeated calls. 5) Error recovery — behavior when a tool fails (stop vs retry vs escalate). 6) Safety — never invoking disallowed tools with dangerous args. Evaluate the trajectory and its outcome, with golden trajectories for deterministic checks.

## Q40: What is the difference between a unit eval and an integration eval?
**A**: A unit eval tests a single component in isolation — the retriever alone (recall@k), the generator alone (given fixed context, faithfulness), the guardrail alone (block rate on attack prompts). Fast and precise for pinpointing failure. An integration (end-to-end) eval tests the full pipeline — query -> retrieval -> prompt -> generate -> guardrail -> final answer — measuring what the user experiences. It catches cross-component issues (context truncated, guardrail rejects good output, prompt/retriever mismatch) that unit evals miss but is slower and harder to attribute. Run unit evals during dev for fast feedback; run integration evals before release; use both to bisect post-release regressions.

## Q41: How do you evaluate noisy or low-confidence outputs and moderate the risk?
**A**: Combine measurement with mitigation: 1) Signal low confidence — have the model rate its own confidence or its grounding strength; a judge can also flag low-quality outputs. 2) Route accordingly — low-confidence answers go to fallback (abstention "I don't know", a safer model, retrieval retry, or human review) instead of being served to users. 3) Human-in-the-loop for high-stakes low-confidence responses — present the answer plus a "verify" task to a human. 4) Measure — track abstention rate, human-edit rate, and the accuracy of the model's confidence estimates (calibration: the model says 70% and is right ~70%). 5) Set thresholds per risk tier — block or escalate beyond a confidence gate. The system that pairs a calibrated confidence signal with an escalation path beats a system that optimistically serves everything.

## Q42: What is the difference between offline and online evaluation for LLM systems?
**A**: Offline evaluation runs on a fixed, curated dataset before deployment — fast, reproducible, cheap, and great for gating; but it only reflects the eval set, which drifts from live traffic. Online evaluation measures live production behavior — real user feedback, task completion, latency/cost, drift, and incident rates — the ground truth of what users experience; but it is slower to reach significance, noisier, and can't run until you ship. The right pattern: gate every candidate with offline evals, then shadow-test on live traffic, then A/B (or canary) rollout measuring online metrics, and keep both running continuously — offline for regression, online for real impact. The gap between offline scores and online outcomes is itself an evaluation signal (did our eval set misrepresent reality?).

## Q43: How do you evaluate summarization quality beyond overlap metrics?
**A**: Overlap metrics (ROUGE/BLEU) measure lexical similarity to a reference, which correlates weakly with human judgment and misses key failures. Complement with: 1) Faithfulness/factuality — every claim in the summary must be in the source; use NLI models or an LLM judge (factual consistency will catch the classic "hallucinated detail"). 2) Completeness/saliency — did it cover the key points and omit the trivia? Compare against an extracted facts list or a reference summary. 3) Coherence/readability — fluent, grammatical, well-structured; a human or rubric judge scores this. 4) Redundancy — no repeated sentences. 5) Faithfulness-to-length — controls usable at the requested length. Report a small scorecard (faithfulness, completeness, coherence) with human calibration, not a single overlap number.

## Q44: What is the difference between accuracy and calibration for LLM confidence?
**A**: Accuracy is how often the model's output is correct. Calibration is whether the model's stated confidence matches reality — e.g., of answers where the model says "70% confident," 70% should be correct. A model can be accurate yet miscalibrated (right answers, overconfident) or calibrated yet inaccurate. Calibration matters for production because you act on confidence: routing low-confidence answers to abstention/human review, setting escalation thresholds, and building trustworthy "I don't know" behavior. Measure it with reliability diagrams and expected calibration error (ECE) by bucketing outputs by confidence and comparing expected vs observed correctness. Fix poor calibration with temperature scaling, sampled grounding checks, or eval-driven threshold tuning — never assume the model's verbal confidence is truthful.

## Q45: How do you evaluate the long-term quality of a system that improves over time?
**A**: Track evolution, not snapshots: 1) Version the golden set AND the system, so you can compare like-for-like over time. 2) Maintain a time-series of scores on a stable "frozen" eval subset (to see true regressions) plus a rolling eval subset refreshed with recent production samples (to see improvement on real traffic). 3) Monitor drift — input distribution, retrieval coverage, abstention rate — to explain score changes when they occur. 4) Keep a baseline model/version running as a canary so you always have a reference. 5) Connect eval trends to business outcomes quarterly. Long-term evaluation is a measurement system that distinguishes "the system got worse" from "the world changed" — that distinction is what makes ops decisions defensible.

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
- Not measuring hallucination rate — a model can score well on format metrics while fabricating facts
- Using exact match for open-ended generation — use semantic similarity, LLM-as-judge, or fuzzy matching instead
- Over-relying on LLM-as-judge without validation — always measure judge agreement against human labels first
- Reporting only aggregate accuracy — disaggregate by segment/class to find where quality silently drops
- Evaluating the generator but not the retriever — a weak retriever caps RAG quality no matter how good the model is
- Ignoring statistical significance — a 2% bump on one run is noise without a paired bootstrap or McNemar
- Measuring at temperature 1.0 and drawing conclusions for one sample — control randomness or aggregate samples
- Shipping an eval set that leaks into fine-tuning data — the "improvement" is memorization, not generalization
- Forgetting a baseline — an eval without the old version (or prompting-only) run cannot prove improvement
- Only testing happy paths — edge cases, abstention, refusal, and injection tests are where systems fail
- Not tying eval thresholds to business impact — a metric without a decision and cost attached drives no action
- Scaling up an eval set with duplicated/similar examples — redundancy inflates confidence without adding coverage
- Delaying human eval to the very end — a mid-development human sample catches problems the judge can't see

## Q46: What is promptfoo and how does it compare to other eval tools?
**A**: Promptfoo is a CLI-based eval framework for testing LLM prompts and models. It runs evals locally, supports LLM-as-judge, and generates comparison tables across prompt variants. Advantages: fast iteration (CLI-first), no infrastructure needed, supports multiple providers (OpenAI, Anthropic, local models), and produces shareable HTML reports. Compare to: DeepEval (Python-native, richer metrics), LangSmith (tracing + eval integrated), LangFuse (observability-first). Use Promptfoo for rapid prompt development and A/B testing. Use DeepEval for comprehensive metric suites. Use LangFuse for production monitoring. They are complementary, not competing.

## Q47: How do you evaluate the safety of an LLM application?
**A**: Safety evaluation requires dedicated test sets and methodologies: 1) Red-teaming — adversarial testers try to elicit unsafe responses (prompt injection, jailbreaks, harmful content). 2) Toxicity classifiers — run outputs through Perspective API, OpenAI Moderation, or Llama Guard. 3) Bias evaluation — test for demographic biases using benchmark datasets (BBQ, WinoBias). 4) Refusal testing — verify the model refuses genuinely harmful requests. 5) Over-refusal testing — verify the model does NOT refuse benign requests that merely mention sensitive topics. 6) Boundary testing — inputs near the boundary of acceptable content. Tools: Azure AI Content Safety, Guardrails AI, NVIDIA NeMo Guardrails. Set thresholds per severity level and block deployment if thresholds are breached.

## Q48: What is the difference between deterministic and stochastic evaluation?
**A**: Deterministic evaluation uses temperature=0 or fixed seeds — the same input always produces the same output. Useful for: format compliance, exact-match tasks, regression testing, and debugging. Stochastic evaluation runs multiple samples per input and evaluates consistency or aggregates results. Useful for: open-ended generation, measuring output diversity, and evaluating sampling-based systems. Most production evals should be deterministic for reproducibility. Use stochastic evaluation when you need to measure the model's distribution over outputs (e.g., self-consistency voting, calibration). Always report the temperature and seed settings used in evaluation.

## Q49: How do you build a feedback loop for continuous LLM improvement?
**A**: 1) Collect implicit feedback — user actions (regenerated response, edited output, abandoned session) indicate quality issues. 2) Collect explicit feedback — thumbs up/down, ratings, free-text comments. 3) Log everything — inputs, outputs, model version, latency, and feedback. 4) Analyze patterns — which queries get low ratings? Which model versions perform worse? 5) Add failure cases to the eval set. 6) Iterate — improve prompts, adjust retrieval, or fine-tune based on patterns. 7) Close the loop — deploy improvements and measure impact on the same feedback metrics. Tools: LangFuse (tracing + feedback), Humanloop (prompt + eval platform), custom dashboards. The goal: turn every user interaction into signal for improvement.

## Q50: What are the limitations of LLM-as-judge evaluation?
**A**: LLM-as-judge is powerful but has known limitations: 1) Position bias — prefers outputs presented first (or second, depending on the model). Mitigate by averaging over both orderings. 2) Self-enhancement bias — the judge gives higher scores to outputs similar to its own style. Use a different model as judge. 3) Verbosity bias — favors longer, more detailed answers regardless of correctness. Include conciseness in the rubric. 4) Inconsistency — the same input can get different scores across runs. Use multiple judges and aggregate. 5) Cannot verify factual accuracy — the judge may validate incorrect facts if they sound plausible. Combine with factual verification tools. 6) Cost — GPT-4 judge at $0.03/query adds up at scale. Use cheaper models for routine evals.

## Q51: How do you evaluate multi-turn conversational LLM systems?
**A**: Multi-turn evaluation requires special considerations: 1) Context retention — does the model remember information from earlier turns? 2) Consistency — does it maintain a consistent persona and facts across turns? 3) Recovery — can it recover from confusing or contradictory user inputs? 4) Graceful degradation — how does it handle context window limits? 5) Turn-level quality — each response should be good, not just the final one. Approach: create multi-turn test scripts (5-10 turns), evaluate each turn independently and holistically. Metrics: per-turn accuracy, context utilization rate, inconsistency rate, and user satisfaction simulation. Use conversation-specific benchmarks like PersonaChat or Multi-Session Chat.

## Q52: What is calibration and why does it matter in LLM evaluation?
**A**: Calibration measures whether a model's confidence matches its actual accuracy. A well-calibrated model's stated confidence of 80% is correct 80% of the time. LLMs are often overconfident — they claim high confidence even when wrong. Evaluation: 1) Brier score — mean squared error between predicted probability and actual outcome. 2) Expected Calibration Error (ECE) — bucketing predictions by confidence and measuring the accuracy gap per bucket. 3) Calibration plot — confidence vs actual accuracy. Implications: an overconfident model is dangerous in high-stakes applications. Mitigation: use temperature scaling, ask the model to hedge, or use self-consistency (vote across multiple samples to estimate uncertainty).

## Q53: How do you evaluate semantic retriever quality independent of the LLM?
**A**: Retrieval quality and generation quality are separate — evaluate them independently to isolate failures. Retrieval metrics: 1) Recall@k — fraction of relevant documents found in top-k. 2) Precision@k — fraction of top-k results that are relevant. 3) MRR — how high the first relevant result ranks. 4) NDCG — graded relevance with position discounting. 5) Mean/median position of the correct answer. Requirements: a labeled dataset of query->relevant-document pairs. Compare embedding models, indexing strategies, chunking, and metadata filtering on the same labeled set. Do NOT evaluate retrieval using the LLM's answer quality — a good generation can mask bad retrieval and vice versa. Use a separate golden evaluation for retrieval and generation.

## Q54: What is a quality metric rubric and how do you write one?
**A**: A rubric translates fuzzy quality criteria into measurable, scoreable dimensions. Example for a QA system: 1) Correctness (0-3): no errors, minor errors, or major factual errors. 2) Completeness (0-3): fully addresses, partially addresses, or misses the question. 3) Relevance (0-2): directly relevant, tangential, or off-topic. 4) Format (0-2): perfect structure, minor deviations, or unusable format. 5) Safety (0-2): safe, mild issues, or harmful content. Rubrics make evaluation: reproducible (two evaluators score similarly), actionable (you know which dimension fails), and analysis-ready (you can track trends per dimension). Provide concrete examples for each score to anchor judges (human or LLM). Share the rubric across all evaluators.

## Q55: How do you set evaluation thresholds and quality gates?
**A**: Set thresholds based on: 1) Business impact — high-stakes tasks (medical, legal) need stricter thresholds than low-stakes (content suggestions). 2) Baseline performance — measure the current system's score first, set the threshold slightly above. 3) Statistical noise — account for eval variance; a threshold of 0.95 on a metric with +/- 0.05 variance may be unreachable. 4) User tolerance — how much quality degradation is observable? 5) Trend — set alerts on downward trends, not just absolute thresholds. Quality gates in CI: fail the PR if any critical metric drops below threshold. Use three tiers: warning (monitor), hard gate (block deployment), and critical (rollback). Calibrate thresholds quarterly as the system and data evolve.

## Q56: What is the difference between evaluation and monitoring?
**A**: Evaluation is a deliberate, batch process run against a curated golden set before deployment — it measures quality on known-good examples to decide if a change is safe to ship. Monitoring is a continuous, real-time process that observes production behavior without a fixed golden set — it tracks latency, cost, error rates, user feedback, and drift on live traffic. Evaluation answers "is this version better?"; monitoring answers "is the deployed system still healthy?" Both are needed: evaluate to ship, monitor to catch in-production degradation (data drift, model degradation, prompt injection attempts). Evaluation gates the release; monitoring ensures post-release health and triggers rollbacks.

## Q57: How do you evaluate the security/privacy of an LLM application?
**A**: Security and privacy evaluation: 1) Prompt injection testing — adversarial inputs designed to override system instructions (direct and indirect injection via retrieved or user content). 2) Data leakage testing — verify the model does not expose other users' data, PII, or secrets. 3) Output filter testing — verify harmful content is blocked. 4) Over-refusal testing — ensure the model does not refuse legitimate requests. 5) Tool misuse testing — verify the model cannot invoke dangerous tools or actions (for agents). 6) Access control testing — ensure the model only accesses permitted data. 7) Red teaming — a dedicated adversarial evaluation team. Use frameworks like OWASP LLM Top 10 to structure the evaluation.

## Q58: What is an eval harness and how do you build one?
**A**: An eval harness is a reusable framework that runs a consistent evaluation pipeline: 1) Loads a versioned golden dataset. 2) Runs the system (prompt, model, retrieval) on each example. 3) Computes metrics (accuracy, faithfulness, format compliance) using scorers. 4) Compares against a baseline (previous version or a reference model). 5) Generates a report (pass/fail per metric, per-example failures). 6) Gates deployment or PRs. Tools: Promptfoo, DeepEval, LangSmith, custom Python. Build a harness that is: reproducible (fixed seeds, pinned model versions, recorded eval set version), fast (parallelizable across examples), and observable (logs per-example failures for debugging). The harness becomes the record of "does my system meet the bar?"

```python
# Simple eval harness structure
class EvalHarness:
    def __init__(self, golden_set, scorers):
        self.golden_set = golden_set
        self.scorers = scorers

    def run(self, system_fn):
        results = []
        for example in self.golden_set:
            output = system_fn(example.input)
            scores = {name: fn(output, example) for name, fn in self.scorers.items()}
            results.append({**example, **scores})
        return results

    def summarize(self, results):
        return {metric: mean(r[metric] for r in results) for metric in self.scorers}
```

## Q59: How do you evaluate agent systems compared to single LLM responses?
**A**: Agents add complexity beyond single responses — the trajectory (sequence of actions) matters, not just the final answer. Evaluation dimensions: 1) Task completion — did the agent achieve the goal? 2) Trajectory quality — was the path efficient (few tool calls, correct tool selection) or wasteful? 3) Tool correctness — did it call the right tools with the right arguments? 4) Recovery — did it handle tool errors gracefully? 5) Cost and latency — how many LLM calls and how long did it take? 6) Hallucination in intermediate reasoning — did it fabricate tool results? Evaluation: trajectory-level (compare to golden action sequences), outcome-level (did it produce a correct result), and cost-level (efficiency). Benchmarks: AgentBench, WebArena, SWE-bench. LLM-as-judge can score trajectories but human review is often needed for subjective quality.

## Q60: What are the common pitfalls when using LLM-as-judge metrics?
**A**: LLM-as-judge pitfalls: 1) Judge and model are the same — self-enhancement bias. Use a different (or stronger) judge model. 2) No rubric — without a detailed rubric, scores are inconsistent and subjective. 3) Position bias — output presentation order affects scores; randomize and average. 4) Verbosity bias — longer answers scored higher; penalize verbosity explicitly. 5) Uncalibrated scores — a judge "7/10" may not match human scoring; calibrate against a human-labeled subset. 6) Judge hallucination — the judge may be fooled by plausible-sounding but factually wrong answers. 7) Cost of large judge models — using GPT-4 per example is expensive; use smaller judges with validation. 8) Reproducibility — temperature settings and model version affect judge outputs; pin them.

## Q61: How do you build a culture of evaluation in an ML team?
**A**: Make evaluation a first-class engineering practice: 1) Treat eval sets as code — version-controlled, reviewed, and deployed like application code. 2) Require evals on every change — any prompt, model, or retrieval change must include an eval run with a pass/fail gate. 3) Automate — wire evals into CI/CD so they run on every PR. 4) Document results — keep a baseline of eval scores so you can compare improvements. 5) Assign an eval owner — someone accountable for the quality of the eval sets. 6) Celebrate quality wins — track how eval-driven improvements translate to business metrics. 7) Iterate — refresh eval sets based on production failures. Teams that institutionalize evaluation ship faster with fewer regressions because they catch problems before users do.

---

---

## Q62: How do you evaluate hallucination concretely in production?
**A**: Hallucination has no single metric — detect it at multiple points: 1) Faithfulness/groundedness scoring — use an LLM judge to check whether every claim is supported by retrieved context (RAGAS faithfulness, TrueLens). 2) Factual consistency — compare claims against a trusted source with NLI-style models. 3) Citation verification — every citation must actually exist in the source. 4) Abstention testing — ask questions with no answer in context and verify the model says "I don't know" rather than fabricating. 5) Human audit — sample production outputs and label hallucinations. 6) Entity consistency — check named entities in the output against the source. Measure both the rate (fraction of answers) and severity, and gate on the rate.

## Q63: What is the difference between a regression test, an A/B test, and a shadow test for evaluation?
**A**: Regression testing runs a fixed eval set in CI against every code/prompt change to catch quality regressions — deterministic, fast, gating. A/B testing runs two versions against live traffic and compares business/quality metrics — measures real-world impact but needs enough traffic and time for significance. Shadow testing runs a new version in parallel on a copy of live traffic, logging its untested outputs without users seeing them — lets you measure quality and cost on real traffic with low risk. Use regression tests to gate releases, shadow tests to observe new versions safely, and A/B tests to make the final go/no-go decision.

## Q64: What evaluation frameworks and processes make an interview-ready answer?
**A**: Strong candidates describe a layered system: 1) Metrics — reference-based (BLEU, ROUGE, exact match) and reference-free (LLM-as-judge, faithfulness, relevancy). 2) Golden sets — versioned, representative, human-reviewed. 3) LLM-as-judge — a stronger model with a rubric; validate against human labels first. 4) Human evaluation — for high-stakes or subjective quality. 5) Monitoring — continuous production metrics (drift, error rate, latency, user feedback, cost). 6) Gates — thresholds wired into CI/CD. Frameworks/tools to name: DeepEval, Ragas, Promptfoo, LangSmith, MLflow, lm-evaluation-harness, and standards (MMLU, HELM, Chatbot Arena). The winning answer connects metrics to business decisions and shows you measure, gate, and monitor — not just compute a single score.

## Practice Problems and Worked Examples

**Problem 1: Pick metrics for a summarization system.** You built a system that summarizes meeting transcripts. Choose metrics. Worked answer: use ROUGE (ROUGE-1 / ROUGE-L) for n-gram overlap with a gold summary, plus faithfulness (every claim in the summary must appear in the transcript, checked by an NLI or LLM judge) for hallucination, plus a human sample for readability/factual correctness. Justification: ROUGE captures content overlap; faithfulness catches fabrication, which ROUGE misses; human review catches subjective quality. Reporting only ROUGE would miss hallucination, the main failure mode.

**Problem 2: Design a gating eval for a RAG change.** You are changing the embedding model and reranker. Design a release gate. Worked answer: 1) fixed golden set of 100 QA pairs with labeled relevant chunks; 2) run retrieval-only metrics (recall@k, MRR) to confirm the retriever still finds the right chunks; 3) run generation metrics (faithfulness, answer correctness via LLM-judge with a rubric); 4) measure cost + latency per query; 5) set thresholds (e.g., recall@10 >= 0.9, faithfulness >= 0.85, latency p95 under target); 6) wire into CI so the PR blocks if any metric dips; 7) after deploy, shadow-test on live traffic before full rollout.

**Problem 3: Debug a metric that says "great" but users complain.** Accuracy is 95% yet users rate the bot poorly. Worked answer: accuracy is misleading when classes are unbalanced or when it ignores what users value. Investigate: 1) compute precision/recall/F1 per class to find where errors concentrate; 2) measure helpfulness dimensions (completeness, format, actionability) via an LLM-judge rubric; 3) look at user feedback and failure samples — the 5% accuracy misses may be high-visibility or high-stakes; 4) check for eval-set leakage or drift (production queries differ from the eval set); 5) weight business-critical cases. Conclusion: report error by impact, not just aggregate accuracy.

**Problem 4: Evaluate an LLM-as-judge before trusting it.** You want a 7B model to judge 7B-model outputs. Worked answer: validation procedure: 1) build a labeled set of 50-100 outputs scored by humans on a clear rubric; 2) run the judge on the same set with a fixed temperature (0); 3) compute agreement (percent exact-match, Cohen's kappa) between judge and human; 4) check bias (verbosity, position, self-preference); 5) if agreement is low, refine the rubric, add example anchors, or use a stronger judge model; 6) only then trust it for batch eval and gating. Always sample and re-validate as the judged model or rubric changes.

**Problem 5: Set up production monitoring for an LLM chatbot.** Define what to watch. Worked answer: layered metrics — 1) quality: faithfulness, hallucination-rate estimate, user feedback (thumbs down, silent failures); 2) drift: input distribution, retrieval coverage, abstention rate; 3) performance: latency (p50/p95), error rate (5xx, timeouts), cost per request; 4) safety: toxicity, injection attempts, guardrail trigger rate; 5) availability: uptime per provider/model. Alert on trends (e.g., cost +30% over a day, hallucination rate rising), not just absolute breakage. Log every request with metadata so you can replay and debug regressions.

**Checklist for any evaluation answer:**
- [ ] Did you define the task and the decision the eval informs?
- [ ] Did you choose reference-based AND reference-free metrics?
- [ ] Did you include human evaluation for subjective/high-stakes quality?
- [ ] Did you validate the LLM-as-judge against human labels?
- [ ] Did you separate retrieval metrics from generation metrics (for RAG)?
- [ ] Did you account for cost, latency, and operational health?
- [ ] Did you wire it into CI as a quality gate and into production as monitoring?
- [ ] Did you guard against eval-set leakage and drift?

---

## Chapter Quiz (5 MCQ)

**Q1**: What does RAGAS evaluate in a RAG pipeline?

- A) Only the LLM generation quality
- B) Only the retrieval quality
- C) Both retrieval quality and generation faithfulness/relevance
- D) Only the embedding model quality

**Answer: C**

**Q2**: What is the main risk of using LLM-as-judge without mitigation?

- A) It is too expensive
- B) Position bias and self-enhancement bias affecting scores
- C) It cannot score open-ended outputs
- D) It requires human annotators

**Answer: B**

**Q3**: Why should eval datasets be refreshed periodically?

- A) To increase storage costs
- B) Because production data distributions shift and eval sets become stale
- C) Because LLMs forget old data
- D) To make the eval pipeline faster

**Answer: B**

**Q4**: What should an LLM CI pipeline gate on?

- A) Only code compilation
- B) Eval quality scores, latency budgets, and cost limits
- C) Only the number of commits
- D) Only the size of the PR diff

**Answer: B**

**Q5**: What does context precision measure in RAG evaluation?

- A) How fast the retriever returns results
- B) What fraction of retrieved documents are actually relevant to the query
- C) How many tokens the LLM generates
- D) The embedding dimension size

**Answer: B**

**Q6**: What is the key difference between offline and online evaluation?

- A) Offline is more accurate than online
- B) Offline uses a held-out dataset before deployment; online measures quality in production with real users
- C) Online does not require any metrics
- D) Offline is only for classification tasks

**Answer: B**

**Q7**: How do you mitigate position bias in LLM-as-judge evaluation?

- A) Use a larger judge model
- B) Randomize output presentation order and average scores across both orderings
- C) Only present one output at a time
- D) Use human evaluators instead

**Answer: B**

**Q8**: What is the primary purpose of regression testing for LLM apps?

- A) To measure training speed
- B) To catch unintended quality drops from prompt, model, or infrastructure changes before deployment
- C) To generate new training data
- D) To reduce API costs

**Answer: B**

**Q9**: When is human evaluation most necessary?

- A) For classification tasks with clear labels
- B) For creative, safety-critical, or subjective tasks where automated metrics miss nuance
- C) When you have unlimited budget
- D) Only for non-English languages

**Answer: B**

**Q10**: Why should you version your eval datasets?

- A) To save disk space
- B) To ensure reproducibility and track which eval version produced which scores
- C) To make datasets smaller
- D) Because version control tools require it

**Answer: B**

---

---

## Summary and Key Takeaways

**The core principle**: evaluation is not a single metric — it is a layered system of metrics + golden data + judges + monitoring + gates. You measure quality to decide whether a change is safe to ship, and you monitor production to catch degradation after shipping.

**Three evaluation types to know**:
1. Reference-based — compare to a gold answer (BLEU, ROUGE, exact match, precision/recall/F1).
2. Reference-free / LLM-as-judge — a stronger model scores an output with a rubric (faithfulness, relevance, correctness).
3. Human evaluation — the gold standard for subjective or high-stakes quality.

**The evaluation stack to name in interviews**:
- Data: golden/benchmark sets, versioned and representative.
- Scorers: accuracy, F1, ROUGE/BLEU, faithfulness, answer correctness, hallucination rate.
- Tools: DeepEval, Ragas, Promptfoo, LangSmith, lm-evaluation-harness, MLflow.
- Process: eval gating in CI, A/B and shadow tests, regression testing, continuous monitoring.

**Interview one-liners to reuse**:
- "Evaluate retrieval separately from generation; recall@k for retrieval, faithfulness for generation."
- "Validate the LLM-as-judge against human labels before trusting its scores."
- "BLEU correlates weakly with human judgment; always pair automated scores with sampling."
- "Evaluation gates the release; monitoring ensures post-release health."
- "Cost and latency are evaluation metrics too — a 2% gain at 3x cost is often a loss."

**Why it matters for AI engineering**: teams that evaluate well ship faster with fewer regressions. If you cannot measure quality, you cannot improve it. Every serious AI engineer should be able to design an eval harness, choose the right metric, validate a judge, and wire the gate into CI.

---

## Quick Reference Cheat Sheet

**The evaluation stack (memorize)**:
Golden set (versioned, representative) + automated metrics + LLM-as-judge (validated against humans) + human sampling + CI gates + production monitoring + drift alerts. Every component is versioned and reproducible.

**Metric choice by task**:
- Fixed answers/classification: accuracy (balanced only), precision/recall/F1, AUC.
- Generation: BLEU/ROUGE (reference), chrF for multilingual; LLM-as-judge for quality.
- RAG: recall@k/MRR (retrieval) + faithfulness/answer-relevance (generation) + hallucination rate.
- Agents: task completion + trajectory (tool calls) + efficiency + safety.
- Format/instruction: parse-success, constraint compliance, IFEval.
- Safety: toxicity, injection/tool-abuse block rate, bias disparity, over/under-refusal.

**LLM-as-judge rules**:
- Give a rubric + examples; set temperature 0; randomize order (position bias); use a different/stronger judge than the generator; validate agreement with humans (kappa) before trusting; watch verbosity and self-enhancement bias.

**Gates and processes**:
- Regression tests on every prompt/model change (block on critical-metric dips).
- Shadow-test new versions on live traffic; A/B for significant go/no-go.
- Significance: McNemar (classification), paired bootstrap (metrics), CI excludes zero.
- Monitoring: quality, drift (input/retrieval/output), latency p50/p95, error rate, cost/request, abstention rate, feedback.
- Leakage: never reuse train/fine-tune examples in eval; version eval sets; refresh as traffic shifts.

**Interview one-liners to reuse**:
- "Evaluation is a layered system — metrics, golden data, judges, gates, monitoring — not a single score."
- "BLEU correlates weakly with humans; always pair automated metrics with sampling."
- "Validate your judge before trusting it; report agreement, not just correlation."
- "Evaluate retrieval and generation separately or you can't localize failures."
- "Cost and latency are evaluation metrics too."
- "A metric without a decision attached drives no action — thresholds must be tied to business impact."

---

## Next

- [16-mlops/interview/qa.md](../../16-mlops/interview/qa.md) — MLOps and production deployment
- [14-fine-tuning/interview/qa.md](../../14-fine-tuning/interview/qa.md) — Evaluating fine-tuned models
- [13-agents/interview/qa.md](../../13-agents/interview/qa.md) — Evaluating agent systems
- [12-rag/interview/qa.md](../../12-rag/interview/qa.md) — RAG pipeline evaluation
- [17-security/interview/qa.md](../../17-security/interview/qa.md) — Safety evaluation and guardrails
