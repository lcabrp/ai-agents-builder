"""Unit tests for Agent Harness, Context Manager, and Base Agent abstractions."""

from src.core.context import ContextManager
from src.core.harness import AgentHarness, ToolDefinition
from src.agents.base_agent import BaseAgent


def test_context_manager_message_retention():
    ctx = ContextManager(system_prompt="You are a helpful assistant.", max_messages=4)
    ctx.add_user_message("Task 1")
    ctx.add_assistant_message("Working on task 1")
    ctx.add_user_message("Task 2")
    ctx.add_assistant_message("Working on task 2")
    ctx.add_user_message("Task 3")

    # Should retain the first user message + last 3 turns
    assert len(ctx.messages) == 4
    assert ctx.messages[0].content == "Task 1"
    assert ctx.messages[-1].content == "Task 3"


def test_agent_harness_tool_registration():
    ctx = ContextManager(system_prompt="Test agent")
    harness = AgentHarness(name="TestHarness", context_manager=ctx)

    def echo(text: str) -> str:
        return f"Echo: {text}"

    harness.register_tool(
        ToolDefinition(name="echo", description="Echos input", handler=echo)
    )

    assert "echo" in harness.tools
    result = harness.execute_tool("echo", text="hello")
    assert result == "Echo: hello"


def test_base_agent_subclass():
    class DummyAgent(BaseAgent):
        def run(self, prompt: str):
            self.context_manager.add_user_message(prompt)
            self.context_manager.add_assistant_message("Done")
            return []

    agent = DummyAgent(name="Dummy", system_prompt="Test")
    agent.add_tool("calc", "Performs math", lambda a, b: a + b)
    assert "calc" in agent.harness.tools
    agent.run("Start task")
    assert len(agent.context_manager.messages) == 2
