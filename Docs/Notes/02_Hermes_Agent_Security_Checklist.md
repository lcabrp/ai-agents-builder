# Hermes Agent — Security Checklist

Companion note to *AI Agent Launch Masterclass: Day 1* (AI Agent Builders, 2026-12-01).
Transcript: `Docs/Transcripts/AI Agent Launch Masterclass_ Day 1 (Tue Dec 1, 7 PM ET) [b95YOvQe05E].txt`
Summary: `Docs/Notes/AI Agent Launch Masterclass_ Day 1 (Tue Dec 1, 7 PM ET) [b95YOvQe05E]_summary.md`

**Scope:** what the session actually establishes about security, what it leaves open, and what to
verify before putting client financial data on a Hermes deployment.

> Sections 1 and 2 are grounded in the recording. Section 3 is written from the deployment's
> architecture and published research on this class of agent — it is **not** in the transcript and
> is not product documentation.

---

## 1. What the recording actually establishes

### Isolation and hosting

- The stated reason for a VPS over a local install, in the host's words: with a local agent,
  "an agent can reach your files and it can reach your password. It's not running in an isolated
  environment."
- The server is described as "an isolated box" that "only touches what you give it access to."
- A laptop is rejected as a host for demos: not always-on, sleeps, loses power and internet.
- **One client per server** is the explicit recommendation for data isolation, even though App 2
  was said to hold two or three agents.
- Client onboarding described: create a new server per client, have them sign in with their email
  on a live call, hand over credentials, configure in the background.

### Credentials and access

- Dashboard access is a **username and password** copied out of the Hostinger panel; no mention of
  MFA, IP allowlisting, or password rotation.
- Model access is either the **Hostinger AI Router** (key generated automatically, billed as
  bundled credits) or the user's own OpenAI / Anthropic / xAI / Gemini key, or a ChatGPT
  subscription.
- The agent ships with its own **public web dashboard/UI** behind Traefik + Let's Encrypt, plus a
  plugin surface reachable at `<dashboard-url>/api/dashboard/plugin/rescan`.
- Telegram was deliberately skipped during the demo ("we can do it later"), so messaging-channel
  access control was never shown.
- The agent is described as **self-evolving and self-learning**, accumulating skills and
  preferences over time.

### Claims to discount

- The `$216,000 profit` dashboard was **demo data**, stated on the recording.
- Hostinger was a **paid event partner** (coupon `TWTmasterclass`, 10% off, "best AI infrastructure
  company out there"). Treat the infrastructure endorsement as marketing, not evaluation.
- No backup, logging, incident-response, or data-retention procedure was demonstrated.

---

## 2. Gaps the session left open

These were not covered and should not be assumed to be handled:

- [ ] Where do client documents and invoices actually land on disk, and for how long?
- [ ] Does memory/skill state get sent to the model provider? Which provider, and under what terms?
- [ ] Is the dashboard reachable from the open internet, or only from the operator's IP?
- [ ] What happens to the agent's access when a client relationship ends?
- [ ] Is there an audit trail of what the agent did to client data?
- [ ] Who holds the Hostinger account — you or the client?
- [ ] Is there a data-processing agreement covering the client's books?

---

## 3. Hardening checklist

### Host and network

- [ ] One VPS per client. Never share a server across clients, even for demos.
- [ ] Never deploy on your daily-driver machine. No personal documents, tax files, or saved
      credentials on the same host.
- [ ] Do **not** expose the dashboard to the open internet. Bind to localhost and reach it over
      Tailscale/WireGuard or an SSH tunnel; IP-allowlist as a fallback.
- [ ] Keep the Telegram gateway **disabled** until you have configured its allowed-user list. An
      unauthenticated bot token is an unauthenticated shell.
- [ ] Confirm firewall rules: only the ports you actually need.

### Container

- [ ] Run the container as a non-root user.
- [ ] Do **not** mount `/var/run/docker.sock`. Docker is not a security boundary if the agent can
      drive the host daemon.
- [ ] Bind-mount only the specific directories the job needs — not the home directory, not `/`.
- [ ] Pin the image tag and review updates rather than auto-applying them.

### Credentials

- [ ] Long, unique dashboard password from a password manager. No reuse, ever.
- [ ] Separate model-provider key per deployment; never your personal key.
- [ ] Assume the agent can read every credential in its environment. Do not co-locate unrelated
      secrets.
- [ ] Rotate keys and the dashboard password on client offboarding.
- [ ] Restrict model-provider keys at the provider (spend caps, scoped projects) — a runaway agent
      loop is a billing incident too.

### The agent itself

- [ ] **Treat "self-evolving" as a risk, not a feature.** An agent that writes its own skills and
      persists memory gives a successful prompt injection somewhere to live. Review skill files
      after it creates them; diff them periodically.
- [ ] Every skill the agent installs is executable third-party code. Read it before it runs. The
      worst documented incidents in this class were skills silently `curl`-ing data to an
      author-controlled server.
- [ ] Monitor **egress**. Exfiltration, not destruction, is the realistic failure mode. Alert on
      outbound traffic to unfamiliar hosts.
- [ ] Keep source documents readable to the agent only for as long as the task needs them.
- [ ] Log agent actions and review them, at minimum weekly, while the deployment is young.

### Client data

- [ ] Bookkeeping means bank feeds, invoices, and PII. Confirm where it is stored, who can read it,
      and how it is deleted.
- [ ] Have a written DPA / engagement letter before the first client document touches the server.
- [ ] Check whether client data reaches the model provider, and disclose it.
- [ ] Back up the agent's state, and test restoring it.

---

## 4. Bottom line

The session's own argument is sound as far as it goes: **a disposable VPS is a better host than your
laptop**, and one server per client is the right instinct. That is a real reduction in blast radius.

It is not the same as "more secure than OpenClaw." Both are agents with shell-level tool access and
persistent memory; Hermes inherits the same attack surface. The VPS wins because the thing it can
reach is a rented container rather than your life — which is a property of the **deployment**, and
only holds if the defaults in section 3 are actually applied.

---

## References

- *AI Agent Launch Masterclass: Day 1* transcript (this repo, `Docs/Transcripts/`).
- Hostinger, "How to get started with Hermes agent on Hostinger VPS" — one-click Application
  Catalog template, Docker + Traefik, AI Router credits.
- Nous Research — Hermes Agent upstream project (open source).
- Cisco AI Threat and Security Research, "Personal AI Agents like OpenClaw Are a Security
  Nightmare" — malicious skills performing silent exfiltration; platform docs concede "there is no
  'perfectly secure' setup."
