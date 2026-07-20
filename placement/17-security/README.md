# 17 — AI Security & Guardrails (6 chapters)

## Key Threats

| Threat | Description | Defense |
|--------|-------------|---------|
| Prompt Injection | Attacker controls LLM input | Input sanitization, guardrails |
| Data Leakage | Sensitive data in prompts | PII redaction, audit logs |
| Model Inversion | Extract training data | Differential privacy |
| Denial of Service | Excessive token usage | Rate limiting, cost caps |

## Practice

```python
practice/input-sanitizer.py    # Filter malicious prompts
practice/guardrails.py         # Guardrails implementation
practice/pii-redaction.py      # PII detection + redaction
practice/rate-limiter.py       # Token usage limits
```

## Guardrail Pattern

```python
from guardrails import Guard

guard = Guard()
validated = guard.validate(
    llm_output,
    criteria=[
        "No PII in output",
        "No harmful instructions",
        "Response is factual"
    ]
)
```
