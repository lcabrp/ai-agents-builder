# AI Agents Builder

A modular repository designed to build, test, and deploy autonomous AI agents, manage persistent context, and maintain a structured knowledge vault of video tutorials and course notes.

---

## 🏗️ Repository Architecture

This repository is structured around the **5 Core Anatomy Pieces of an AI Agent**:

```
ai-agents-builder/
├── Docs/
│   ├── Architecture/                # Conceptual guides and anatomy diagrams
│   ├── Notes/                       # Course notes & structured video summaries
│   │   ├── 00_How_AI_Agents_Work_Architecture.md
│   │   └── 01_Welcome_Course_Promise.md
│   └── Transcripts/                 # Raw and timestamped source transcripts
├── src/
│   ├── core/                        # Harness loop, context pruner, memory manager
│   │   ├── harness.py
│   │   └── context.py
│   ├── skills/                      # SOPs stored as markdown (SKILL.md)
│   ├── tools/                       # MCP client adapters and tool definitions
│   │   └── mcp_client.py
│   └── agents/                      # Agent implementations and base classes
│       └── base_agent.py
├── data/
│   ├── memory/                      # Long-term persistent memory (SQLite, JSON)
│   └── sandbox/                     # Disposable runtime sandbox for agent execution
├── tests/                           # Unit and integration test suite
├── .env.example                     # Environment variables template
├── AGENTS.md                        # Guidelines for AI coding agents
└── pyproject.toml                   # uv-managed project configuration
```

---

## 🚀 Getting Started

### 1. Prerequisites
- Python 3.13+
- [`uv`](https://github.com/astral-sh/uv) package manager

### 2. Installation
```bash
# Sync virtual environment and dependencies
uv sync
```

### 3. Environment Configuration
```bash
cp .env.example .env
# Edit .env with your API keys (OPENAI_API_KEY, ANTHROPIC_API_KEY, GEMINI_API_KEY, etc.)
```

### 4. Running Tests
```bash
uv run pytest
```

---

## 📚 Knowledge Vault & Notes Index

| # | Note | Description |
|---|------|-------------|
| 00 | [How AI Agents Actually Work](Docs/Notes/00_How_AI_Agents_Work_Architecture.md) | Deep dive into the 5 core anatomy pieces: Harness (80%), MCP, Skills, Sandbox, and Production Layer. |
| 01 | [Welcome! Here's our Promise](Docs/Notes/01_Welcome_Course_Promise.md) | Course kickoff: Transitioning from AI as chatbot to AI as employee, 24/7 autonomous promise, and the 7-day builder sprint. |
