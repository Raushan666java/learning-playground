# AI Agents

---

## Learning Objectives
- Understand what AI agents are
- Master tool calling and memory
- Learn agent architectures
- Practice with real examples

---

## 1. What is an AI Agent?

An AI agent is a system that can perceive, reason, and act.

```
Input → Agent → Tools → Output
```

---

## 2. Tool Calling Agent

```python
from langchain.agents import initialize_agent, Tool
from langchain.llms import OpenAI

# Define tools
def search_database(query):
    """Search the product database"""
    return f"Found products matching: {query}"

def calculate(expression):
    """Calculate mathematical expression"""
    try:
        return str(eval(expression))
    except:
        return "Error in calculation"

tools = [
    Tool(
        name="Database Search",
        func=search_database,
        description="Search the product database for items"
    ),
    Tool(
        name="Calculator",
        func=calculate,
        description="Calculate mathematical expressions"
    )
]

# Create agent
llm = OpenAI(temperature=0)
agent = initialize_agent(
    tools,
    llm,
    agent="zero-shot-react-description",
    verbose=True
)

# Run
result = agent.run("What products cost more than 1000?")
print(result)
```

---

## 3. LangGraph Agent

```python
from langgraph.graph import StateGraph, END
from typing import TypedDict, Annotated
import operator

# Define state
class AgentState(TypedDict):
    messages: Annotated[list, operator.add]
    next_action: str

# Define nodes
def researcher(state):
    """Research the topic"""
    return {"messages": ["Research complete"], "next_action": "writer"}

def writer(state):
    """Write content"""
    return {"messages": ["Content written"], "next_action": "reviewer"}

def reviewer(state):
    """Review content"""
    return {"messages": ["Review complete"], "next_action": "end"}

# Build graph
workflow = StateGraph(AgentState)

workflow.add_node("researcher", researcher)
workflow.add_node("writer", writer)
workflow.add_node("reviewer", reviewer)

workflow.set_entry_point("researcher")
workflow.add_edge("researcher", "writer")
workflow.add_edge("writer", "reviewer")
workflow.add_conditional_edges(
    "reviewer",
    lambda x: x["next_action"],
    {"end": END}
)

app = workflow.compile()

# Run
result = app.invoke({"messages": [], "next_action": ""})
print(result)
```

---

## 4. Memory

```python
from langchain.memory import ConversationBufferMemory
from langchain.chains import ConversationChain

memory = ConversationBufferMemory()
conversation = ConversationChain(
    llm=llm,
    memory=memory,
    verbose=True
)

# Chat
conversation.predict(input="Hi, my name is Raushan")
conversation.predict(input="What is my name?")
```

---

## 5. Human-in-the-Loop

```python
from langgraph.checkpoint.sqlite import SqliteSaver

memory = SqliteSaver.from_conn_string(":memory:")
app = workflow.compile(checkpointer=memory)

# Run with human approval
config = {"configurable": {"thread_id": "1"}}
result = app.invoke({"messages": [], "next_action": ""}, config)
```

---

## 6. Real-World Example

```python
from langchain.agents import initialize_agent, Tool
from langchain.llms import OpenAI
from langchain.memory import ConversationBufferMemory

class AIAssistant:
    def __init__(self, api_key: str):
        self.llm = OpenAI(api_key=api_key, temperature=0)
        self.memory = ConversationBufferMemory()
        
        tools = [
            Tool(
                name="Search",
                func=self.search,
                description="Search the web"
            ),
            Tool(
                name="Calculate",
                func=self.calculate,
                description="Calculate math expressions"
            )
        ]
        
        self.agent = initialize_agent(
            tools,
            self.llm,
            agent="zero-shot-react-description",
            memory=self.memory,
            verbose=True
        )
    
    def search(self, query):
        return f"Search results for: {query}"
    
    def calculate(self, expression):
        try:
            return str(eval(expression))
        except:
            return "Error"
    
    def chat(self, message):
        return self.agent.run(message)

# Usage
assistant = AIAssistant("your-api-key")
print(assistant.chat("What is 2 + 2?"))
print(assistant.chat("Search for Python tutorials"))
```

---

## 7. Exercises

### Exercise 1: Simple Agent
```python
# Create a simple agent with search tool
# Handle user queries

# Write your code here
```

### Exercise 2: Memory Agent
```python
# Create an agent with memory
# Remember previous conversations

# Write your code here
```

### Exercise 3: Multi-Tool Agent
```python
# Create an agent with multiple tools
# Search, calculate, summarize

# Write your code here
```

---

## 8. Interview Questions

### Q1: What is an AI agent?
**Answer:**
System that can perceive, reason, and act autonomously.

### Q2: What is the ReAct pattern?
**Answer:**
Reasoning + Acting pattern for agent decision making.

### Q3: What is the difference between LangChain and LangGraph?
**Answer:**
- LangChain: Chain-based workflows
- LangGraph: Graph-based workflows

### Q4: How do you handle agent errors?
**Answer:**
- Retry with different approach
- Use fallback tools
- Log and continue

### Q5: What is human-in-the-loop?
**Answer:**
Allowing human oversight in agent decisions.

---

## 9. Summary

| Component | Description |
|-----------|-------------|
| Agent | Autonomous system |
| Tools | Functions agent can use |
| Memory | Conversation history |
| LangGraph | Graph-based agent framework |
| Human-in-the-loop | Human oversight |

---

## Next: Interview Questions
We'll cover Python, ML, and AI interview questions.
