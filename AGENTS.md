# AGENTS.md

Operating rules and development guidelines for AI agents working in this repository.

## Core Principles

1. **Structured Knowledge over Ephemeral Prompts**: Keep documentation, lesson notes, and transcripts durable and structured in `Docs/`.
2. **5-Layer Architecture Compliance**: Any agent feature built in `src/` should clearly map to its anatomy piece:
   - **Harness**: `src/core/harness.py`
   - **MCP Tools**: `src/tools/`
   - **Skills/SOPs**: `src/skills/`
   - **Sandbox**: `data/sandbox/`
   - **Production Guardrails**: `src/agents/`
3. **Auditability & Provenance**: Raw video transcripts live immutably in `Docs/Transcripts/`, while synthesized notes reside in `Docs/Notes/`.
4. **Environment Isolation**: Always run and test commands via `uv run` or `uv`. Never alter dependencies without testing.

## Directory Layout & Purpose

- `Docs/Notes/`: Chronological, structured course/tutorial summaries and insights.
- `Docs/Transcripts/`: Raw and timestamped video transcripts for source verification.
- `Docs/Architecture/`: Conceptual diagrams, anatomy guides, and system designs.
- `src/core/`: The autonomous loop engine, state management, and context window pruning.
- `src/skills/`: Markdown Standard Operating Procedures (SOPs) loaded just-in-time.
- `src/tools/`: Custom Python tool functions and MCP client connectors.
- `src/agents/`: Concrete agent implementations and base agent abstractions.
- `data/sandbox/`: Safe execution directory for agent code runs and temporary artifacts.
- `data/memory/`: Persistent memory files (SQLite, JSON, vector stores).
