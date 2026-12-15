# OpenAI Chat API Wrapper — zero-dependency client
# Talks to ANY OpenAI-compatible endpoint (OpenAI, DeepSeek, Together,
# Groq, OpenRouter) using only the standard library:
#   * system prompt + user messages
#   * temperature / max_tokens / top_p sampling params
#   * streaming responses (SSE parsing)
#   * retry with exponential backoff (429/5xx)
# Demo mode prints what it *would* send when no API key is present.
#
# Run:  python openai-chat.py          (demo mode without a key)
#       set OPENAI_API_KEY then run    (live calls, try --stream)

import json
import os
import sys
import time
import urllib.request

BASE_URL = os.environ.get("OPENAI_BASE_URL", "https://api.openai.com/v1/chat/completions")


class ChatClient:
    def __init__(self, model="gpt-4o-mini", api_key=None, base_url=BASE_URL):
        self.model = model
        self.api_key = api_key or os.environ.get("OPENAI_API_KEY", "")
        self.base_url = base_url

    def chat(self, messages, temperature=0.7, max_tokens=256, top_p=1.0, stream=False, max_retries=3):
        """Non-streaming call with retry + exponential backoff."""
        payload = {
            "model": self.model,
            "messages": messages,
            "temperature": temperature,
            "max_tokens": max_tokens,
            "top_p": top_p,
            "stream": stream,
        }
        if stream:
            return self._stream(payload, max_retries)

        for attempt in range(max_retries + 1):
            try:
                return self._post(payload)
            except urllib.error.HTTPError as exc:
                if exc.code in (429, 500, 502, 503) and attempt < max_retries:
                    wait = 2 ** attempt + 0.5 * attempt  # 1s, 2.5s, 5s ...
                    print(f"  retry in {wait:.1f}s (HTTP {exc.code})", file=sys.stderr)
                    time.sleep(wait)
                    continue
                raise

    def _post(self, payload):
        body = json.dumps(payload).encode()
        req = urllib.request.Request(
            self.base_url,
            data=body,
            headers={"Content-Type": "application/json",
                     "Authorization": f"Bearer {self.api_key}"},
        )
        with urllib.request.urlopen(req, timeout=120) as resp:
            data = json.loads(resp.read())
        return data["choices"][0]["message"]["content"].strip()

    def _stream(self, payload, max_retries):
        """Parse Server-Sent Events (data: {...} lines), yield tokens as they arrive."""
        payload["stream"] = True
        chunks = []
        for attempt in range(max_retries + 1):
            try:
                req = urllib.request.Request(
                    self.base_url, data=json.dumps(payload).encode(),
                    headers={"Content-Type": "application/json",
                             "Authorization": f"Bearer {self.api_key}"},
                )
                with urllib.request.urlopen(req, timeout=300) as resp:
                    for raw in resp:
                        line = raw.decode().strip()
                        if not line.startswith("data:"):
                            continue
                        data = line[5:].strip()
                        if data == "[DONE]":
                            break
                        piece = json.loads(data)
                        token = piece["choices"][0].get("delta", {}).get("content", "")
                        if token:
                            chunks.append(token)
                            yield token
                return "".join(chunks)
            except urllib.error.HTTPError as exc:
                if exc.code in (429, 500, 502, 503) and attempt < max_retries:
                    time.sleep(2 ** attempt)
                else:
                    raise
        return "".join(chunks)


def main():
    client = ChatClient()
    system = "You are a concise AI engineering tutor."
    messages = [
        {"role": "system", "content": system},
        {"role": "user", "content": "Explain KV-cache in one sentence."},
    ]

    if not client.api_key:
        print("DEMO MODE (no OPENAI_API_KEY set). Would send:")
        print(json.dumps(messages, indent=2))
        print(f"\nLive path:  python openai-chat.py  with OPENAI_API_KEY set")
        return

    print("Non-streaming reply:\n" + "-" * 40)
    print(client.chat(messages, temperature=0.3, max_tokens=80))

    print("\nStreaming reply:\n" + "-" * 40)
    for token in client.chat(messages, temperature=0.3, max_tokens=80, stream=True):
        print(token, end="", flush=True)
    print()


if __name__ == "__main__":
    main()
