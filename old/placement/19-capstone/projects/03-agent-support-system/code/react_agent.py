"""
ReAct multi-agent support system (stdlib only): orchestrator, tool registry,
memory, and guardrails. Implements the full ReAct loop: thought -> action ->
observation, with a max iteration cap and graceful failure on unknown tools.

Run:   python react_agent.py
Test:  python -m unittest discover -s tests -v

No third-party imports: ast supplies a safe calculator, re supplies keyword
search, and the agent loop is plain Python control flow.
"""

import argparse
import ast
import re

MAX_ITERATIONS = 5


# ---------------------------------------------------------------- tools


class Tool:
    """A named, described callable the agent can invoke."""

    def __init__(self, name, description, func):
        self.name = name
        self.description = description
        self.func = func

    def run(self, **kwargs):
        return self.func(**kwargs)


class ToolRegistry:
    """Maps tool names to Tool objects; lookup is the agent's action gate."""

    def __init__(self):
        self._tools = {}

    def register(self, tool):
        self._tools[tool.name] = tool

    def get(self, name):
        return self._tools.get(name)

    def names(self):
        return sorted(self._tools)


def _eval_arith(node):
    if isinstance(node, ast.Expression):
        return _eval_arith(node.body)
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
        return float(node.value)
    if isinstance(node, ast.BinOp):
        left = _eval_arith(node.left)
        right = _eval_arith(node.right)
        if isinstance(node.op, ast.Add):
            return left + right
        if isinstance(node.op, ast.Sub):
            return left - right
        if isinstance(node.op, ast.Mult):
            return left * right
        if isinstance(node.op, ast.Div):
            if right == 0:
                raise ValueError("division by zero")
            return left / right
        if isinstance(node.op, ast.Pow):
            return left ** right
        if isinstance(node.op, ast.Mod):
            if right == 0:
                raise ValueError("modulo by zero")
            return left % right
        raise ValueError("unsupported operator")
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.UAdd, ast.USub)):
        value = _eval_arith(node.operand)
        return value if isinstance(node.op, ast.UAdd) else -value
    raise ValueError("unsupported expression")


def calculator(expression):
    """Evaluate a math expression safely via an AST whitelist (no eval)."""
    if not isinstance(expression, str) or not expression.strip():
        raise ValueError("empty expression")
    tree = ast.parse(expression, mode="eval")
    result = _eval_arith(tree)
    if isinstance(result, float) and result.is_integer():
        return str(int(result))
    return str(round(result, 6))


def _tokens(text):
    return set(re.findall(r"[a-z0-9]+", text.lower()))


DOC_STORE = {
    "react-loop": (
        "ReAct agents alternate between reasoning and acting. The loop is: "
        "thought, action, observation, repeat. The agent decides what to do, "
        "calls a tool, reads the result, then decides the next step. This "
        "loop makes complex tasks solvable step by step."),
    "tool-design": (
        "Tools are functions with a name, a description, and a run method. A "
        "registry maps tool names to tool objects so the agent can look them "
        "up at runtime. Tools must validate inputs and return plain strings "
        "as observations."),
    "agent-memory": (
        "Memory stores observations from previous steps. Short-term memory "
        "keeps the current conversation; long-term memory stores facts across "
        "sessions. In this implementation memory is an in-memory dictionary "
        "of readings and results."),
}


def document_search(query):
    """Keyword-overlap search over the in-memory document store."""
    query_terms = _tokens(query)
    best_title, best_text, best_score = None, None, 0
    for title, text in DOC_STORE.items():
        score = len(query_terms & _tokens(text))
        if score > best_score:
            best_title, best_text, best_score = title, text, score
    if best_title is None or best_score == 0:
        return "Error: no matching documents for query"
    return "%s (score %d): %s" % (best_title, best_score, best_text[:120])


WEATHER = {
    "paris": 21.5,
    "tokyo": 28.3,
    "london": 15.2,
    "new york": 18.0,
    "delhi": 32.0,
    "sydney": 24.7,
}


def weather_mock(city):
    """Mock weather lookup: deterministic temperature for a known city."""
    key = city.strip().lower()
    if key not in WEATHER:
        return "Error: unknown city %r" % city
    return "%.1f" % WEATHER[key]


def build_default_registry():
    registry = ToolRegistry()
    registry.register(Tool("calculator", "safe arithmetic evaluation of an expression",
                           calculator))
    registry.register(Tool("document_search", "keyword search over the document store",
                           document_search))
    registry.register(Tool("weather", "mock temperature lookup for a known city",
                           weather_mock))
    return registry


# ---------------------------------------------------------------- agent


