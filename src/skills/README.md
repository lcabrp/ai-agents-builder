# Skills Directory (`src/skills/`)

Skills are Markdown-formatted Standard Operating Procedures (SOPs) that guide an AI agent on *how* to accomplish tasks with high accuracy and domain adherence.

---

## 🎯 What is a Skill?

While **Tools** give an agent the capability to interact with the world (e.g., execute code, query a database), **Skills** provide the agent with:
1. **Best Practices:** The optimal sequence of steps to solve a problem.
2. **Edge Case Handling:** Common gotchas, input validation guidelines, and fallback workflows.
3. **Format Standards:** Expected outputs, styling, or documentation schemas.

## 📄 Skill Anatomy (`SKILL.md`)

Each skill is placed in its own folder or file with clear structure:

```markdown
# [Skill Name]

Brief 1-2 sentence description of when this skill should be activated.

## Prerequisites
- Required tools or credentials.

## Step-by-Step Instructions
1. Step 1...
2. Step 2...

## Verification & Edge Cases
- How to ensure the output meets standards.
```

## ⚡ Just-in-Time Loading

To avoid exhausting the model's context window, agents do not preload all skill contents at startup. Instead:
1. The agent harness is initialized with only a compact index of skill titles and short descriptions.
2. When the user requests a task matching a skill, the harness dynamically injects the full SOP into the active prompt.
