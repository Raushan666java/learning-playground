# 15 — AI Eval & Observability (6 chapters)

## Key Concepts

| Concept | Tool | Purpose |
|---------|------|---------|
| Metrics | accuracy, precision, recall, F1 | Model quality |
| LLM-as-Judge | GPT-4 / Claude as evaluator | Automated evaluation |
| Tracing | LangFuse, LangSmith | Track LLM calls |
| Monitoring | Arize, WhyLabs | Detect drift |

## Practice

```python
practice/llm-judge.py         # LLM-as-judge implementation
practice/eval-dataset.py     # Create evaluation datasets
practice/tracing.py          # LangFuse integration
practice/metrics.py          # Calculate all metrics
```

## LLM-as-Judge

```python
def llm_judge(question: str, answer: str, expected: str) -> dict:
    prompt = f"""Rate the answer on accuracy 1-5.
Question: {question}
Expected: {expected}
Answer: {answer}
Return JSON: {{"accuracy": 1-5, "reasoning": "..."}}"""
    response = llm_call(prompt)
    return json.loads(response)
```
