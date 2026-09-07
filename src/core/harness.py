"""Autonomous agent execution harness loop."""

from typing import Any, Callable
from pydantic import BaseModel, Field

from src.core.context import ContextManager


class ToolDefinition(BaseModel):
    """Declarative specification of an executable tool."""
    name: str
    description: str
    handler: Callable[..., Any]


class AgentStepResult(BaseModel):
    """Result of a single iteration of the autonomous execution loop."""
    step_index: int
    tool_name: str | None = None
    tool_input: dict[str, Any] = Field(default_factory=dict)
    tool_output: Any | None = None
    response_text: str = ""
    is_terminal: bool = False


class AgentHarness:
    """The host execution engine wrapping an LLM model inside an autonomous loop."""

    def __init__(
        self,
        name: str,
        context_manager: ContextManager,
        max_steps: int = 15,
    ):
        self.name = name
        self.context = context_manager
        self.max_steps = max_steps
        self.tools: dict[str, ToolDefinition] = {}

    def register_tool(self, tool: ToolDefinition) -> None:
        """Register an available tool callable."""
        self.tools[tool.name] = tool

    def execute_tool(self, tool_name: str, **kwargs: Any) -> Any:
        """Safely execute a registered tool."""
        if tool_name not in self.tools:
            raise ValueError(f"Tool '{tool_name}' is not registered with harness '{self.name}'.")
        return self.tools[tool_name].handler(**kwargs)

    def run(self, user_goal: str) -> list[AgentStepResult]:
        """Execute the autonomous loop until terminal state or max_steps reached.
        
        Note: Model inference integration is plugged in by concrete agent instances.
        """
        self.context.add_user_message(user_goal)
        results: list[AgentStepResult] = []
        return results
