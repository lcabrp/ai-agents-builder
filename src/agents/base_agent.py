"""Base class and interface for autonomous agents."""

from abc import ABC, abstractmethod
from typing import Any

from src.core.context import ContextManager
from src.core.harness import AgentHarness, AgentStepResult


class BaseAgent(ABC):
    """Abstract base class establishing common interface for all agents."""

    def __init__(self, name: str, system_prompt: str, max_steps: int = 15):
        self.name = name
        self.context_manager = ContextManager(system_prompt=system_prompt)
        self.harness = AgentHarness(
            name=name,
            context_manager=self.context_manager,
            max_steps=max_steps,
        )

    @abstractmethod
    def run(self, prompt: str) -> list[AgentStepResult]:
        """Execute the agent workflow on the provided user prompt."""
        pass

    def add_tool(self, name: str, description: str, handler: Any) -> None:
        """Add a tool capability to the agent harness."""
        from src.core.harness import ToolDefinition
        self.harness.register_tool(
            ToolDefinition(name=name, description=description, handler=handler)
        )
