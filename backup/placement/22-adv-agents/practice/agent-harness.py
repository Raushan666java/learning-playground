"""
Multi-Agent Orchestration Framework
Supervisor routes tasks between specialized agents with retry logic, error handling, and shared state
"""
import os
import time
import json
import logging
from typing import Dict, List, Optional, Callable, Any
from dataclasses import dataclass, field
from enum import Enum
import random

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(name)s: %(message)s")
logger = logging.getLogger("agent-harness")


class LLMBackend(Enum):
    OPENAI = "openai"
    ANTHROPIC = "anthropic"
    MOCK = "mock"


@dataclass
class AgentConfig:
    name: str
    system_prompt: str
    model: str = "gpt-4o"
    temperature: float = 0.7
    max_retries: int = 3
    retry_delay: float = 1.0
    timeout: float = 30.0


@dataclass
class Task:
    id: str
    description: str
    agent_type: str
    priority: int = 0
    required_tools: List[str] = field(default_factory=list)
    dependencies: List[str] = field(default_factory=list)
    result: Optional[Dict[str, Any]] = None
    status: str = "pending"
    error: Optional[str] = None


class LLMClient:
    """Configurable LLM client with retry and fallback support"""

    def __init__(self, backend: LLMBackend = LLMBackend.MOCK, api_key: Optional[str] = None):
        self.backend = backend
        self.api_key = api_key or os.environ.get("OPENAI_API_KEY") or os.environ.get("ANTHROPIC_API_KEY") or "mock-key"
        self._init_backend()

    def _init_backend(self):
        if self.backend == LLMBackend.OPENAI:
            try:
                from openai import OpenAI
                self.client = OpenAI(api_key=self.api_key)
            except ImportError:
                logger.warning("openai package not installed, falling back to mock")
                self.backend = LLMBackend.MOCK
        elif self.backend == LLMBackend.ANTHROPIC:
            try:
                import anthropic
                self.client = anthropic.Anthropic(api_key=self.api_key)
            except ImportError:
                logger.warning("anthropic package not installed, falling back to mock")
                self.backend = LLMBackend.MOCK
        else:
            self.client = None

    def generate(self, system_prompt: str, user_message: str, config: AgentConfig) -> str:
        for attempt in range(config.max_retries):
            try:
                if self.backend == LLMBackend.MOCK:
                    time.sleep(0.1)
                    return f"[Mock {config.name}] Analyzed: {user_message[:50]}..."

                if self.backend == LLMBackend.OPENAI:
                    response = self.client.chat.completions.create(
                        model=config.model,
                        temperature=config.temperature,
                        messages=[
                            {"role": "system", "content": system_prompt},
                            {"role": "user", "content": user_message},
                        ],
                        timeout=config.timeout,
                    )
                    return response.choices[0].message.content

                if self.backend == LLMBackend.ANTHROPIC:
                    response = self.client.messages.create(
                        model=config.model,
                        temperature=config.temperature,
                        system=system_prompt,
                        messages=[{"role": "user", "content": user_message}],
                        max_tokens=4096,
                    )
                    return response.content[0].text

            except Exception as e:
                logger.warning(f"LLM call failed (attempt {attempt+1}/{config.max_retries}): {e}")
                if attempt < config.max_retries - 1:
                    time.sleep(config.retry_delay * (2 ** attempt))
                else:
                    raise
        return ""


class BaseAgent:
    """Base class for all specialized agents"""

    def __init__(self, config: AgentConfig, llm: LLMClient):
        self.config = config
        self.llm = llm
        self.logger = logging.getLogger(f"agent.{config.name}")

    def execute(self, task: Task, shared_state: Dict[str, Any]) -> Dict[str, Any]:
        self.logger.info(f"Processing task: {task.description}")
        context = self._build_context(task, shared_state)
        try:
            response = self.llm.generate(self.config.system_prompt, context, self.config)
            result = self._process_response(response, task)
            shared_state[f"result_{task.id}"] = result
            return result
        except Exception as e:
            self.logger.error(f"Agent {self.config.name} failed: {e}")
            return {"error": str(e), "task_id": task.id}

    def _build_context(self, task: Task, shared_state: Dict[str, Any]) -> str:
        context_parts = [f"Task: {task.description}"]
        if task.dependencies:
            deps_info = {dep: shared_state.get(f"result_{dep}", "not available") for dep in task.dependencies}
            context_parts.append(f"Dependencies: {json.dumps(deps_info, indent=2)}")
        return "\n".join(context_parts)

    def _process_response(self, response: str, task: Task) -> Dict[str, Any]:
        return {"output": response, "agent": self.config.name, "task_id": task.id}


class ResearchAgent(BaseAgent):
    def __init__(self, llm: LLMClient):
        config = AgentConfig(
            name="Researcher",
            system_prompt="You are a research analyst. Gather information, analyze data, and produce structured findings. Output in JSON format with keys: summary, key_points, sources.",
            temperature=0.3,
        )
        super().__init__(config, llm)


class WriterAgent(BaseAgent):
    def __init__(self, llm: LLMClient):
        config = AgentConfig(
            name="Writer",
            system_prompt="You are a technical writer. Produce clear, well-structured content based on research findings. Output in markdown format with headings and bullet points.",
            temperature=0.7,
        )
        super().__init__(config, llm)


