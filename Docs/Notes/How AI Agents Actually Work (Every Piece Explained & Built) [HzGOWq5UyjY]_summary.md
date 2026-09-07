# Architecture and Implementation of AI Agents with TrueForge

## Table of Contents
- [Core Architecture of an AI Agent](#core-architecture-of-an-ai-agent)
- [Introduction to TrueForge](#introduction-to-trueforge)
- [Installation and Environment Setup](#installation-and-environment-setup)
- [Demonstration 1: Local Model Without Tools](#demonstration-1-local-model-without-tools)
- [Configuration: Connectors, Skills, and Sandboxes](#configuration-connectors-skills-and-sandboxes)
- [Demonstration 2: Connected Agent with Live Web Search and Artifacts](#demonstration-2-connected-agent-with-live-web-search-and-artifacts)
- [Programmatic Control and Deployment](#programmatic-control-and-deployment)
- [Benchmark Results and Cost Comparisons](#benchmark-results-and-cost-comparisons)
- [Action Items and Next Steps](#action-items-and-next-steps)

---

## Core Architecture of an AI Agent
* **The 20/80 Rule**:
  * The AI model itself accounts for approximately 20% of an AI agent.
  * The remaining 80% consists of the surrounding software infrastructure (harness, Model Context Protocol, and sandbox).
  * A bare model operates strictly as a function ("text goes in, text comes out") unable to read files, run code, browse the web, or remember previous conversation turns independently.
* **Execution Loop Definition**:
  * An AI agent is formed when a model is embedded in an execution loop that:
    1. Evaluates a defined goal.
    2. Chooses an action.
    3. Has host software execute that action.
    4. Receives the result back.
    5. Repeats this cycle until the goal is completed.
* **The 5 Main Agent Components**:
  1. **Harness**: A code runtime responsible for sending prompts, running requested tool actions, pruning context windows to avoid history overload, and maintaining state across restarts. (Examples: Claude Code, ChatGPT, Cursor).
  2. **Model Context Protocol (MCP)**: A standardized interface permitting agents to connect to tools as servers without requiring custom integration code. Operates analogously to a USB port where devices connect without bespoke hardware drivers.
  3. **Skills**: Modular instructions formatted as markdown files (commonly `skill.md`) detailing Standard Operating Procedures (SOPs), exact steps, required formatting, specific tools, and edge cases/gotchas. These are loaded dynamically only when relevant to minimize context consumption.
  4. **Sandbox**: An isolated, disposable environment created on demand with strictly scoped permissions and destroyed immediately after code execution. Solves the security danger of granting an agent sudo or root access to run arbitrary code on a local host machine.
  5. **Production Layer**:
     * **Sub-agents**: Divides large, complex tasks across parallel context windows of worker agents.
     * **Approvals**: Hard checkpoints that halt the agent to request human authorization before high-risk or sensitive operations run.
     * **Observability**: End-to-end logs and traces capturing every reasoning step, tool call, and returned output for debugging and optimization.

---

## Introduction to TrueForge
* **Product Overview**:
  * Developed by True Foundry (video sponsor).
  * Released as an open-source, MIT-licensed, model-agnostic harness.
  * Completely free to run with its repository hosted on GitHub.
  * Eliminates model provider lock-in by supporting deployment on private servers or Kubernetes clusters.
* **Cost Efficiency Claims**:
  * Running proprietary models (e.g., Anthropic's) through the open-source TrueForge harness reduces execution costs by up to 50% relative to Claude managed agents due to harness-level optimizations.

---

## Installation and Environment Setup
* **Prerequisites**:
  * Node.js installed.
  * Operating systems: Linux, macOS, or Windows using WSL (Windows Subsystem for Linux).
* **Launch Command**:
  * Launch command: `NPX true foundry/true forge` (executed as `npx truefoundry/trueforge`).
* **Initial Access**:
  * Run inside the terminal/WSL prompt.
  * Access the graphical interface via a web browser using the provided `localhost` port link.
* **Model Configuration Options**:
  * Commercial APIs: OpenAI, Anthropic (requires API key and endpoint), Google Gemini.
  * Custom / Local Providers: Can connect to local models via a base URL.
* **Tested Hardware Setup**:
  * Run on a "DGX Spark" computer priced at approximately $7,000.
  * Running an open-weight model identified as "Gwen 3.6 35 billion parameters" (Qwen 3.6 35B).
  * Connection verified by entering the test prompt: `"hello world"`.

---

## Demonstration 1: Local Model Without Tools
* **Prompt Submitted**:
  * Formulated using Whisper Flow (a voice dictation tool noted as free to try, used by the speaker to write two books):
  > *"Hey, I want you to act like a research agent, specifically an expert in local AI models. I want you to do research and figure out what the best current local AI models are, at least open weight models. Give me their speed, their cost, their availability, how they're performing, their intelligence levels, and all of the stats in a research paper and an interactive dashboard."*
* **Behavior and Output**:
  * The agent engaged an internal reasoning loop and spun up a sub-agent.
  * **Limitation/Correction**: Because no external web search MCP tool was connected, the agent hallucinated/dated its analysis based purely on frozen training data (referencing updates from "mid-2025" and "anticipated late 2025" while completely missing current releases like Gwen 3.6).

---

## Configuration: Connectors, Skills, and Sandboxes
* **Settings Architecture**:
  1. **Connectors**:
     * Added the **Exa search MCP server** (referred to as "this access server" / "Exa server").
     * One-click configuration requiring no authentication, providing two dedicated search tools inside the execution sandbox.
  2. **Skills**:
     * Supports scratch creation or importing directly from GitHub repositories.
     * Enabled the **web artifacts builder** skill to generate self-contained, interactive frontend elements directly inside the agent interface.
  3. **Sandbox Providers**:
     * **Daytona**: Supported as a remote cloud sandbox provider for scaling agents reliably in production (speaker opted not to use it for the local test).
     * **Default Local Fallback**: Selected for this run; generates an isolated execution shell within Linux/WSL rather than running directly on the primary host OS.

---

## Demonstration 2: Connected Agent with Live Web Search and Artifacts
* **Chat Configuration**:
  * **Model**: Kept as Gwen 3.6.
  * **Enabled Tools/Skills**: Exa search, web artifacts builder.
  * **Enabled Capabilities**: Generative UI, dynamic sub-agents, ask clarifying questions.
* **Prompt**:
  > *"Do research on all of the top local AI models that are available right now. Use web search, find all of the stats, the metrics, the parameters, how fast they are, and which ones are the highest intelligence. I want you to talk about open weights and open source models specifically. Then give me an interactive web dashboard so that I'm able to view all of this."*
* **Execution & Retrieval**:
  * Terminal traces and logs visually surfaced step-by-step tool invocations, reasoning, and parallel sub-agent executions.
  * Retrieved real 2026 data covering models including:
    * DeepSeek R1
    * MiniMax M3
    * GLM
    * Mistral
* **Dashboard Rendering Issue and Correction**:
  * *Correction*: When the initial dashboard action button failed to render, the speaker issued the prompt: *"Hey, can you just make sure you're using the skill to render the dashboard?"*
  * *Result*: The agent invoked the web artifacts builder skill, successfully rendering a live, interactive benchmark dashboard within the chat view.
* **Agent Library**:
  * Clicked **Save agent**, titled it `"researcher"`, and stored its assigned model, description, skills, and tools into the reusable agents library.

---

## Programmatic Control and Deployment
* **SDK Execution**:
  * Executed the saved `"researcher"` agent via a JavaScript script utilizing the TrueForge SDK.
  * Script was pointed directly to the running `localhost` server instance.
  * Task: Instructed the agent to research `"Tech With Tim"`.
  * Ran via the CLI command:
    ```bash
    npm start
    ```
* **Enterprise/Team Deployment**:
  * Ready for multi-user deployment via **Docker Compose** or **Kubernetes**.
  * Features native **Okta SSO** (Single Sign-On) integration.

---

## Benchmark Results and Cost Comparisons
* **Harness Benchmarks: TrueForge vs. Claude Managed Agents**:
  * **Accuracy**: Matches the benchmark accuracy of the Claude Opus model.
  * **Overall Cost Reduction**: Achieves up to **75% lower cost** overall due to harness-level context management and execution optimization.
  * **Same Model Efficiency**: TrueForge was **30% cheaper** than Claude managed agents when running the exact same model.
  * **Open Model Routing**: TrueForge was **75% cheaper** when dynamically routing queries to open-weight models.
* **Token Usage Comparison on an Identical Task**:
  * **Claude Managed Agent (using Claude Opus 4.8)**: Consumed **10,000,000 (10M) tokens** per run.
  * **TrueForge (using Claude Opus 4.8)**: Consumed **3,800,000 (3.8M) tokens** per run.
  * **TrueForge (using GLM 5.2)**: Consumed **3,700,000 (3.7M) tokens** per run, accompanied by a significantly lower unit price per input/output token.

---

## Action Items and Next Steps
1. **Try TrueForge**: Install and run via terminal using `npx truefoundry/trueforge` (requires Node.js, and WSL for Windows users).
2. **Access Repository**: View the open-source TrueForge code via the GitHub links located in the video description and pinned comment.
3. **Star the Project**: Star the TrueForge repository on GitHub to support the newly launched project.
4. **Try Voice Dictation (Optional)**: Access Whisper Flow via the provided link in the video description.