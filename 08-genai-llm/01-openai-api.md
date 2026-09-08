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

**Key characteristics:**
- Transformer architecture (self-attention)
- Trained on trillions of tokens
- Predicts next token in sequence
- Can reason, generate, summarize

### Q2: What is temperature?
**Answer:**
Controls randomness. Lower = more focused, higher = more creative.

```
Temperature  Behavior
─────────────────────────────
0.0          Deterministic, focused
0.3          Slightly varied, consistent
0.7          Balanced
1.0          Creative, varied
>1.0         Highly random (risk of nonsense)
```

### Q3: What is streaming?
**Answer:**
Receiving response chunks instead of waiting for complete response.

**Benefits:**
- Better user experience (shows tokens as generated)
- Lower perceived latency
- Can stop generation early
- Memory efficient for long responses

### Q4: What is function calling?
**Answer:**
LLM can call predefined functions based on user input.

**Process:**
1. Define functions with name, description, parameters
2. LLM decides which function to call
3. Parse function call arguments
4. Execute function
5. Return result to LLM

### Q5: What is prompt engineering?
**Answer:**
Designing effective prompts to get desired outputs.

**Techniques:**
```
1. Zero-shot: No examples
2. Few-shot: Provide examples
3. Chain of Thought: "Think step by step"
4. System prompting: Set role/behavior
5. Structured output: Request JSON
```

### Q6: What is the difference between system, user, and assistant messages?
**Answer:**
- **System:** Sets the AI's behavior/role (highest priority)
- **User:** Human input/instructions
- **Assistant:** AI's responses (used for context in multi-turn)

```python
messages = [
    {"role": "system", "content": "You are a strict financial advisor"},
    {"role": "user", "content": "Should I invest in crypto?"},
    {"role": "assistant", "content": "Based on my guidance..."},
    {"role": "user", "content": "What about stocks?"}
]
```

### Q7: What is max_tokens and how does it affect output?
**Answer:** Maximum number of tokens the model can generate. Limits response length.

```python
response = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[{"role": "user", "content": "Long essay please"}],
    max_tokens=500  # Truncates if exceeds
)
```

### Q8: What is tokenization?
**Answer:** Converting text into tokens (sub-words). OpenAI counts tokens for billing.

```python
import tiktoken

enc = tiktoken.encoding_for_model("gpt-3.5-turbo")
tokens = enc.encode("Hello, world!")
print(f"Tokens: {len(tokens)}")  # 4
```

### Q9: What is top_p (nucleus sampling)?
**Answer:** Alternative to temperature. Considers only the most probable tokens cumulatively exceeding top_p.

### Q10: What is frequency_penalty and presence_penalty?
**Answer:**
- `frequency_penalty`: Penalizes tokens that appear frequently (reduces repetition)
- `presence_penalty`: Penalizes tokens that have already appeared (encourages new topics)

### Q11: How to handle API errors and rate limits?
**Answer:**
```python
import time
from openai import RateLimitError, APIError

def call_with_retry(client, **kwargs):
    max_retries = 5
    for attempt in range(max_retries):
        try:
            return client.chat.completions.create(**kwargs)
        except RateLimitError:
            wait = 2 ** attempt  # Exponential backoff
            print(f"Rate limit. Waiting {wait}s")
            time.sleep(wait)
        except APIError as e:
            print(f"API error: {e}")
            time.sleep(2)
    raise Exception("Max retries exceeded")
```

### Q12: What is the difference between chat completions and completions?
**Answer:**
- `chat.completions`: Uses message format (system/user/assistant), recommended
- `completions`: Single text prompt, older approach

### Q13: What is JSON mode / structured output?
**Answer:** Instruct model to return valid JSON for structured data.

```python
response = client.chat.completions.create(
    model="gpt-3.5-turbo",
    response_format={"type": "json_object"},
    messages=[
        {"role": "user", "content": 
         "Return JSON: {\"name\": ..., \"age\": ...} for a user"}
    ]
)
```

### Q14: What is the difference between gpt-3.5-turbo and gpt-4?
**Answer:**
- gpt-4: More capable, better reasoning, more expensive
- gpt-3.5-turbo: Faster, cheaper, good for simple tasks

### Q15: How to handle context window limits?
**Answer:**
- Truncate/summarize long conversations
- Use sliding window for recent messages
- Implement RAG for large documents
- Use token counting to monitor usage

---

## 10. Advanced Examples

### Multi-Turn Conversation with Context Management
```python
class ConversationManager:
    def __init__(self, api_key, max_history=10):
        self.client = OpenAI(api_key=api_key)
        self.max_history = max_history
        self.messages = [
            {"role": "system", "content": "You are a helpful assistant."}
        ]
    
    def add_message(self, role, content):
        self.messages.append({"role": role, "content": content})
        # Trim old messages
        if len(self.messages) > self.max_history:
            self.messages = [self.messages[0]] + self.messages[-(self.max_history-1):]
    
    def chat(self, user_input):
        self.add_message("user", user_input)
        response = self.client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=self.messages
        )
        reply = response.choices[0].message.content
        self.add_message("assistant", reply)
        return reply
```

### JSON Extraction
```python
import json

def extract_data(text):
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        response_format={"type": "json_object"},
        messages=[
            {"role": "system", "content": "Extract entities as JSON."},
            {"role": "user", "content": f"Extract from: {text}"}
        ]
    )
    return json.loads(response.choices[0].message.content)

# Example
data = extract_data("John, 30, lives in New York, works at Google.")
print(data)  # {"name": "John", "age": 30, "location": "New York", "company": "Google"}
```

---

## 11. Cheat Sheet

```python
# Basic chat
response = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[{"role": "user", "content": "Hello"}],
    temperature=0.7,
    max_tokens=500
)
print(response.choices[0].message.content)

# Streaming
stream = client.chat.completions.create(model="gpt-3.5-turbo", messages=m, stream=True)
for chunk in stream:
    if chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="")

# Function calling
tools = [{"type": "function", "function": {"name": "fn", "description": "...", "parameters": {...}}}]
response = client.chat.completions.create(model="gpt-3.5-turbo", messages=m, tools=tools)

# Embeddings
embedding = client.embeddings.create(model="text-embedding-ada-002", input=text).data[0].embedding

# JSON mode
response = client.chat.completions.create(
    model="gpt-3.5-turbo",
    response_format={"type": "json_object"},
    messages=m
)
```

---

## 12. Summary

| Component | Description |
|-----------|-------------|
| client | OpenAI API client |
| chat.completions.create | Generate chat response |
| messages | Conversation history |
| temperature | Randomness control |
| stream | Stream response |
| tools | Function calling |
| max_tokens | Response length limit |
| response_format | JSON mode |
| embeddings | Vector representations |

---

## Next: RAG
We'll cover document ingestion, embeddings, and retrieval.
