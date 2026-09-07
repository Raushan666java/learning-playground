# Interview Questions

---

## Python Questions

### Q1: What are mutable and immutable types?
**Answer:**
- **Mutable:** Can be changed after creation (list, dict, set)
- **Immutable:** Cannot be changed after creation (str, int, float, tuple, bool)

```python
# Mutable example
lst = [1, 2, 3]
lst[0] = 10  # ✅ Works

# Immutable example
s = "hello"
# s[0] = "H"  # ❌ TypeError
```

### Q2: What is the difference between `is` and `==`?
**Answer:**
- `==` checks if values are equal
- `is` checks if they are the same object in memory

```python
a = [1, 2, 3]
b = [1, 2, 3]
c = a

print(a == b)  # True (same value)
print(a is b)  # False (different objects)
print(a is c)  # True (same object)
```

### Q3: What are Python's built-in data types?
**Answer:**
- **Numeric:** int, float, complex
- **Sequence:** str, list, tuple, range
- **Mapping:** dict
- **Set:** set, frozenset
- **Boolean:** bool
- **Binary:** bytes, bytearray, memoryview
- **None:** NoneType

### Q4: What is the difference between a list and a tuple?
**Answer:**
- Lists are mutable, tuples are immutable
- Lists use [], tuples use ()
- Lists are slower, tuples are faster
- Tuples can be dictionary keys

### Q5: What is the difference between `*args` and `**kwargs`?
**Answer:**
- `*args`: Variable positional arguments (tuple)
- `**kwargs`: Variable keyword arguments (dict)

```python
def func(*args, **kwargs):
    print(args)   # (1, 2, 3)
    print(kwargs)  # {'a': 1, 'b': 2}

func(1, 2, 3, a=1, b=2)
```

---

## Machine Learning Questions

### Q1: What is the difference between regression and classification?
**Answer:**
- Regression: Predict continuous values
- Classification: Predict discrete categories

### Q2: What is overfitting?
**Answer:**
Model performs well on training data but poorly on test data.

### Q3: What is the bias-variance tradeoff?
**Answer:**
- High bias: Underfitting
- High variance: Overfitting
- Goal: Balance both

### Q4: What is cross-validation?
**Answer:**
Training and evaluating model on multiple splits of data.

### Q5: What is the difference between Random Forest and XGBoost?
**Answer:**
- Random Forest: Parallel, robust
- XGBoost: Sequential, often more accurate

---

## Deep Learning Questions

### Q1: What is a neural network?
**Answer:**
Computational model inspired by biological neural networks.

### Q2: What is backpropagation?
**Answer:**
Algorithm for computing gradients in neural networks.

### Q3: What is the difference between ReLU and Sigmoid?
**Answer:**
- `ReLU`: f(x) = max(0, x)
- `Sigmoid`: f(x) = 1 / (1 + e^(-x))

### Q4: What is dropout?
**Answer:**
Regularization technique that randomly sets neurons to zero during training.

### Q5: What is the vanishing gradient problem?
**Answer:**
Gradients become very small in deep networks, making training difficult.

---

## GenAI/LLM Questions

### Q1: What is an LLM?
**Answer:**
Large Language Model trained on vast text data.

### Q2: What is temperature?
**Answer:**
Controls randomness. Lower = more focused, higher = more creative.

### Q3: What is prompt engineering?
**Answer:**
Designing effective prompts to get desired outputs.

### Q4: What is RAG?
**Answer:**
Retrieval-Augmented Generation combines retrieval with generation.

### Q5: What is function calling?
**Answer:**
LLM can call predefined functions based on user input.

---

## System Design Questions

### Q1: How would you design a chatbot?
**Answer:**
- Frontend: Web/mobile interface
- Backend: API server
- LLM: OpenAI/Claude
- Memory: Redis/PostgreSQL
- Vector DB: Pinecone/Chroma

### Q2: How would you design a RAG system?
**Answer:**
- Document ingestion
- Text chunking
- Embeddings generation
- Vector storage
- Retrieval
- Generation

### Q3: How would you design an AI agent?
**Answer:**
- Agent loop
- Tool definitions
- Memory system
- Error handling
- Human oversight

---

## Behavioral Questions

### Q1: Tell me about yourself
**Answer:**
- Background
- Experience
- Skills
- Goals

### Q2: Why AI/ML?
**Answer:**
- Passion for technology
- Problem-solving
- Impact potential
- Career growth

### Q3: Tell me about a challenging project
**Answer:**
- Problem
- Approach
- Solution
- Results

---

## Summary

| Category | Topics |
|----------|--------|
| Python | Types, Functions, OOP, Exceptions |
| ML | Regression, Classification, Evaluation |
| Deep Learning | Neural Networks, Backpropagation |
| GenAI | LLMs, RAG, Agents |
| System Design | Architecture, Scalability |
| Behavioral | Experience, Goals |
