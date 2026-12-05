# Hermes Agent — Hosting Options and Costs

Consolidated 2026-12-03 from notes gathered while evaluating alternatives to the Hostinger
one-click template used in Day 1 of the masterclass.

Sources are mixed-quality web research (vendor pages, blogs, SEO guides). Items marked
**⚠ verify** were not confirmed against primary documentation. Prices move fast — treat the
table as a starting point, not a quote.

Related: `02_Hermes_Agent_Security_Checklist.md` for what to do once it is running.

---

## TL;DR

- **Local Docker on hardware you already keep powered on** is the best value: $0 hosting, and it
  pairs with Ollama for $0 inference.
- **If you need 24/7 uptime**, the cost leaders are Oracle Cloud Always Free ($0, Arm) and RackNerd
  flat-annual promos (~$5/mo, no renewal jump).
- **Hostinger's real advantage is the one-click template**, not the price. Its promo rate roughly
  doubles at renewal ($4.99 → $9.99, $6.99 → $12.99) and requires paying 24 months upfront.
- **Hosting is the cheap part.** Inference tokens are the recurring cost and no hosting plan
  covers them once introductory credits expire.

---

## Can it run locally? Yes.

Hermes Agent is open source from Nous Research, MIT licensed, and designed to run on your own
hardware. Two supported routes:

### Docker (recommended)

- Official multi-arch image: `nousresearch/hermes-agent` on **Docker Hub**.
  - ⚠ verify — some third-party guides print a `ghcr.io/nousresearch/hermes-agent` path. The
    published workflow pushes to Docker Hub without a registry prefix, and at least one source
    states the GHCR path is not public. Use the Docker Hub name.
  - Tags include `latest`, `stable`, and version pins (`v0.22.5`, `rc.*`). Pin a version rather
    than tracking `latest`.
  - Multi-arch (`linux/amd64` + `linux/arm64`) since v2026.4.13. Apple Silicon, Arm VPS, and
    Raspberry Pi 4/5 on a 64-bit OS all work natively. 32-bit OS images will not run it.
- Embedded **s6-overlay** process supervisor.
- Mount a host directory to `/data` (e.g. `~/.hermes/data`) to persist vector memory, learned
  skills, and session history across restarts.
- Can use Docker as a **sandboxed terminal backend**, so shell commands the agent runs stay
  isolated from the host OS. Prefer this over letting it execute directly on the host.

### Native install (Linux or WSL2)

```bash
curl -fsSL https://raw.githubusercontent.com/NousResearch/hermes-agent/main/scripts/install.sh | bash
hermes setup
hermes gateway start
```

Windows users go through WSL2; macOS runs either route.

### Local models

The setup wizard accepts custom OpenAI-compatible endpoints, so Hermes pairs with local inference
(Ollama, and by extension other OpenAI-compatible servers) as well as OpenRouter, Anthropic,
OpenAI, and the Hostinger AI Router. Local models make inference free but require the hardware and
perform far below frontier models on multi-step agent work.

### The catch with local hosting

The cron scheduler and messaging gateways (Telegram, Discord, Slack, WhatsApp) need the machine
awake and online. A sleeping laptop pauses scheduled jobs — which is precisely the argument Day 1
made for renting a server. An always-on workstation or home server avoids both problems.

---

## Cloud and VPS options

### 1-click / template deploys

| Platform | What you get | Notes |
|---|---|---|
| **Hostinger** | Docker template + Traefik + Let's Encrypt, web terminal | The one used in the course. KVM 1/2/4/8 supported. |
| **Contabo** | Cloud VPS with a dedicated Hermes AI template | ~4 vCPU / 8 GB / 75 GB NVMe. ⚠ verify template details |
| **Railway** | `hermes-agent-railway-template`, persistent `/data` volume, web UI setup | Can disable the public HTTP endpoint once messaging is configured, so it only talks via Telegram/Discord. Usage-priced. |
| **Bluehost** | 1-click self-managed VPS template | ⚠ verify — unavailable from primary docs at time of writing |
| **Azure / Microsoft Foundry** | `hermes-foundry` deployment repo, runs inside an Azure tenant with native Teams, Outlook, SharePoint integration | Enterprise route. Overkill for one SMB client. |

### Plain VPS (Docker or native install)

