# ReAct Agent Implementation — Zero Dependencies
# A minimal but faithful ReAct (Reason + Act) loop:
#   Thought -> Action -> Observation -> ... -> Final Answer
# Tools available to the agent:
#   search(query)  — look up the local knowledge base
#   calculate(expr)— safe arithmetic evaluator
#   read_file(path)— read first line of a local file
# The "model" here is a scripted policy emitting the exact JSON the agent
# loop expects from an LLM: {"thought", "action", "action_input"} or
# {"final_answer"}. Swap in a real LLM (openai-chat.py) to go end-to-end.
#
# Run:  python react-agent.py

import json
import re

KNOWLEDGE = {
    "population of india": "1.44 billion (2024 estimate)",
    "capital of france": "Paris",
    "release date of gpt-4": "14 March 2023",
    "rust programming language": "a memory-safe systems language created by Mozilla",
}


class Tools:
    """The tool layer: every tool is a plain callable registered by name."""

    def search(self, query: str) -> str:
        return KNOWLEDGE.get(query.strip().lower(), f"No results for: {query}")

    def calculate(self, expr: str) -> str:
        # Allow only digits, operators, spaces, parentheses, dots.
        if not re.fullmatch(r"[\d\s+\-*/().]+", expr):
            return "ERROR: expression contains disallowed characters"
        try:
            return str(eval(expr, {"__builtins__": {}}, {}))
        except Exception as exc:
            return f"ERROR: {exc}"

    def read_file(self, path: str) -> str:
        try:
            with open(path, "r", encoding="utf-8") as fh:
                return fh.readline().strip()[:200]
        except OSError as exc:
            return f"ERROR: {exc}"

    TOOLBOX = {"search", "calculate", "read_file"}


class ScriptedPolicy:
    """Stand-in for an LLM. Emits structured actions for the demo queries.
       In production:  messages.append({...});  reply = llm.chat(messages)
    """

    def __init__(self):
        # (matches_phrase, steps) — steps reference prior observations as $1, $2...
        self.scripts = {
            "population": [
                ("I should look this up.", "search", "population of india", None),
                ("Found it, answering now.", None, None, "$1"),
            ],
            "gpt-4": [
                ("First find the release date.", "search", "release date of gpt-4", None),
                ("Extract the year and divide by 7.", "calculate", "2023 / 7", None),
                ("Calculation done.", None, None, "$2"),
            ],
            "capital": [
                ("Simple lookup.", "search", "capital of france", None),
                ("Done.", None, None, "$1"),
            ],
        }

    def respond(self, query: str, observations: list[str]):
        for key, script in self.scripts.items():
            if key in query.lower():
                step = script[len(observations)]
                if step[1] is None:
                    return {"final_answer": step[3].replace("$1", observations[0]).replace("$2", observations[1] if len(observations) > 1 else "")}
                return {"thought": step[0], "action": step[1], "action_input": step[2]}
        return {"final_answer": f"I don't have reliable information about: {query}"}


class ReActAgent:
    """The loop itself: parse -> execute -> observe -> repeat."""

    def __init__(self, policy, tools: Tools):
        self.policy = policy
        self.tools = tools
        self.max_steps = 6

    def run(self, query: str):
        print(f"\nQ: {query}")
        observations: list[str] = []
        for step_no in range(self.max_steps):
            decision = self.policy.respond(query, observations)

            if "final_answer" in decision:
                print(f"  Final Answer: {decision['final_answer']}")
                return decision["final_answer"]

            action, action_input = decision["action"], decision["action_input"]
            if action not in Tools.TOOLBOX:
                print(f"  ERROR: unknown tool {action!r} (tool misuse guard)")
                return None
            obs = getattr(self.tools, action)(action_input)
            print(f"  Step {step_no + 1}: {decision['thought']}")
            print(f"    Action: {action}({action_input!r}) -> Observation: {obs}")
            observations.append(obs)

        print("  ERROR: max steps reached without final answer (loop guard)")
        return None


def main():
    tools = Tools()
    agent = ReActAgent(ScriptedPolicy(), tools)
    for q in ["What is the population of India?",
              "Divide the year GPT-4 was released by 7",
              "What is the capital of France?",
              "How do I fix my car?"]:
        agent.run(q)


if __name__ == "__main__":
    main()
