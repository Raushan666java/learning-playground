"""
Day 11: LLMs & OpenAI API - COMPLETE CRASH COURSE
==================================================

LLM = Large Language Model (ChatGPT, Claude, Gemini)
OpenAI API = How you add AI brain to your applications
Prompt Engineering = How you talk to AI for best results
"""

import json
from typing import List, Dict

print("=" * 70)
print("PART 1: WHAT IS AN LLM?")
print("=" * 70)

print("""
LLM = Large Language Model

It's a neural network trained on massive text data.
It predicts the NEXT WORD given previous words.

"Hello, how are" -> model -> "you?"
"The capital of France is" -> model -> "Paris"

Popular LLMs:
  - GPT-4 (OpenAI) - Best general intelligence
  - GPT-3.5 (OpenAI) - Fast, cheap
  - Claude (Anthropic) - Great for coding
  - Gemini (Google) - Multimodal
  - Llama (Meta) - Open source
  - Mistral - Open source, fast
""")

print("=" * 70)
print("PART 2: OpenAI API STRUCTURE")
print("=" * 70)

print("""
API Endpoint: https://api.openai.com/v1/chat/completions

Request Body:
{
    "model": "gpt-3.5-turbo",
    "messages": [
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "What is AI?"}
    ],
    "temperature": 0.7
}

Response:
{
    "choices": [
        {
            "message": {
                "role": "assistant",
                "content": "AI stands for Artificial Intelligence..."
            }
        }
    ]
}
""")

print("=" * 70)
print("PART 3: MESSAGE ROLES")
print("=" * 70)

print("""
Three roles in messages:

1. SYSTEM = Sets the AI's personality/instructions
   {"role": "system", "content": "You are a helpful math tutor."}

2. USER = What the human says
   {"role": "user", "content": "What is 2+2?"}

3. ASSISTANT = What the AI responds
   {"role": "assistant", "content": "2+2 = 4"}

The conversation is built like this:
  [system, user, assistant, user, assistant, ...]
""")

print("=" * 70)
print("PART 4: PROMPT ENGINEERING")
print("=" * 70)

# ─────────────────────────────────────────────────────────────
# 4.1 BASIC PROMPT PATTERNS
# ─────────────────────────────────────────────────────────────
print("\n--- 4.1 Basic Prompt Patterns ---")

prompt_patterns = {
    "Zero-shot": "Classify this text as positive or negative: 'I love this product'",
    "Few-shot": """Classify texts as positive or negative.

Text: 'I love this' -> Positive
Text: 'This is terrible' -> Negative
Text: 'I love this product' ->""",
    "Chain-of-thought": "Solve this step by step: If I have 5 apples and give 2 to my friend, how many do I have left?",
    "Role-playing": "You are a senior Python developer. Review this code and suggest improvements.",
    "Structured output": "List 3 Python libraries for web scraping. Format as JSON array.",
}

for name, example in prompt_patterns.items():
    print(f"\n  {name}:")
    print(f"  {example[:80]}...")

# ─────────────────────────────────────────────────────────────
# 4.2 PROMPT TECHNIQUES
# ─────────────────────────────────────────────────────────────
print("\n\n--- 4.2 Advanced Prompt Techniques ---")

techniques = {
    "Be specific": "Bad: 'Tell me about Python'\nGood: 'Explain Python list comprehension with 3 examples'",
    "Set constraints": "Bad: 'Write a function'\nGood: 'Write a Python function that takes a list of integers and returns the top 3 largest values. Use only built-in functions.'",
    "Ask for format": "Bad: 'Explain APIs'\nGood: 'Explain APIs in 3 bullet points, each with a real-world example'",
    "Use delimiters": "Bad: 'Summarize this text'\nGood: 'Summarize the following text in 2 sentences: ---TEXT START--- ...TEXT END---'",
    "Chain prompts": "Step 1: 'List 5 Python web frameworks'\nStep 2: 'Compare these 5 frameworks'\nStep 3: 'Which one is best for a beginner?'",
}

for name, example in techniques.items():
    print(f"\n  {name}:")
    print(f"  {example[:100]}...")

print("\n" + "=" * 70)
print("PART 5: COMPLETE OpenAI CLIENT")
print("=" * 70)

# ─────────────────────────────────────────────────────────────
# 5.1 FULL OpenAI CLIENT CLASS
# ─────────────────────────────────────────────────────────────

class OpenAIClient:
    """Complete OpenAI API client"""

    def __init__(self, api_key: str, model: str = "gpt-3.5-turbo"):
        self.api_key = api_key
        self.model = model
        self.base_url = "https://api.openai.com/v1"
        self.conversation_history: List[Dict[str, str]] = []
        self.system_prompt = "You are a helpful AI assistant."

    def set_system_prompt(self, prompt: str):
        """Set the system prompt"""
        self.system_prompt = prompt

    def chat(self, user_message: str, temperature: float = 0.7) -> str:
        """Send a message and get a response"""
        import requests

        # Add user message to history
        self.conversation_history.append({
            "role": "user",
            "content": user_message
        })

        # Build messages array
        messages = [
            {"role": "system", "content": self.system_prompt}
        ] + self.conversation_history

        # API call
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

        data = {
            "model": self.model,
            "messages": messages,
            "temperature": temperature
        }

        try:
            response = requests.post(
                f"{self.base_url}/chat/completions",
                headers=headers,
                json=data,
                timeout=30
            )
            response.raise_for_status()

            result = response.json()
            assistant_message = result["choices"][0]["message"]["content"]

            # Add assistant response to history
            self.conversation_history.append({
                "role": "assistant",
                "content": assistant_message
            })

            return assistant_message

        except Exception as e:
            return f"Error: {e}"

    def clear_history(self):
        """Clear conversation history"""
        self.conversation_history = []

    def get_history(self) -> List[Dict]:
        """Get conversation history"""
        return self.conversation_history

    def simple_prompt(self, prompt: str, system: str = None) -> str:
        """One-off prompt without conversation history"""
        import requests

        messages = []
        if system:
            messages.append({"role": "system", "content": system})
        messages.append({"role": "user", "content": prompt})

        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

        data = {
            "model": self.model,
            "messages": messages,
            "temperature": 0.7
        }

        try:
            response = requests.post(
                f"{self.base_url}/chat/completions",
                headers=headers,
                json=data,
                timeout=30
            )
            response.raise_for_status()
            return response.json()["choices"][0]["message"]["content"]
        except Exception as e:
            return f"Error: {e}"

