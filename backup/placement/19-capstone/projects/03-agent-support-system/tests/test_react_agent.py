"""
Unit tests for the ReAct multi-agent support system (stdlib unittest).

Run from the project root:
    python -m unittest discover -s tests -v

The code module lives in code/react_agent.py (hyphen in the filename), so it
is loaded via importlib like every capstone module in this repo.
"""

import importlib.util
import os
import unittest

_CODE_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "code")
_MODULE_PATH = os.path.join(_CODE_DIR, "react_agent.py")

spec = importlib.util.spec_from_file_location("react_agent", _MODULE_PATH)
agent = importlib.util.module_from_spec(spec)
spec.loader.exec_module(agent)


class TestCalculatorTool(unittest.TestCase):
    def test_arithmetic_precedence(self):
        self.assertEqual(agent.calculator("2 + 3 * 4"), "14")
        self.assertEqual(agent.calculator("(2 + 3) * 4"), "20")

    def test_division_and_power(self):
        self.assertEqual(agent.calculator("10 / 4"), "2.5")
        self.assertEqual(agent.calculator("2 ** 10"), "1024")

    def test_modulo_and_unary(self):
        self.assertEqual(agent.calculator("17 % 5"), "2")
        self.assertEqual(agent.calculator("-3 + 10"), "7")

    def test_division_by_zero_raises(self):
        with self.assertRaises(ValueError):
            agent.calculator("1 / 0")

    def test_invalid_expression_raises(self):
        with self.assertRaises(ValueError):
            agent.calculator("not math")
        with self.assertRaises(ValueError):
            agent.calculator("")

    def test_no_code_execution(self):
        with self.assertRaises(ValueError):
            agent.calculator("__import__('os').getcwd()")
        with self.assertRaises(ValueError):
            agent.calculator("exec('print(1)')")


class TestToolRegistry(unittest.TestCase):
    def setUp(self):
        self.registry = agent.ToolRegistry()
        self.registry.register(
            agent.Tool("calculator", "math", agent.calculator))

    def test_register_and_get(self):
        tool = self.registry.get("calculator")
        self.assertIsNotNone(tool)
        self.assertEqual(tool.run(expression="2 + 2"), "4")

    def test_get_missing_returns_none(self):
        self.assertIsNone(self.registry.get("nope"))

    def test_names_sorted(self):
        self.registry.register(
            agent.Tool("weather", "weather", agent.weather_mock))
        self.assertEqual(self.registry.names(), ["calculator", "weather"])

    def test_default_registry_has_three_tools(self):
        registry = agent.build_default_registry()
        self.assertEqual(registry.names(), ["calculator", "document_search", "weather"])


class TestDocumentSearchTool(unittest.TestCase):
    def test_relevant_document_returns_content(self):
        result = agent.document_search("memory in agents")
        self.assertIn("agent-memory", result)

    def test_irrelevant_query_returns_error(self):
        result = agent.document_search("xyzzy quantum frobnicate")
        self.assertTrue(result.startswith("Error"))


class TestWeatherMockTool(unittest.TestCase):
    def test_known_city(self):
        self.assertEqual(agent.weather_mock("paris"), "21.5")
        self.assertEqual(agent.weather_mock("Tokyo"), "28.3")

    def test_unknown_city_returns_error(self):
        self.assertTrue(agent.weather_mock("atlantis").startswith("Error"))


class TestReActLoop(unittest.TestCase):
    def setUp(self):
        self.agent = agent.ReactAgent(agent.build_default_registry(),
                                      max_iterations=5)

    def test_full_loop_resolves_multi_step_problem(self):
        result = self.agent.run(
            "What is the weather in Paris and Tokyo, "
            "and what is the sum of both temperatures?",
            verbose=False)
        self.assertTrue(result["success"])
        self.assertEqual(result["steps"], 4)
        self.assertIn("49.8", result["answer"])
        actions = [e["action"] for e in result["trace"]]
        self.assertEqual(actions[0], "weather(city='paris')")
        self.assertEqual(actions[1], "weather(city='tokyo')")
        self.assertTrue(actions[2].startswith("calculator("))
        self.assertEqual(actions[3], "finish")

    def test_calculate_query_uses_calculator(self):
        result = self.agent.run("Calculate 12 * 8 + 4", verbose=False)
        self.assertTrue(result["success"])
        self.assertIn("100", result["answer"])

    def test_document_search_query(self):
        result = self.agent.run(
            "Search the documents for memory",
            verbose=False)
        self.assertTrue(result["success"])
        self.assertIn("agent-memory", result["answer"])

    def test_unknown_tool_fails_gracefully(self):
        result = self.agent.run("Use the email tool to send a message",
                                verbose=False)
        self.assertFalse(result["success"])
        self.assertIn("email", result["answer"])
        self.assertLess(result["steps"], 5)

    def test_loop_terminates_after_max_iterations(self):
        result = self.agent.run(
            "What is the weather in Paris, Tokyo, London, New York, "
            "Delhi and Sydney?", verbose=False)
        self.assertFalse(result["success"])
        self.assertEqual(result["steps"], 5)
        self.assertIn("Incomplete", result["answer"])

    def test_trace_entries_have_thought_action_observation(self):
        result = self.agent.run("Calculate 3 + 4", verbose=False)
        for entry in result["trace"]:
            for key in ("step", "type", "thought", "action", "observation"):
                self.assertIn(key, entry)


if __name__ == "__main__":
    unittest.main()
