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

**Key components:**
- LLM (reasoning engine)
- Tools (actions agent can take)
- Memory (context/state)
- Planning (decide next step)

### Q2: What is the ReAct pattern?
**Answer:**
Reasoning + Acting pattern for agent decision making.

```
Thought: I need to find information
Action: Search web for "Python"
Observation: Found 100 results
Thought: I have the answer
Final Answer: Python is ...
```

### Q3: What is the difference between LangChain and LangGraph?
**Answer:**
- LangChain: Chain-based workflows (sequential)
- LangGraph: Graph-based workflows (branching, cycles, human-in-the-loop)

### Q4: How do you handle agent errors?
**Answer:**
- Retry with different approach
- Use fallback tools
- Log and continue
- Monitor and alert

### Q5: What is human-in-the-loop?
**Answer:**
Allowing human oversight in agent decisions.

**Types:**
- Approval: Human must approve before tool execution
- Review: Human reviews after execution
- Interrupt: Agent pauses when uncertain

### Q6: What are the different agent architectures?
**Answer:**
```
1. Zero-shot ReAct: Single shot decisions
2. Plan-and-Execute: Plan first, then execute
3. ReWOO: Reasoning without observation (plan in advance)
4. Multi-agent: Multiple agents collaborating
5. Reflection agents: Self-critique and improve
```

### Q7: What is the difference between agent and RAG?
**Answer:**
- RAG: Retrieval + generation (single step)
- Agent: Decide what to do (multi-step, uses tools)

### Q8: How do you implement tool calling?
**Answer:**
1. Define function with description
2. LLM decides which tool to use
3. Parse function call
4. Execute function
5. Return result to LLM

### Q9: What are the challenges with AI agents?
**Answer:**
- Hallucination
- Error propagation
- Cost (many LLM calls)
- Security (tool misuse)
- Lack of long-term memory

### Q10: What is prompt injection in agents?
**Answer:** Malicious instructions in user input that hijack the agent. Mitigate with input sanitization and tool permission controls.

### Q11: How to evaluate an agent?
**Answer:**
- Task completion rate
- Correctness of output
- Number of steps taken (efficiency)
- Cost per task
- Failure modes analysis

### Q12: What is the difference between tools and functions?
**Answer:** In agent context, "tool" is an officially registered callable with metadata (description) that the agent can use; "function" is just a Python callable. Tools are agent-facing, functions are code-facing.

### Q13: How to handle multi-turn agents?
**Answer:**
1. Conversation memory (buffer)
2. State management (LangGraph)
3. Thread/checkpoint persistence
4. Message history truncation

### Q14: What is agentic RAG?
**Answer:** RAG where the agent decides when and what to retrieve. Can do multiple retrievals, different queries, decide whether to stop.

### Q15: How to detect and prevent hallucination in agents?
**Answer:**
- Ground answers in retrieved context
- Add confidence thresholds
- Fact-check outputs
- Use reflection/self-verification
- Fine-tune on trusted data

---

## 9. Advanced Agent Patterns

### 1. Reflection Agent
```python
from langchain.chat_models import ChatOpenAI

class ReflectionAgent:
    def __init__(self, llm):
        self.llm = llm
    
    def generate(self, task):
        # Initial generation
        answer = self.llm.invoke(f"Answer: {task}")
        
        # Critique
        critique = self.llm.invoke(
            f"Critique this answer: {answer.content}"
        )
        
        # Improve based on critique
        improved = self.llm.invoke(
            f"Improve: {task}\nOriginal: {answer.content}\nCritique: {critique.content}"
        )
        
        return improved.content

agent = ReflectionAgent(ChatOpenAI())
result = agent.generate("Explain RAG in simple terms")
```

### 2. Multi-Agent System
```python
from langchain.agents import AgentExecutor, create_openai_tools_agent

class MultiAgentSystem:
    def __init__(self):
        self.researcher = self.create_agent("You are a researcher")
        self.writer = self.create_agent("You are a tech writer")
        self.critic = self.create_agent("You are a strict reviewer")
    
    def create_agent(self, system_prompt):
        return AgentExecutor.from_agent_and_tools(
            agent=create_openai_tools_agent(self.llm, self.tools),
            tools=self.tools,
            verbose=True
        )
    
    def run(self, topic):
        research = self.researcher.invoke({"input": f"Research: {topic}"})
        draft = self.writer.invoke({"input": f"Write about: {research['output']}"})
        review = self.critic.invoke({"input": f"Review: {draft['output']}"})
        return {"research": research, "draft": draft, "review": review}
```

### 3. Plan-and-Execute Agent
```python
class PlanExecuteAgent:
    def __init__(self, planner, executor):
        self.planner = planner
        self.executor = executor
    
    def run(self, task):
        # 1. Plan
        plan = self.planner.invoke(f"Create a plan for: {task}")
        
        # 2. Execute each step
        results = []
        for step in plan.steps:
            result = self.executor.invoke(f"Execute step: {step}")
            results.append(result)
        
        # 3. Synthesize
        final = self.planner.invoke(
            f"Combine these results: {results}\nTask: {task}"
        )
        return final
```

---

## 10. Cheat Sheet

```python
# Minimal agent setup
from langchain.agents import initialize_agent, Tool
from langchain.llms import OpenAI

# 1. Define tools
tools = [
    Tool(
        name="Search",
        func=lambda q: f"Results for {q}",
        description="Search for information"
    )
]

# 2. Create agent
agent = initialize_agent(
    tools,
    OpenAI(temperature=0),
    agent="zero-shot-react-description"
)

# 3. Run
result = agent.run("Your query")
```

---

## 11. Summary

| Component | Description |
|-----------|-------------|
| Agent | Autonomous system |
| Tools | Functions agent can use |
| Memory | Conversation history |
| LangGraph | Graph-based agent framework |
| Human-in-the-loop | Human oversight |
| ReAct | Reasoning + Acting |
| Multi-agent | Multiple agents collaborating |
| Reflection | Self-critique and improve |

---

## Next: Interview Questions
We'll cover Python, ML, and AI interview questions.
