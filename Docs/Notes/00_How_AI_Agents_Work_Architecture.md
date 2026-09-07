# How AI Agents Actually Work (Architecture & Implementation Reference)

> **Source Video:** [How AI Agents Actually Work (Every Piece Explained & Built)](https://youtu.be/HzGOWq5UyjY?si=wXppcQKUnoZx7xul)  
> **Presenter:** Tech With Tim (Sponsored by TrueFoundry)  
> **Reference Tools:** [TrueForge GitHub](https://github.com/truefoundry/trueforge) | [TrueForge Docs](https://trueforge.dev/introduction)

---

## 1. Executive Summary & The Core Thesis

A common misconception is equating an AI Agent with an LLM (such as raw ChatGPT). In reality:
* **The Model is only ~20% of an Agent:** The model is effectively a pure, stateless mathematical function: $\text{Text In} \to \text{Text Out}$. On its own ("a brain in a jar"), it cannot run code, inspect local systems, browse live web data, or persist memory across turns.
* **The Supporting Architecture is ~80%:** The remaining 80% consists of the deterministic runtime software loop, standard tool interfaces, execution sandboxes, operational guardrails, and orchestration layers that allow the model to perceive, plan, act, and reflect.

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

## 2. The 5 Core Anatomy Pieces of an AI Agent

### 1. Harness (02:27 – 03:39)
The **Harness** is the host software engine that wraps the model inside an autonomous execution loop:
* **Runtime Loop:** Delivers user instructions, parses tool-use requests, invokes tools, feeds outputs back to the model, and repeats until task completion.
* **Context Pruning & History:** Aggressively manages context window limits so the model does not "drown in its own history" or trigger exorbitant token costs.
* **State Persistence:** Preserves execution state, allowing long-running multi-step jobs to recover after interrupts or restarts.
* **Model Agnosticism:** Decouples prompt logic from model providers. Allows routing between commercial APIs (OpenAI, Anthropic, Gemini) and private/open-weight models (Qwen, DeepSeek) without lock-in.
* *Examples in the Wild:* Claude Code, Cursor, ChatGPT agent loops, and TrueForge.

### 2. MCP (Model Context Protocol) Servers (03:40 – 04:44)
A standardized, vendor-neutral protocol created by Anthropic that acts as the universal **"USB port"** for AI agents:
* **The Problem It Solves:** Eliminates the need to write and maintain brittle, bespoke 1:1 API adapters for each tool (calendars, databases, web search, internal APIs).
* **Protocol Dynamics:** An agent connects to an MCP server, introspects the available tool schemas and resources dynamically, and executes actions over standard JSON-RPC.
* *Demonstrated in Video:* Connecting an **Exa Web Search** MCP server to fetch real-time 2026 data without hardcoded integration logic.

### 3. Skills (04:45 – 05:35)
Markdown-formatted Standard Operating Procedures (SOPs), typically stored as `SKILL.md` files:
* **Role:** While MCP provides *what* tools an agent can call, Skills dictate *how* the agent should execute tasks with high fidelity and domain compliance.
* **Structure:** Outlines explicit step sequences, formatting guidelines, tool selection logic, and gotchas/edge cases to avoid.
* **Just-In-Time Loading:** Agents are made aware of skill descriptions upfront, but only pull the complete skill contents into active context when needed, preserving tokens and context headroom.
* *Demonstrated in Video:* A **Web Artifacts Builder** skill instructing the agent on compiling interactive HTML/JS dashboards directly into chat outputs.

### 4. Sandbox (05:36 – 06:40)
An isolated, disposable compute environment dedicated to arbitrary code execution:
* **Safety & Threat Mitigation:** Production tasks (data transformation, file processing, bash automation) require arbitrary code execution. Running this on host machines exposes credentials, file systems, and root access to catastrophic mistakes or prompt injection.
* **Disposable Lifecycle:** Sandboxes spin up on demand with scoped permissions, execute the workload, extract deliverables, and are discarded.
* **Deployment Options:**
  - *Local Fallback:* Isolated Linux shell / WSL sub-processes for single-user local development.
  - *Remote Scalable Sandboxes:* Managed containerized runtimes (such as **Daytona**) designed for high-concurrency multi-tenant production setups.

### 5. Production Layer (06:41 – 07:51)
The enterprise features that elevate an experimental prototype to a reliable production system:
* **Sub-Agents:** Task delegation across parallel specialized agents (e.g., Lead Researcher spawning simultaneous Web Crawlers). Eliminates context bloat and accelerates turnaround.
* **Human-in-the-Loop Approvals:** Mandatory interception checkpoints requiring human authorization before dangerous operations (database updates, email delivery, destructive shell commands).
* **Observability & Tracing:** Full audit trails of every iteration—recording prompt inputs, thought chains, tool invocations, token latencies, and tool failure logs for post-mortem debugging.

---

## 3. Practical Implementation Walkthrough (08:03 – 17:51)

Tech With Tim demonstrates assembling and deploying a live research agent using open-source tooling:

| Step | Timestamp | Implementation Details |
|---|---|---|
| **1. Harness Initialization** | 08:03 - 09:35 | Spun up TrueForge via single command: `npx @truefoundry/trueforge` (backed by a local SQLite store and browser UI). |
| **2. Model Configuration** | 09:36 - 10:40 | Connected a private local model (**Qwen 2.5/3.6 35B**) hosted on a dedicated workstation (DGX Spark) via custom base URL, showing fully offline, private inference capability. |
| **3. Baseline Comparison** | 10:41 - 12:35 | Prompted raw agent without tools for current local AI model benchmarks. Result: hallucinated predictions locked to pre-2025 training cutoff data. |
| **4. Attaching MCP & Skills** | 12:36 - 14:40 | Added **Exa MCP server** for live web search and enabled **Web Artifacts Builder** skill for generative UI. |
| **5. Live Execution** | 14:41 - 16:54 | Agent spawned parallel sub-agents, searched live 2026 web benchmarks (DeepSeek R1, MiniMax M3, GLM), and compiled an interactive dashboard into the chat UI. |
| **6. Saving & Reusability** | 16:18 - 16:54 | Persisted agent configuration (`Researcher`) into the agent library with pre-bound models, tools, and system prompt constraints. |
| **7. Headless API Access** | 16:55 - 17:51 | Triggered the saved agent programmatically from a Node.js script using the TrueForge SDK (`new Session()`), demonstrating seamless integration into external backends. |
| **8. Team Deployment** | 17:35 - 17:51 | Discussed scaling the harness via Docker Compose / Kubernetes with Okta SSO enterprise authentication. |

---

## 4. Benchmark & Cost Takeaways (17:52 – 19:20)

Orchestration architecture directly controls operating costs and performance:

* **Open Harness vs. Managed Platforms (e.g., Claude Managed Agents):**
  - **Identical Model Comparison (Claude Opus 4.8):** On identical benchmark tasks, optimized harness orchestration required only **3.8M tokens** compared to **10M tokens** in Claude Managed Agents (**~30% cost reduction** purely from context management and tool pruning).
  - **Model Routing:** Routing the same orchestrated workflow to open models (e.g., GLM 5.2, Qwen, or DeepSeek) delivered matching task accuracy at **up to 75% total cost reduction**.
* **Key Lesson:** The efficiency of your harness and context loop often impacts cost and latency more than the model choice itself.

---

## 5. Architectural Alignment with `warehouse-ai-assistant`

This video's architectural taxonomy directly maps to the components of this repository:

| Video Architecture Component | Equivalent in `warehouse-ai-assistant` | Implementation File / Module |
|---|---|---|
| **Harness** | **LangGraph** StateGraph runtime | `src/agent/` (orchestrates loop, transitions, and state checkpoints) |
| **MCP Servers** | **FastMCP** & `langchain-mcp-adapters` | `src/mcp_server/` (tools for inventory, orders, tracking) |
| **Skills** | Curated Markdown SOPs & Knowledge Vault | `docs/knowledge-vault/Wiki/` & `docs/Notes/` |
| **Production Layer: Approvals** | Human-in-the-loop interrupt nodes | LangGraph interrupt before inventory modifications or reorders |
| **Production Layer: Observability** | Tracing & run logs | LangSmith / structured logging in SQLite audit store |