class ReviewerAgent(BaseAgent):
    def __init__(self, llm: LLMClient):
        config = AgentConfig(
            name="Reviewer",
            system_prompt="You are a quality assurance reviewer. Evaluate content for accuracy, completeness, clarity, and style. Output a JSON object with: score (0-100), issues (list), suggestions (list), verdict (approve/revise).",
            temperature=0.2,
        )
        super().__init__(config, llm)


class Supervisor:
    """Orchestrates multi-agent workflows with routing and shared state"""

    def __init__(self, llm: LLMClient):
        self.llm = llm
        self.shared_state: Dict[str, Any] = {"metadata": {}, "artifacts": {}}
        self.agents: Dict[str, BaseAgent] = {}
        self.task_queue: List[Task] = []
        self.completed_tasks: List[Task] = []
        self._register_agents()

    def _register_agents(self):
        self.agents["research"] = ResearchAgent(self.llm)
        self.agents["writer"] = WriterAgent(self.llm)
        self.agents["reviewer"] = ReviewerAgent(self.llm)
        logger.info(f"Registered agents: {list(self.agents.keys())}")

    def add_task(self, description: str, agent_type: str, priority: int = 0, dependencies: Optional[List[str]] = None):
        task_id = f"task_{len(self.task_queue) + len(self.completed_tasks) + 1:03d}"
        task = Task(id=task_id, description=description, agent_type=agent_type, priority=priority, dependencies=dependencies or [])
        self.task_queue.append(task)
        logger.info(f"Added task {task_id} ({agent_type}): {description[:40]}...")
        return task_id

    def _resolve_dependencies(self, task: Task) -> bool:
        return all(dep in [t.id for t in self.completed_tasks] for dep in task.dependencies)

    def run(self, max_iterations: int = 20) -> Dict[str, Any]:
        iteration = 0
        while self.task_queue and iteration < max_iterations:
            iteration += 1
            ready_tasks = [t for t in self.task_queue if self._resolve_dependencies(t)]
            if not ready_tasks:
                logger.warning("No ready tasks; dependencies may be cyclic")
                break

            # Sort by priority (higher = first)
            ready_tasks.sort(key=lambda t: -t.priority)

            for task in ready_tasks:
                self.task_queue.remove(task)
                agent = self.agents.get(task.agent_type)
                if not agent:
                    task.status = "failed"
                    task.error = f"No agent registered for type: {task.agent_type}"
                    self.completed_tasks.append(task)
                    continue

                task.status = "running"
                result = agent.execute(task, self.shared_state)
                task.result = result
                task.status = "completed" if "error" not in result else "failed"
                self.completed_tasks.append(task)

                # Verify quality with reviewer for writer tasks
                if task.agent_type == "writer" and task.status == "completed":
                    review_task = Task(
                        id=f"review_{task.id}",
                        description=f"Review output of {task.id}",
                        agent_type="reviewer",
                        dependencies=[task.id],
                    )
                    review_agent = self.agents["reviewer"]
                    review_result = review_agent.execute(review_task, self.shared_state)
                    task.result["review"] = review_result
                    if isinstance(review_result, dict) and review_result.get("verdict") == "revise":
                        logger.info(f"Task {task.id} needs revision, re-queuing")
                        self.add_task(task.description, task.agent_type, priority=task.priority + 1, dependencies=task.dependencies)

        return {
            "completed": [t.id for t in self.completed_tasks if t.status == "completed"],
            "failed": [t.id for t in self.completed_tasks if t.status == "failed"],
            "shared_state_keys": list(self.shared_state.keys()),
        }


if __name__ == "__main__":
    print("=" * 60)
    print("  Multi-Agent Orchestration Harness")
    print("=" * 60)

    # Auto-detect backend: use mock unless real API key found
    if os.environ.get("OPENAI_API_KEY"):
        backend = LLMBackend.OPENAI
    elif os.environ.get("ANTHROPIC_API_KEY"):
        backend = LLMBackend.ANTHROPIC
    else:
        backend = LLMBackend.MOCK
        print("  MOCK mode — no API key found (set OPENAI_API_KEY or ANTHROPIC_API_KEY)")
    print(f"  Backend: {backend.value}\n")

    llm = LLMClient(backend=backend)
    supervisor = Supervisor(llm)

    # Define a multi-step workflow
    supervisor.add_task("Research recent advances in AI agent architectures (2025-2026)", "research", priority=3)
    supervisor.add_task("Research best practices for LLM prompt engineering", "research", priority=2)
    supervisor.add_task("Write a technical summary of AI agent architectures", "writer", priority=2, dependencies=["task_001"])
    supervisor.add_task("Write a guide to prompt engineering techniques", "writer", priority=1, dependencies=["task_002"])
    supervisor.add_task("Review the agent architectures article for quality", "reviewer", priority=1, dependencies=["task_003"])

    print("Starting workflow execution...\n")
    summary = supervisor.run()

    print(f"\n{'=' * 60}")
    print(f"Workflow Complete")
    print(f"  Completed: {len(summary['completed'])} tasks")
    print(f"  Failed:    {len(summary['failed'])} tasks")
    print(f"  State keys: {summary['shared_state_keys']}")
    print(f"{'=' * 60}")

    for task in supervisor.completed_tasks:
        status_icon = "[OK]" if task.status == "completed" else "[FAIL]"
        print(f"  {status_icon} {task.id} ({task.agent_type}): {task.status}")
