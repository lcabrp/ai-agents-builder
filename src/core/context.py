"""Context management and history pruning for agent execution loops."""

from typing import Any
from pydantic import BaseModel, Field


class Message(BaseModel):
    """Structured turn in the conversation/agent execution history."""
    role: str  # "system", "user", "assistant", "tool"
    content: str
    tool_call_id: str | None = None
    tool_name: str | None = None
    metadata: dict[str, Any] = Field(default_factory=dict)


class ContextManager:
    """Manages active messages, system instructions, and token budget pruning."""

    def __init__(self, system_prompt: str, max_messages: int = 50):
        self.system_prompt = system_prompt
        self.max_messages = max_messages
        self.messages: list[Message] = []

    def add_user_message(self, content: str) -> Message:
        msg = Message(role="user", content=content)
        self.messages.append(msg)
        self._prune()
        return msg

    def add_assistant_message(self, content: str, tool_name: str | None = None) -> Message:
        msg = Message(role="assistant", content=content, tool_name=tool_name)
        self.messages.append(msg)
        self._prune()
        return msg

    def add_tool_output(self, tool_name: str, content: str, tool_call_id: str | None = None) -> Message:
        msg = Message(role="tool", content=content, tool_name=tool_name, tool_call_id=tool_call_id)
        self.messages.append(msg)
        self._prune()
        return msg

    def get_full_context(self) -> list[dict[str, Any]]:
        """Return system prompt followed by all active messages."""
        context = [{"role": "system", "content": self.system_prompt}]
        context.extend([msg.model_dump(exclude_none=True) for msg in self.messages])
        return context

    def _prune(self) -> None:
        """Prune oldest non-system turns if history exceeds max_messages."""
        if len(self.messages) > self.max_messages:
            # Retain the first turn (initial user task) and most recent turns
            self.messages = [self.messages[0]] + self.messages[-(self.max_messages - 1):]

    def clear(self) -> None:
        """Clear message history."""
        self.messages.clear()
