"""
Day 9: APIs & FastAPI - COMPLETE CRASH COURSE
=============================================

APIs = Application Programming Interface
FastAPI = Modern Python framework for building APIs
This is how you build AI agents, backends, and web services
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional, List
import json

print("=" * 70)
print("PART 1: WHAT IS AN API?")
print("=" * 70)

# ─────────────────────────────────────────────────────────────
# 1.1 API CONCEPT
# ─────────────────────────────────────────────────────────────
print("""
An API is like a RESTAURANT WAITER:

  You (Client)          Waiter (API)           Kitchen (Server)
       |                    |                       |
       |-- "I want pizza" ->|                       |
       |                    |-- "Pizza order" ----->|
       |                    |                       |-- Cook pizza
       |                    |<-- "Here's pizza" ----|
       |<-- "Here's pizza" -|                       |

The waiter (API) is the MIDDLEMAN between you and the kitchen.
It takes your REQUEST and brings back a RESPONSE.

HTTP Methods:
  GET    = Read data (get user list)
  POST   = Create data (create new user)
  PUT    = Update data (update user)
  DELETE = Delete data (delete user)
""")

# ─────────────────────────────────────────────────────────────
# 1.2 HTTP STATUS CODES
# ─────────────────────────────────────────────────────────────
print("--- HTTP Status Codes ---")
status_codes = {
    200: "OK - Success",
    201: "Created - Resource created",
    400: "Bad Request - Invalid input",
    401: "Unauthorized - Need login",
    403: "Forbidden - No permission",
    404: "Not Found - Resource doesn't exist",
    500: "Server Error - Something broke",
}
for code, meaning in status_codes.items():
    print(f"  {code}: {meaning}")

print("\n" + "=" * 70)
print("PART 2: FastAPI BASICS")
print("=" * 70)

# ─────────────────────────────────────────────────────────────
# 2.1 FIRST FastAPI APP
# ─────────────────────────────────────────────────────────────
print("""
Creating your first FastAPI app:

  from fastapi import FastAPI

  app = FastAPI()

  @app.get("/")
  def root():
      return {"message": "Hello, World!"}

Run with: uvicorn filename:app --reload
Open browser: http://127.0.0.1:8000
""")

# ─────────────────────────────────────────────────────────────
# 2.2 PATH PARAMETERS
# ─────────────────────────────────────────────────────────────
print("--- Path Parameters ---")
print("""
@app.get("/users/{user_id}")
def get_user(user_id: int):
    return {"user_id": user_id}

URL: /users/42  ->  {"user_id": 42}
""")

# ─────────────────────────────────────────────────────────────
# 2.3 QUERY PARAMETERS
# ─────────────────────────────────────────────────────────────
print("--- Query Parameters ---")
print("""
@app.get("/search")
def search(q: str, limit: int = 10):
    return {"query": q, "limit": limit}

URL: /search?q=python&limit=5  ->  {"query": "python", "limit": 5}
""")

# ─────────────────────────────────────────────────────────────
# 2.4 REQUEST BODY (POST)
# ─────────────────────────────────────────────────────────────
print("--- Request Body (POST) ---")
print("""
from pydantic import BaseModel

class User(BaseModel):
    name: str
    age: int
    email: str

@app.post("/users")
def create_user(user: User):
    return {"message": f"Created {user.name}", "user": user}

Send JSON: {"name": "Raushan", "age": 25, "email": "r@test.com"}
""")

# ─────────────────────────────────────────────────────────────
# 2.5 Pydantic MODELS (Data Validation)
# ─────────────────────────────────────────────────────────────
print("--- Pydantic Models ---")
print("""
Pydantic automatically VALIDATES your data:

class User(BaseModel):
    name: str           # Must be string
    age: int            # Must be integer
    email: str          # Must be string
    is_active: bool = True  # Default value

