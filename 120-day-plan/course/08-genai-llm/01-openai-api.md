# GenAI/LLM OpenAI API

---

## Learning Objectives
- Understand what LLMs are
- Master OpenAI API usage
- Learn prompt engineering
- Practice with real examples

---

## 1. What is an LLM?

Large Language Model (LLM) is a type of AI trained on vast amounts of text data.

```python
from openai import OpenAI

client = OpenAI(api_key="your-api-key")
```

---

## 2. Basic Chat Completion

```python
from openai import OpenAI

client = OpenAI(api_key="your-api-key")

response = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "What is machine learning?"}
    ],
    temperature=0.7,
    max_tokens=500
)

print(response.choices[0].message.content)
```

---

## 3. Streaming

```python
from openai import OpenAI

client = OpenAI(api_key="your-api-key")

stream = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[{"role": "user", "content": "Explain Python"}],
    stream=True
)

for chunk in stream:
    if chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="")
```

---

## 4. Function Calling

```python
from openai import OpenAI

client = OpenAI(api_key="your-api-key")

tools = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Get weather for a location",
            "parameters": {
                "type": "object",
                "properties": {
                    "location": {"type": "string", "description": "City name"}
                },
                "required": ["location"]
            }
        }
    }
]

response = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[{"role": "user", "content": "Weather in Mumbai?"}],
    tools=tools,
    tool_choice="auto"
)
```

---

## 5. Prompt Engineering

### Zero-shot
```python
response = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[{"role": "user", "content": "Classify this text as positive or negative: 'I love this product'"}]
)
```

### Few-shot
```python
response = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[
        {"role": "user", "content": "Text: 'Great product' → Positive\nText: 'Bad quality' → Negative\nText: 'I love it' →"}
    ]
)
```

### Chain of Thought
```python
response = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[{"role": "user", "content": "Think step by step: What is 15 * 23?"}]
)
```

---

## 6. Embeddings

```python
from openai import OpenAI

client = OpenAI(api_key="your-api-key")

response = client.embeddings.create(
    model="text-embedding-ada-002",
    input="This is a sample text"
)

embedding = response.data[0].embedding
print(f"Embedding dimension: {len(embedding)}")
```

---

## 7. Real-World Example

```python
from openai import OpenAI
from typing import List, Dict

class AIAssistant:
    def __init__(self, api_key: str):
        self.client = OpenAI(api_key=api_key)
        self.conversation: List[Dict] = [
            {"role": "system", "content": "You are a helpful AI assistant."}
        ]
    
    def chat(self, message: str) -> str:
        self.conversation.append({"role": "user", "content": message})
        
        response = self.client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=self.conversation,
            temperature=0.7
        )
        
        assistant_message = response.choices[0].message.content
        self.conversation.append({"role": "assistant", "content": assistant_message})
        
        return assistant_message
    
    def analyze_sentiment(self, text: str) -> str:
        response = self.client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "Analyze sentiment. Reply with positive, negative, or neutral."},
                {"role": "user", "content": text}
            ],
            temperature=0
        )
        return response.choices[0].message.content

# Usage
assistant = AIAssistant("your-api-key")
print(assistant.chat("Hello!"))
print(assistant.analyze_sentiment("I love this product!"))
```

---

## 8. Exercises

### Exercise 1: Chatbot
```python
# Create a simple chatbot
# Handle user input and responses

# Write your code here
```

### Exercise 2: Text Analyzer
```python
# Create a text analyzer
# Analyze sentiment, count words, etc.

# Write your code here
```

### Exercise 3: Prompt Template
```python
# Create a prompt template system
# Allow dynamic content

# Write your code here
```

---

## 9. Interview Questions

### Q1: What is an LLM?
**Answer:**
Large Language Model trained on vast text data.

### Q2: What is temperature?
**Answer:**
Controls randomness. Lower = more focused, higher = more creative.

### Q3: What is streaming?
**Answer:**
Receiving response chunks instead of waiting for complete response.

### Q4: What is function calling?
**Answer:**
LLM can call predefined functions based on user input.

### Q5: What is prompt engineering?
**Answer:**
Designing effective prompts to get desired outputs.

---

## 10. Summary

| Component | Description |
|-----------|-------------|
| client | OpenAI API client |
| chat.completions.create | Generate chat response |
| messages | Conversation history |
| temperature | Randomness control |
| stream | Stream response |
| tools | Function calling |

---

## Next: RAG
We'll cover document ingestion, embeddings, and retrieval.
