"""
Day 10: HTTP & REST - Calling External APIs
===========================================

requests = Python library for making HTTP calls
This is how you talk to OpenAI, ChatGPT, weather APIs, etc.
"""

import requests
import json
from typing import Optional

print("=" * 70)
print("PART 1: requests BASICS")
print("=" * 70)

# ─────────────────────────────────────────────────────────────
# 1.1 GET REQUEST
# ─────────────────────────────────────────────────────────────
print("\n--- 1.1 GET Request ---")
print("""
# Simple GET request
response = requests.get("https://api.github.com/users/octocat")

# Response object has:
response.status_code    # 200, 404, 500, etc.
response.text           # Response as string
response.json()         # Response as Python dict
response.headers        # Response headers
response.ok             # True if status_code < 400
""")

# Real example (works without API key)
try:
    response = requests.get("https://httpbin.org/get", timeout=5)
    print(f"Status: {response.status_code}")
    print(f"URL: {response.json()['url']}")
except Exception as e:
    print(f"Connection test: {e}")

# ─────────────────────────────────────────────────────────────
# 1.2 POST REQUEST
# ─────────────────────────────────────────────────────────────
print("\n--- 1.2 POST Request ---")
print("""
# POST with JSON body
data = {"name": "Raushan", "age": 25}
response = requests.post(
    "https://httpbin.org/post",
    json=data,           # Automatically sets Content-Type
    headers={"Authorization": "Bearer YOUR_API_KEY"}
)
print(response.json())
""")

# Real example
try:
    data = {"name": "Raushan", "age": 25}
    response = requests.post("https://httpbin.org/post", json=data, timeout=5)
    print(f"Status: {response.status_code}")
    print(f"Sent data: {response.json()['json']}")
except Exception as e:
    print(f"POST test: {e}")

# ─────────────────────────────────────────────────────────────
# 1.3 HEADERS & AUTHENTICATION
# ─────────────────────────────────────────────────────────────
print("\n--- 1.3 Headers & Authentication ---")
print("""
# Custom headers
headers = {
    "Authorization": "Bearer YOUR_API_KEY",
    "Content-Type": "application/json",
    "X-Custom-Header": "value"
}
response = requests.get(url, headers=headers)

# API Key authentication (common pattern)
headers = {"Authorization": f"Bearer {api_key}"}

# Basic Auth
response = requests.get(url, auth=("username", "password"))
""")

# ─────────────────────────────────────────────────────────────
# 1.4 ERROR HANDLING
# ─────────────────────────────────────────────────────────────
print("\n--- 1.4 Error Handling ---")
print("""
response = requests.get(url)

# Check status code
if response.status_code == 200:
    data = response.json()
elif response.status_code == 401:
    print("Invalid API key")
elif response.status_code == 429:
    print("Rate limited - try again later")
elif response.status_code >= 500:
    print("Server error")

# Or use raise_for_status()
try:
    response.raise_for_status()  # Raises exception for 4xx/5xx
    data = response.json()
except requests.exceptions.HTTPError as e:
    print(f"HTTP Error: {e}")
except requests.exceptions.ConnectionError:
    print("Connection failed")
except requests.exceptions.Timeout:
    print("Request timed out")
except requests.exceptions.RequestException as e:
    print(f"Request failed: {e}")
""")

print("\n" + "=" * 70)
print("PART 2: WORKING EXAMPLES")
print("=" * 70)

# ─────────────────────────────────────────────────────────────
# 2.1 PRACTICAL API CLIENT
# ─────────────────────────────────────────────────────────────
print("\n--- 2.1 Weather API Client (pattern) ---")

class WeatherAPI:
    """Template for calling any REST API"""

    def __init__(self, api_key: str):
        self.api_key = api_key
        self.base_url = "https://api.openweathermap.org/data/2.5"

    def get_weather(self, city: str) -> dict:
        """Get weather for a city"""
        url = f"{self.base_url}/weather"
        params = {
            "q": city,
            "appid": self.api_key,
            "units": "metric"
        }

        try:
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.HTTPError as e:
            return {"error": f"HTTP Error: {e}"}
        except requests.exceptions.ConnectionError:
            return {"error": "Connection failed"}
        except requests.exceptions.Timeout:
            return {"error": "Request timed out"}

# Demo (without real API key)
print("WeatherAPI class created (needs real API key to work)")

# ─────────────────────────────────────────────────────────────
# 2.2 GENERIC API CLIENT
# ─────────────────────────────────────────────────────────────
print("\n--- 2.2 Generic API Client ---")

class APIClient:
    """Reusable API client for any REST API"""

    def __init__(self, base_url: str, api_key: Optional[str] = None):
        self.base_url = base_url.rstrip("/")
        self.session = requests.Session()

        if api_key:
            self.session.headers.update({
                "Authorization": f"Bearer {api_key}"
            })

        self.session.headers.update({
            "Content-Type": "application/json",
            "Accept": "application/json"
        })

    def get(self, endpoint: str, params: dict = None) -> dict:
        """Make GET request"""
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        try:
            response = self.session.get(url, params=params, timeout=10)
            response.raise_for_status()
            return {"success": True, "data": response.json()}
        except Exception as e:
            return {"success": False, "error": str(e)}

    def post(self, endpoint: str, data: dict = None) -> dict:
        """Make POST request"""
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        try:
            response = self.session.post(url, json=data, timeout=10)
            response.raise_for_status()
            return {"success": True, "data": response.json()}
        except Exception as e:
            return {"success": False, "error": str(e)}

# Demo
client = APIClient("https://httpbin.org")
result = client.get("/get")
print(f"GET /get: success={result['success']}")
result = client.post("/post", {"message": "Hello!"})
print(f"POST /post: success={result['success']}")