If age = "twenty" -> ERROR! (can't convert to int)
This prevents bad data from entering your system.
""")

print("\n" + "=" * 70)
print("PART 3: COMPLETE FastAPI EXAMPLE")
print("=" * 70)

# ─────────────────────────────────────────────────────────────
# 3.1 FULL WORKING EXAMPLE
# ─────────────────────────────────────────────────────────────
print("""
# Save this as 'day9_api.py' and run: uvicorn day9_api:app --reload

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional, List

app = FastAPI(title="AI Agent API")

# Data models
class Message(BaseModel):
    sender: str
    content: str
    recipient: str

class AgentResponse(BaseModel):
    reply: str
    confidence: float

# In-memory database
messages_db: List[dict] = []

# Endpoints
@app.get("/")
def root():
    return {"message": "AI Agent API is running!"}

@app.post("/messages", response_model=AgentResponse)
def send_message(msg: Message):
    # AI agent processes the message
    reply = f"Agent received: '{msg.content}' from {msg.sender}"
    messages_db.append(msg.model_dump())
    return AgentResponse(reply=reply, confidence=0.95)

@app.get("/messages")
def get_messages():
    return {"messages": messages_db, "count": len(messages_db)}

@app.get("/messages/{message_id}")
def get_message(message_id: int):
    if message_id >= len(messages_db):
        raise HTTPException(status_code=404, detail="Message not found")
    return messages_db[message_id]

@app.delete("/messages/{message_id}")
def delete_message(message_id: int):
    if message_id >= len(messages_db):
        raise HTTPException(status_code=404, detail="Message not found")
    deleted = messages_db.pop(message_id)
    return {"deleted": deleted}
""")

print("\n" + "=" * 70)
print("PART 4: EXERCISES")
print("=" * 70)

# ─────────────────────────────────────────────────────────────
# EXERCISE 1: Create a Calculator API
# ─────────────────────────────────────────────────────────────
print("\n--- EXERCISE 1: Calculator API ---")

# Simulate FastAPI (for testing without server)
class CalculatorAPI:
    def __init__(self):
        self.history = []

    def add(self, a: float, b: float) -> dict:
        result = a + b
        self.history.append({"operation": "add", "a": a, "b": b, "result": result})
        return {"result": result, "operation": "add"}

    def subtract(self, a: float, b: float) -> dict:
        result = a - b
        self.history.append({"operation": "subtract", "a": a, "b": b, "result": result})
        return {"result": result, "operation": "subtract"}

    def multiply(self, a: float, b: float) -> dict:
        result = a * b
        self.history.append({"operation": "multiply", "a": a, "b": b, "result": result})
        return {"result": result, "operation": "multiply"}

    def divide(self, a: float, b: float) -> dict:
        if b == 0:
            return {"error": "Cannot divide by zero"}
        result = a / b
        self.history.append({"operation": "divide", "a": a, "b": b, "result": result})
        return {"result": result, "operation": "divide"}

    def get_history(self) -> list:
        return self.history

# Test it
calc = CalculatorAPI()
print(f"add(10, 5) = {calc.add(10, 5)}")
print(f"multiply(3, 4) = {calc.multiply(3, 4)}")
print(f"divide(10, 3) = {calc.divide(10, 3)}")
print(f"divide(10, 0) = {calc.divide(10, 0)}")
print(f"History: {calc.get_history()}")

# ─────────────────────────────────────────────────────────────
# EXERCISE 2: User Management API
# ─────────────────────────────────────────────────────────────
print("\n--- EXERCISE 2: User Management API ---")

class UserDB:
    def __init__(self):
        self.users = {}
        self.next_id = 1

    def create_user(self, name: str, email: str, age: int) -> dict:
        user = {
            "id": self.next_id,
            "name": name,
            "email": email,
            "age": age,
            "is_active": True
        }
        self.users[self.next_id] = user
        self.next_id += 1
        return user

    def get_user(self, user_id: int) -> dict:
        if user_id not in self.users:
            return {"error": "User not found"}
        return self.users[user_id]

    def get_all_users(self) -> list:
        return list(self.users.values())

    def update_user(self, user_id: int, **kwargs) -> dict:
        if user_id not in self.users:
            return {"error": "User not found"}
        for key, value in kwargs.items():
            if key in self.users[user_id]:
                self.users[user_id][key] = value
        return self.users[user_id]

    def delete_user(self, user_id: int) -> dict:
        if user_id not in self.users:
            return {"error": "User not found"}
        deleted = self.users.pop(user_id)
        return {"deleted": deleted}

# Test it
db = UserDB()
print(f"Create: {db.create_user('Raushan', 'r@test.com', 25)}")
print(f"Create: {db.create_user('Alice', 'a@test.com', 30)}")
print(f"Get all: {db.get_all_users()}")
print(f"Update: {db.update_user(1, age=26)}")
print(f"Delete: {db.delete_user(2)}")

# ─────────────────────────────────────────────────────────────
# EXERCISE 3: Build the AI Agent API structure
# ─────────────────────────────────────────────────────────────
print("\n--- EXERCISE 3: AI Agent API Structure ---")

class AIAgent:
    def __init__(self, name: str):
        self.name = name
        self.conversation_history = []

    def chat(self, user_message: str) -> dict:
        """Process user message and return response"""
        self.conversation_history.append({
            "role": "user",
            "content": user_message
        })

        # Simple rule-based response (later we'll add LLM)
        response = self._generate_response(user_message)

        self.conversation_history.append({
            "role": "assistant",
            "content": response
        })

        return {
            "reply": response,
            "agent": self.name,
            "turn": len(self.conversation_history) // 2
        }

    def _generate_response(self, message: str) -> str:
        """Generate response (placeholder for LLM)"""
        message_lower = message.lower()

        if "hello" in message_lower or "hi" in message_lower:
            return f"Hello! I'm {self.name}, your AI assistant."
        elif "how are you" in message_lower:
            return "I'm doing great! Thanks for asking."
        elif "bye" in message_lower:
            return "Goodbye! Have a great day!"
        elif "?" in message:
            return f"That's a great question. Let me think about '{message}'"
        else:
            return f"I received your message: '{message}'. How can I help?"

    def get_history(self) -> list:
        return self.conversation_history

# Test it
agent = AIAgent("PhoneBot")
print(f"\nAgent: {agent.name}")
print(f"Chat: {agent.chat('Hello!')}")
print(f"Chat: {agent.chat('How are you?')}")
print(f"Chat: {agent.chat('What is AI?')}")
print(f"Chat: {agent.chat('Bye!')}")
print(f"History: {agent.get_history()}")

print("\n" + "=" * 70)
print("DAY 9 COMPLETE! You now know APIs & FastAPI!")
print("=" * 70)
print("""
NEXT: Day 10 - HTTP & Requests (calling external APIs)
Then: Day 11 - LLMs (OpenAI API)
Then: Day 12 - Build your AI Agent!
""")
