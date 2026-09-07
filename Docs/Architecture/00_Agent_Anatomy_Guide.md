# AI Agent Architecture Guide: The 5 Core Anatomy Pieces

This document serves as the repository architectural standard for constructing autonomous AI agents in `ai-agents-builder`.

---

## The Core Anatomy Diagram

```
       ┌────────────────────────────────────────────────────────┐
       │                       HARNESS                          │
       │  (State Management, Context Pruning, Loop Controller)  │
       │                                                        │
       │   ┌───────────────┐               ┌─────────────────┐  │
       │   │  Model (20%)  │ ◄───────────► │  Skills (SOPs)  │  │
       │   │ "Brain in Jar"│               │ (Just-in-Time)  │  │
       │   └───────┬───────┘               └─────────────────┘  │
       │           │ Tool Calls                                 │
       │           ▼                                            │
       │   ┌─────────────────┐             ┌─────────────────┐  │
       │   │ MCP Connectors  │ ◄─────────► │ Sandbox Compute │  │
       │   │ (Universal USB) │             │ (Isolated/Safe) │  │
       │   └─────────────────┘             └─────────────────┘  │
       │                                                        │
       │   ┌────────────────────────────────────────────────┐   │
       │   │               Production Layer                 │   │
       │   │ (Sub-agents, Approvals, Tracing/Observability) │   │
       │   └────────────────────────────────────────────────┘   │
       └────────────────────────────────────────────────────────┘
```

---

## 1. Harness (`src/core/harness.py`)
The **Harness** is the host software engine executing the autonomous cycle:
1. **Perceive:** Reads incoming user instructions, system prompt, and context history.
2. **Reason:** Prompts the model to evaluate progress toward the goal and propose tool calls.
3. **Act:** Executes selected tools/MCP endpoints.
4. **Reflect:** Delivers tool output back into the message log.
5. **Prune:** Compresses or truncates older context to avoid token exhaustion and loss of focus.

## 2. MCP Connectors (`src/tools/`)
The **Model Context Protocol (MCP)** provides standard, decoupled interfaces to external data:
- Exposes tools via standard JSON-RPC.
- Avoids custom point-to-point glue code.
- Enables agent interaction with local file systems, databases, git repos, and external APIs.

## 3. Skills (`src/skills/`)
Skills are Standard Operating Procedures (SOPs) written in markdown (`SKILL.md`):
- Describes sequential execution rules, best practices, and edge cases.
- Loaded *just-in-time* based on task relevance to prevent context window saturation.

## 4. Sandbox (`data/sandbox/`)
A dedicated, isolated runtime environment where agents can generate and run code without endangering the host system or unintended file alteration.

## 5. Production Layer (`src/agents/`)
Operational safety and scalability guardrails:
- **Human-in-the-Loop (HITL):** Requiring affirmative confirmation before performing irreversible operations (e.g. sending emails, deleting data).
- **Sub-agents:** Delegating discrete subtasks to focused child agents running separate context streams.
- **Observability:** Structured logging of turns, tool execution latency, and token consumption.
