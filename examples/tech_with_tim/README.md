# Tech With Tim - Tutorial Agent Examples

This directory contains the hands-on tutorial steps from **Tech With Tim** illustrating how an AI agent is built progressively from a bare function call up to an autonomous terminal coding agent.

## Alignment with 5-Layer Agent Architecture

| Step | File | Architecture Concept | Description |
|---|---|---|---|
| **1** | [`step1.py`](file:///e:/Projects/ai-agents-builder/examples/tech_with_tim/step1.py) | **The 20% Model ("Brain in a Jar")** | A single stateless LLM completion call ($\text{Text In} \to \text{Text Out}$) without memory or actions. |
| **2** | [`step2.py`](file:///e:/Projects/ai-agents-builder/examples/tech_with_tim/step2.py) | **Context / History** | An interactive conversation loop storing multi-turn user/assistant state in a messages list. |
| **3** | [`step3.py`](file:///e:/Projects/ai-agents-builder/examples/tech_with_tim/step3.py) | **Tool Loop & Function Calling** | The harness loop dispatching tool calls (`read_file`) and feeding returned outputs back to the model. |
| **4** | [`agent.py`](file:///e:/Projects/ai-agents-builder/examples/tech_with_tim/agent.py) | **Autonomous Agent + Production Guardrails** | A terminal coding agent with file system tools (`list_files`, `read_file`, `write_file`), bash command execution (`run_command`), and **Human-in-the-Loop (HITL) approval** checkpoints. |

---

## Setup & Running with `uv`

Ensure you have your OpenAI API key set in your `.env` file at the repository root:
```env
OPENAI_API_KEY=sk-...
OPENAI_MODEL=gpt-4o-mini  # or gpt-4o, etc.
```

### Run Step 1: Bare Prompt
```bash
uv run examples/tech_with_tim/step1.py
```

### Run Step 2: Multi-Turn Conversation Loop
```bash
uv run examples/tech_with_tim/step2.py
```

### Run Step 3: Tool Dispatch Loop
```bash
uv run examples/tech_with_tim/step3.py
```

### Run Step 4: Terminal Coding Agent (with Human Approval)
```bash
uv run examples/tech_with_tim/agent.py
```

