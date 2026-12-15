# 11 — LLMs & Prompt Engineering (8 chapters)

## Key Techniques

| Technique | Example |
|-----------|---------|
| Zero-shot | `"Translate to French: Hello"` |
| Few-shot | `"Positive: Great movie\nNegative: Boring\nNeutral: Okay movie\nSentiment: `" |
| Chain-of-Thought | `"Let's think step by step..."` |
| Structured Output | `"Return JSON with fields: name, age"` |
| System Prompt | `"You are a helpful coding assistant"` |

## Practice

```python
practice/openai-chat.py     # OpenAI API calls
practice/anthropic-chat.py  # Claude API calls  
practice/prompt-patterns.py # All prompt patterns
practice/cost-tracker.py    # Track token usage/cost
```

## API Pattern

```python
from openai import OpenAI
client = OpenAI()
response = client.chat.completions.create(
    model="gpt-4o",
    messages=[{"role": "user", "content": "Hello"}]
)
print(response.choices[0].message.content)
```