print("OpenAIClient class created!")
print("Methods: chat(), simple_prompt(), set_system_prompt(), clear_history()")

print("\n" + "=" * 70)
print("PART 6: EXERCISES")
print("=" * 70)

# ─────────────────────────────────────────────────────────────
# EXERCISE 1: Build different AI personas
# ─────────────────────────────────────────────────────────────
print("\n--- EXERCISE 1: AI Personas ---")

class AIPersona:
    def __init__(self, name: str, personality: str, expertise: str):
        self.name = name
        self.personality = personality
        self.expertise = expertise
        self.system_prompt = f"""You are {name}, an AI with these traits:
Personality: {personality}
Expertise: {expertise}
Respond in character."""

    def get_system_prompt(self) -> str:
        return self.system_prompt

# Create personas
tutor = AIPersona(
    name="Prof. Python",
    personality="Patient, encouraging, explains things step by step",
    expertise="Python programming, data structures, algorithms"
)

coder = AIPersona(
    name="CodeBot",
    personality="Direct, technical, gives code examples",
    expertise="Python, FastAPI, databases, deployment"
)

interviewer = AIPersona(
    name="Interview Master",
    personality="Professional, asks follow-up questions",
    expertise="Technical interviews, system design, coding challenges"
)

print(f"Tutor: {tutor.get_system_prompt()[:80]}...")
print(f"Coder: {coder.get_system_prompt()[:80]}...")
print(f"Interviewer: {interviewer.get_system_prompt()[:80]}...")

# ─────────────────────────────────────────────────────────────
# EXERCISE 2: Prompt templates
# ─────────────────────────────────────────────────────────────
print("\n--- EXERCISE 2: Prompt Templates ---")

class PromptTemplate:
    def __init__(self, template: str):
        self.template = template

    def format(self, **kwargs) -> str:
        return self.template.format(**kwargs)

# Templates for different tasks
explain_code = PromptTemplate(
    """Explain this {language} code step by step:
```{language}
{code}
```
Include:
1. What the code does
2. Key concepts used
3. Line-by-line explanation"""
)

review_code = PromptTemplate(
    """Review this {language} code for:
- Bugs
- Performance issues
- Best practices violations
Code:
```{language}
{code}
```
Provide specific improvements."""
)

debug_code = PromptTemplate(
    """This code has an error:
```{language}
{code}
```
Error: {error}
Help me fix it. Provide the corrected code."""
)

# Test templates
print(explain_code.format(language="python", code="print('hello')"))
print()
print(debug_code.format(
    language="python",
    code="def add(a, b): return a + b\nprint(add(1, '2'))",
    error="TypeError: unsupported operand type(s) for +: 'int' and 'str'"
))

# ─────────────────────────────────────────────────────────────
# EXERCISE 3: Conversation manager
# ─────────────────────────────────────────────────────────────
print("\n--- EXERCISE 3: Conversation Manager ---")

class ConversationManager:
    """Manages multi-turn conversations with context"""

    def __init__(self, system_prompt: str = "You are a helpful assistant."):
        self.system_prompt = system_prompt
        self.history = []
        self.context = {}

    def add_message(self, role: str, content: str):
        """Add a message to history"""
        self.history.append({"role": role, "content": content})

    def set_context(self, key: str, value: str):
        """Set context variables"""
        self.context[key] = value

    def build_messages(self) -> list:
        """Build messages array for API call"""
        messages = [{"role": "system", "content": self.system_prompt}]

        # Add context to system prompt if any
        if self.context:
            context_str = "\n".join([f"{k}: {v}" for k, v in self.context.items()])
            messages[0]["content"] += f"\n\nContext:\n{context_str}"

        messages.extend(self.history)
        return messages

    def get_prompt_for_api(self) -> list:
        """Get formatted messages for OpenAI API"""
        return self.build_messages()

# Test it
manager = ConversationManager("You are a helpful Python tutor.")
manager.set_context("student_level", "beginner")
manager.set_context("current_topic", "decorators")
manager.add_message("user", "What is a decorator?")

print(f"System prompt: {manager.system_prompt[:50]}...")
print(f"Context: {manager.context}")
print(f"History: {len(manager.history)} messages")
print(f"Messages for API: {len(manager.build_messages())} total")

print("\n" + "=" * 70)
print("DAY 11 COMPLETE! You now know LLMs & OpenAI API!")
print("=" * 70)
print("""
NEXT: Day 12 - Build your AI Agent!
""")