Standard Ubuntu box, official compose stack or install script. 2 vCPU / 4 GB is a comfortable
floor; 8 GB if you enable browser automation. Providers that work fine: **Hetzner,
DigitalOcean, Linode/Akamai, Vultr, AWS Lightsail, Oracle Cloud, Tencent Lighthouse, RackNerd**.

---

## Price comparison

| Provider | Plan | Specs | Price | Trade-off vs Hostinger |
|---|---|---|---|---|
| **Oracle Cloud** | Always Free, Ampere A1 | 2 OCPU, 12 GB RAM, 200 GB | **$0/mo, permanent** | Cheapest by far; Arm64 (supported); account verification strict. Free allowance **halved 2026-06-15** from 4/24. |
| **RackNerd** | KVM promo | 3 vCPU, 4 GB, 60 GB SSD | ~$59.99/yr (~$5/mo), flat | No renewal hike; manual install, no UI template. |
| **Hostinger** | App 1 | 1 vCPU, 4 GB, 40 GB NVMe | $4.99/mo ($119.76 / 24 mo), renews $9.99 | The course's vendor. 2-year upfront commitment. |
| **Hostinger** | App 2 | 2 vCPU, 6 GB | $6.99/mo ($167.76 / 24 mo), renews $12.99 | 1-click convenience; renewal doubles. |
| **Contabo** | Cloud VPS 4 + Hermes template | 4 vCPU, 8 GB, 75 GB NVMe | $6.60/mo m2m, $5.28 on 12 mo | Double the RAM at similar promo price; US datacenter surcharge. ⚠ verify |
| **Hetzner** | CX23 (EU) | 2 vCPU, 4 GB, 40 GB, 20 TB | €5.99/mo (~$6.50–7.10), hourly | No lock-in, reliable; US locations (CPX) cost more. ⚠ verify plan name/pricing |
| **DigitalOcean** | Basic Droplet | 2 vCPU, 4 GB, 80 GB | $24/mo | Cleanest billing, no commitment — but 2–4x the promo price. |
| **Railway** | Hobby | usage-based | $5/mo minimum | Easiest template; an always-on 1 vCPU / 1 GB container runs ~$30/mo. Only good if it sleeps when idle. |

**On Oracle specifically:** the "4 OCPU / 24 GB" figure appears all over blogs and is **stale**.
Oracle cut the Always Free Ampere A1 allowance to **2 OCPU / 12 GB** on 2026-06-15 with no
announcement. Enforcement has reportedly been inconsistent — some older tenancies still run 4/24 at
$0 — but build the plan around 2/12 and be pleasantly surprised otherwise.

---

## The cost everyone forgets

None of the prices above include **inference**. Once introductory credits run out you pay per
token to OpenRouter, Anthropic, OpenAI, or whoever fronts the model. On an agent that runs multi-step
tool loops, a single bookkeeping session can be hundreds of thousands of tokens — this dwarfs a
$5–$12 monthly VPS by one or two orders of magnitude. Budget it before quoting a retainer, and note
that the course's own $1,000–$1,500/mo retainer guidance implicitly assumes it.

---

## Security baseline for self-hosting

Applies to every option above. Full detail in `02_Hermes_Agent_Security_Checklist.md`.

- Gateway defaults to port **8642**, web dashboard to **8643** (⚠ verify against current docs).
- **Never** bind either to a non-loopback interface on a public VPS. Put it behind Caddy or Nginx,
  or reach it over Tailscale/WireGuard.
- Recent releases reportedly enforce authentication on non-loopback binds
  (`HERMES_DASHBOARD_BASIC_AUTH_USERNAME` / `_PASSWORD`, or OIDC). ⚠ verify — and configure it
  explicitly rather than relying on the default.
- On Railway, disabling the public HTTP endpoint once messaging channels are set up is the right
  move.
- One deployment per client. No shared servers, no shared model keys.

---

## Verification status

Confirmed against primary or well-corroborated sources:

- Multi-arch image exists (amd64 + arm64) on Docker Hub; arm64 since v2026.4.13.
- Oracle Always Free Ampere A1 is 2 OCPU / 12 GB as of 2026-06-15.
- Hostinger App 1 / App 2 pricing and renewal uplift.

Still to verify before committing money:

- The `ghcr.io` image path — probably wrong; use Docker Hub.
- Contabo "Hermes AI template" existence and specs.
- Bluehost Hermes VPS template.
- Hetzner CX23 naming and current price.
- Default ports 8642 / 8643.
- `HERMES_DASHBOARD_BASIC_AUTH_*` variable names and enforcement behaviour.
