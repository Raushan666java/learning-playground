# DeepSeek R1 API Client — zero dependencies
# Demonstrates the R1 (reasoning) protocol over ANY OpenAI-compatible
# endpoint: DeepSeek (api.deepseek.com), Together AI, Groq — all accept
# the same chat.completions payload. R1-style models return
#   reasoning_content  — the hidden chain-of-thought (requested, not shown
#                        in the UI; DeepSeek exposes it in the response)
#   content            — the final answer
# The script shows BOTH and compares a reasoning model vs a plain chat
# model on a logic puzzle. Without an API key it runs in demo mode.
#
# Run: python deepseek-r1.py
#      set DEEPSEEK_API_KEY (or OPENAI_API_KEY) for live calls

import json
import os
import urllib.request

ENDPOINTS = {
    "deepseek": ("https://api.deepseek.com/chat/completions", "deepseek-reasoner", "deepseek-chat"),
    "together": ("https://api.together.xyz/v1/chat/completions", "deepseek-ai/DeepSeek-R1", "meta-llama/Llama-3.3-70B-Instruct-Turbo"),
    "groq": ("https://api.groq.com/openai/v1/chat/completions", "deepseek-r1-distill-llama-70b", "llama-3.3-70b-versatile"),
}

PUZZLE = (
    "A man has three boxes: one has apples, one has oranges, one has both, "
    "but every label is WRONG. He picks one fruit from the box labeled "
    "'both'. How can he label all three correctly?"
)


def call(base_url, model, messages, key, temperature=0.6, max_tokens=2000):
    payload = {"model": model, "messages": messages,
               "temperature": temperature, "max_tokens": max_tokens}
    req = urllib.request.Request(
        base_url, data=json.dumps(payload).encode(),
        headers={"Content-Type": "application/json", "Authorization": f"Bearer {key}"},
    )
    with urllib.request.urlopen(req, timeout=180) as resp:
        return json.loads(resp.read())


def summarize(choice):
    """Run reasoning model + plain model; show which parts came from where."""
    key = os.environ.get("DEEPSEEK_API_KEY") or os.environ.get("OPENAI_API_KEY") or ""
    if not key:
        base_url, model_r, model_c = ENDPOINTS[choice]
        print("DEMO MODE (no key set). Live call would hit DeepSeek R1 with:")
        print(f"  model: {model_r}, prompt: {PUZZLE[:60]}...")
        print("\nR1 response shape to expect from the API:")
        print('  {"choices":[{"message": {"reasoning_content": "<hidden chain-of-thought>",')
        print('                                  "content": "<final answer>"}}]}')
        return None

    base, model_r, model_c = ENDPOINTS[choice]
    user = {"role": "user", "content": PUZZLE}

    print(f"== {choice.upper()} | reasoning model: {model_r} ==")
    r1 = call(base, model_r, [user], key, temperature=0.6)
    msg = r1["choices"][0]["message"]
    reasoning = msg.get("reasoning_content", "(not exposed)")
    print(f"reasoning_content ({len(reasoning)} chars):\n{reasoning[:600]}\n")
    print(f"final answer:\n{msg['content']}\n")

    print(f"== {choice.upper()} | plain chat model: {model_c} ==")
    plain = call(base, model_c, [user], key, temperature=0.6)
    print(plain["choices"][0]["message"]["content"][:600])


def main():
    import sys
    choice = "deepseek"
    if len(sys.argv) > 1 and sys.argv[1] in ENDPOINTS:
        choice = sys.argv[1]
    summarize(choice)


if __name__ == "__main__":
    main()