print("\n" + "=" * 70)
print("PART 3: CALLING OPENAI API (Preview)")
print("=" * 70)

# ─────────────────────────────────────────────────────────────
# 3.1 OPENAI API STRUCTURE
# ─────────────────────────────────────────────────────────────
print("""
# This is how you call ChatGPT/OpenAI:

import requests

def chat_with_gpt(prompt: str, api_key: str) -> str:
    url = "https://api.openai.com/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }

    data = {
        "model": "gpt-3.5-turbo",
        "messages": [
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": prompt}
        ],
        "temperature": 0.7
    }

    response = requests.post(url, headers=headers, json=data)
    response.raise_for_status()

    result = response.json()
    return result["choices"][0]["message"]["content"]

# Usage
api_key = "your-openai-api-key"
reply = chat_with_gpt("What is AI?", api_key)
print(reply)
""")

print("\n" + "=" * 70)
print("PART 4: EXERCISES")
print("=" * 70)

# ─────────────────────────────────────────────────────────────
# EXERCISE 1: Build a joke API client
# ─────────────────────────────────────────────────────────────
print("\n--- EXERCISE 1: Joke API Client ---")

class JokeAPI:
    def __init__(self):
        self.base_url = "https://official-joke-api.appspot.com"

    def get_random_joke(self) -> dict:
        """Get a random joke"""
        try:
            response = requests.get(
                f"{self.base_url}/random_joke",
                timeout=5
            )
            response.raise_for_status()
            return response.json()
        except Exception as e:
            return {"error": str(e)}

    def get_jokes_by_type(self, joke_type: str) -> list:
        """Get jokes by type (general, programming, etc.)"""
        try:
            response = requests.get(
                f"{self.base_url}/jokes/{joke_type}",
                timeout=5
            )
            response.raise_for_status()
            return response.json()
        except Exception as e:
            return [{"error": str(e)}]

# Test
joke_api = JokeAPI()
joke = joke_api.get_random_joke()
if "error" not in joke:
    print(f"Setup: {joke.get('setup')}")
    print(f"Punchline: {joke.get('punchline')}")
else:
    print(f"Joke API: {joke['error']}")

# ─────────────────────────────────────────────────────────────
# EXERCISE 2: Build a JSONPlaceholder client
# ─────────────────────────────────────────────────────────────
print("\n--- EXERCISE 2: JSONPlaceholder Client ---")

class JSONPlaceholderClient:
    def __init__(self):
        self.base_url = "https://jsonplaceholder.typicode.com"

    def get_posts(self) -> list:
        response = requests.get(f"{self.base_url}/posts", timeout=5)
        return response.json()[:5]  # First 5 posts

    def get_post(self, post_id: int) -> dict:
        response = requests.get(f"{self.base_url}/posts/{post_id}", timeout=5)
        return response.json()

    def create_post(self, title: str, body: str, userId: int) -> dict:
        data = {"title": title, "body": body, "userId": userId}
        response = requests.post(f"{self.base_url}/posts", json=data, timeout=5)
        return response.json()

    def get_user_posts(self, user_id: int) -> list:
        response = requests.get(
            f"{self.base_url}/posts",
            params={"userId": user_id},
            timeout=5
        )
        return response.json()

# Test
client = JSONPlaceholderClient()
posts = client.get_posts()
print(f"Got {len(posts)} posts")
print(f"First post title: {posts[0]['title'][:50]}...")

new_post = client.create_post("My Title", "My Body", 1)
print(f"Created post ID: {new_post['id']}")

# ─────────────────────────────────────────────────────────────
# EXERCISE 3: Error handling pattern
# ─────────────────────────────────────────────────────────────
print("\n--- EXERCISE 3: Safe API Call Pattern ---")

def safe_api_call(url: str, method: str = "GET", data: dict = None,
                  headers: dict = None, timeout: int = 10) -> dict:
    """
    Safe API call with full error handling.
    Returns standardized response dict.
    """
    try:
        if method.upper() == "GET":
            response = requests.get(url, headers=headers, timeout=timeout)
        elif method.upper() == "POST":
            response = requests.post(url, json=data, headers=headers, timeout=timeout)
        elif method.upper() == "PUT":
            response = requests.put(url, json=data, headers=headers, timeout=timeout)
        elif method.upper() == "DELETE":
            response = requests.delete(url, headers=headers, timeout=timeout)
        else:
            return {"success": False, "error": f"Unknown method: {method}"}

        response.raise_for_status()

        return {
            "success": True,
            "status_code": response.status_code,
            "data": response.json() if response.headers.get("content-type", "").startswith("application/json") else response.text
        }

    except requests.exceptions.HTTPError as e:
        return {"success": False, "error": f"HTTP Error: {e}", "status_code": e.response.status_code if e.response else None}
    except requests.exceptions.ConnectionError:
        return {"success": False, "error": "Connection failed"}
    except requests.exceptions.Timeout:
        return {"success": False, "error": "Request timed out"}
    except requests.exceptions.RequestException as e:
        return {"success": False, "error": f"Request failed: {e}"}

# Test
result = safe_api_call("https://jsonplaceholder.typicode.com/posts/1")
print(f"GET /posts/1: success={result['success']}, status={result.get('status_code')}")

result = safe_api_call("https://invalid-url-12345.com/api")
print(f"Invalid URL: success={result['success']}, error={result.get('error')}")

print("\n" + "=" * 70)
print("DAY 10 COMPLETE! You now know HTTP & REST!")
print("=" * 70)
print("""
NEXT: Day 11 - LLMs (OpenAI API, prompt engineering)
Then: Day 12 - Build your AI Agent!
""")