class ReactAgent:
    """Orchestrator that runs the ReAct loop with guardrails and trace output."""

    def __init__(self, registry, max_iterations=MAX_ITERATIONS):
        self.registry = registry
        self.max_iterations = max_iterations
        self.trace = []

    def run(self, query, verbose=True):
        """Execute the ReAct loop for a query; returns an answer dict."""
        self.trace = []
        state = {"query": query, "readings": {}, "last_result": None,
                 "calc_done": False, "search_done": False, "failed_tool": None,
                 "search_result": None}
        for step in range(1, self.max_iterations + 1):
            action = self._plan(state)
            entry = self._execute(action, step, state)
            self.trace.append(entry)
            if verbose:
                self._print_entry(entry)
            if action["type"] == "finish":
                return {"answer": entry["observation"],
                        "success": state["failed_tool"] is None,
                        "steps": step, "trace": self.trace}
        final = "Incomplete: reached %d iterations without a final answer." \
                % self.max_iterations
        self.trace.append({"step": self.max_iterations + 1, "type": "finish",
                           "thought": "Iteration budget exhausted.",
                           "action": "finish", "observation": final})
        return {"answer": final, "success": False,
                "steps": self.max_iterations, "trace": self.trace}

    # ---- planning (the "thought" stage of ReAct)

    def _plan(self, state):
        q = state["query"].lower()
        cities = [c for c in WEATHER if c in q]
        pending = [c for c in cities if c not in state["readings"]]
        if pending:
            city = pending[0]
            return {"type": "tool", "tool": "weather", "args": {"city": city},
                    "thought": "The query asks for weather; fetch it for %s." % city.title()}
        if self._wants_math(q) and len(state["readings"]) >= 2 and not state["calc_done"]:
            values = [state["readings"][c] for c in cities if c in state["readings"]]
            if "difference" in q:
                expression = " - ".join(values)
            elif "average" in q:
                expression = "(%s) / %d" % (" + ".join(values), len(values))
            else:
                expression = " + ".join(values)
            state["calc_done"] = True
            return {"type": "tool", "tool": "calculator",
                    "args": {"expression": expression},
                    "thought": "All readings collected; compute the result with the calculator."}
        if ("document" in q or "search" in q) and not state["search_done"]:
            state["search_done"] = True
            return {"type": "tool", "tool": "document_search",
                    "args": {"query": state["query"]},
                    "thought": "The query asks to search documents; query the document store."}
        if "calculate" in q and not state["calc_done"]:
            expression = re.sub(r"(?i)\bcalculate\b", "", q).strip(" :")
            if expression:
                state["calc_done"] = True
                return {"type": "tool", "tool": "calculator",
                        "args": {"expression": expression},
                        "thought": "The query asks for a calculation; evaluate the expression."}
        if state["failed_tool"] is not None:
            return {"type": "finish", "thought": "The requested tool is unavailable.",
                    "action": "finish",
                    "observation": "Final answer: cannot complete, tool %r is not registered."
                                   % state["failed_tool"]}
        intent = self._detect_unknown_tool_intent(q)
        if intent is not None:
            state["failed_tool"] = intent
            return {"type": "tool", "tool": intent, "args": {"text": q},
                    "thought": "The query references a tool; try to invoke it via the registry."}
        return {"type": "finish", "thought": "No tool call needed; answer from memory.",
                "action": "finish", "observation": self._synthesize(state)}

    @staticmethod
    def _wants_math(q):
        return any(k in q for k in ("sum", "total", "average", "difference"))

    @staticmethod
    def _detect_unknown_tool_intent(q):
        for intent in ("email", "translate", "summarize", "database", "slack"):
            if intent in q:
                return intent
        return None

    def _synthesize(self, state):
        if state["last_result"] is not None:
            return "Final answer: the computed result is %s." % state["last_result"]
        if state["search_result"] is not None:
            return "Final answer: best document match: %s" % state["search_result"]
        if state["readings"]:
            parts = ", ".join("%s: %sC" % (c.title(), v)
                              for c, v in sorted(state["readings"].items()))
            return "Final answer: weather readings: %s." % parts
        return "Final answer: no tools were needed; responding from built-in knowledge."

    # ---- action + observation (the "act" stage of ReAct)

    def _execute(self, action, step, state):
        if action["type"] == "finish":
            return {"step": step, "type": "finish", "thought": action["thought"],
                    "action": "finish", "observation": action["observation"]}
        tool = self.registry.get(action["tool"])
        if tool is None:
            observation = ("Error: unknown tool %r. Available tools: %s"
                           % (action["tool"], ", ".join(self.registry.names())))
        else:
            try:
                observation = tool.run(**action["args"])
            except ValueError as exc:
                observation = "Error: %s" % exc
        self._remember(state, action, observation)
        call = "%s(%s)" % (action["tool"], ", ".join(
            "%s=%r" % (k, v) for k, v in sorted(action["args"].items())))
        return {"step": step, "type": "tool", "thought": action["thought"],
                "action": call, "observation": observation}

    def _remember(self, state, action, observation):
        """Write the observation into the agent's working memory."""
        if action["tool"] == "weather" and not observation.startswith("Error"):
            state["readings"][action["args"]["city"].lower()] = observation
        elif action["tool"] == "calculator" and not observation.startswith("Error"):
            state["last_result"] = observation
        elif action["tool"] == "document_search":
            state["search_result"] = observation

    def _print_entry(self, entry):
        print("  Step %d [%s]" % (entry["step"], entry["type"]))
        print("    Thought: %s" % entry["thought"])
        print("    Action:  %s" % entry["action"])
        print("    Observation: %s" % entry["observation"])


# ---------------------------------------------------------------- CLI


def main():
    parser = argparse.ArgumentParser(description="ReAct agent demo (stdlib only)")
    parser.add_argument("--query", default=None,
                        help="problem to solve; default runs the demo scenario")
    parser.add_argument("--max-iterations", type=int, default=MAX_ITERATIONS,
                        help="ReAct loop budget")
    args = parser.parse_args()

    agent = ReactAgent(build_default_registry(), args.max_iterations)
    if args.query:
        queries = [args.query]
    else:
        queries = [
            "What is the weather in Paris and Tokyo, and what is the sum of both temperatures?",
            "Search the documents for memory",
            "Calculate 12 * 8 + 4",
            "Use the email tool to send a message",  # unknown tool: graceful failure
        ]
    for query in queries:
        print("Query: %s" % query)
        print("-" * 60)
        result = agent.run(query)
        print("-" * 60)
        print("Result: %s" % result["answer"])
        print("Steps used: %d / %d | Success: %s"
              % (result["steps"], args.max_iterations, result["success"]))
        print()


if __name__ == "__main__":
    main()
