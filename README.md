# Alex Castillo González

**Software Engineer · Python · TypeScript · Ruby · 2,289 merged open-source pull requests**

Santo Domingo, Dominican Republic — UTC−4 · Remote · Independent contractor (Spanish passport) · Spanish & Catalan (native), English (professional) · **Available immediately**
[alex.castillog33@gmail.com](mailto:alex.castillog33@gmail.com) · [github.com/pcbeingused33](https://github.com/pcbeingused33) · [linkedin.com/in/alexcastillogonzalez](https://www.linkedin.com/in/alexcastillogonzalez) · Merge Log: [portfolio-alexgonzalez33.vercel.app](https://portfolio-alexgonzalez33.vercel.app)

---

## Summary

<!--long-->
I fix and ship code in other teams' codebases: reproduce the bug a user reported, write a test
that fails, make the fix and take it through code review until the maintainers merge it. I
work in Python, TypeScript and Ruby, on backends, SDKs, LLM API integrations and web front
ends. Since August 2026, maintainers have merged **2,289 of my pull requests in 465+
repositories at 330+ organizations**, 100+ of those repositories with over 10k★: Tailscale,
ByteDance's deer-flow, RAGFlow, LiteLLM, Remotion, Payload CMS, Symfony, MLflow, Haystack, and
the SDKs of Microsoft, NVIDIA, PostHog, Temporal, Redis and Sentry. I do this with
[`tanda`](https://github.com/pcbeingused33/tanda), an AI-assisted engineering system I built
and maintain, which puts every change through an independent review before it is published.
I am looking for an entry-level or junior role where I can do the same work inside one team.
<!--/long-->
<!--short:
I fix and ship code in other teams' codebases: reproduce the bug a user reported, write a test
that fails, make the fix and take it through code review until it is merged. Since August
2026, maintainers have merged **2,289 of my pull requests in 465+ repositories at 330+
organizations**, including Microsoft, NVIDIA, PostHog, Temporal, Redis and Sentry. I do this
with [`tanda`](https://github.com/pcbeingused33/tanda), an AI-assisted engineering system I
built and maintain. Looking for an entry-level or junior role where I can do the same work
inside one team.
-->

---

## Skills

**Backend** — Python · pytest · asyncio · Ruby on Rails · PostgreSQL · REST APIs · fixes in Go,
C#, Java and Rust codebases upstream

**Web** — TypeScript · JavaScript · React · Next.js · Tailwind · HTML/CSS

**LLM APIs** — Anthropic, OpenAI (Chat Completions and Responses), Gemini / Vertex, Bedrock:
streaming and tool calls, token and cost tracking, model migrations · **Model Context
Protocol (MCP)** servers and clients · tracing (OpenTelemetry, Logfire, Phoenix, Opik, MLflow)

**Tooling** — Git and GitHub · code review · CI/CD with GitHub Actions · Docker · **AWS**
(Lambda, DynamoDB, ECR, IAM) · **Terraform** · Vercel

**AI-assisted engineering** — Claude Code, Codex and opencode · multi-agent workflows with
independent review gates · cost and merge-rate tracking

---

## Open source

### Open-source contributor · Remote
**Aug 2026 – present**

**2,289 merged pull requests in 465+ repositories, 100+ of them with over 10k★.** 83% of the
pull requests maintainers decided on were merged. Most merges by company: Microsoft (33:
semantic-kernel, PyRIT, playwright-dotnet), PostHog (32, across its Python, JS, .NET and
Android SDKs), Temporal (30, across its SDKs in seven languages), Redis (25), Sentry (23),
NVIDIA (21). Every pull request is searchable in the
[merge log](https://portfolio-alexgonzalez33.vercel.app).

**Best contributions**

<!--long-->
- **Tailscale — `tailscale serve` redirects for nested directories**
  ([#22118](https://github.com/tailscale/tailscale/pull/22118), Go). Fixed the redirect that
  `serve` sends for nested directories.
- **LiteLLM — streamed calls billed differently from non-streamed ones**
  ([#44795](https://github.com/BerriAI/litellm/pull/44795)). *Bug:* a streamed Vertex AI
  pass-through call cost less than the same call non-streamed. *Cause:* the stream builder
  priced the call without its location, so regional endpoints missed their uplift. *Fix:* the
  logger prices both modes, including cut-off streams, with the deployment's location.
- **ByteDance deer-flow — a tool argument captured by the framework**
  ([#7677](https://github.com/bytedance/deer-flow/pull/7677), security). A tool argument named
  `runtime` was taken by LangGraph's runtime injection instead of reaching the tool.
- **PostHog — streamed tool calls dropped from analytics**
  ([posthog-python#1091](https://github.com/PostHog/posthog-python/pull/1091)). Providers that
  omit the index on streamed OpenAI tool calls had their calls merged or dropped. The same bug
  turned up across the ecosystem; I fixed it in 24 repositories.
<!--/long-->
<!--short:
- **Tailscale** ([#22118](https://github.com/tailscale/tailscale/pull/22118), Go): fixed the
  redirect for nested directories in `tailscale serve`.
- **LiteLLM** ([#44795](https://github.com/BerriAI/litellm/pull/44795)): streamed Vertex AI
  pass-through calls were billed less than the same call non-streamed; both now price with the
  regional uplift.
- **ByteDance deer-flow** ([#7677](https://github.com/bytedance/deer-flow/pull/7677),
  security): a tool argument named `runtime` was captured by LangGraph's runtime injection
  instead of reaching the tool.
- **PostHog** ([posthog-python#1091](https://github.com/PostHog/posthog-python/pull/1091)):
  streamed OpenAI tool calls without an index were dropped from analytics; I fixed the same bug
  in 24 repositories.
-->

**More examples**

<!--long-->
- **LLM Tornado — three parallel tool calls executed six times**
  ([#205](https://github.com/lofcz/LLMTornado/pull/205), C#). Every `content_block_stop`
  re-yielded all tool calls seen so far, and the tool-invocation middleware acted on each; the
  calls are now yielded once, at the end of the stream, with the final usage. 117 merged in
  that repo.
- **Haystack — async paths that drifted from the sync ones**
  ([#12662](https://github.com/deepset-ai/haystack/pull/12662)). 50 expanded queries meant 50
  concurrent embedding calls whatever the limit, and an `asyncio.Lock` was shared across event
  loops. 18 merged across deepset's framework;
  [written up](https://portfolio-alexgonzalez33.vercel.app/writing/haystack-async-concurrency).
- **NVIDIA NeMo Agent Toolkit** ([#2523](https://github.com/NVIDIA/NeMo-Agent-Toolkit/pull/2523)):
  the profiler missed cached and reasoning tokens reported in nested usage fields.
- **Microsoft semantic-kernel** ([#14700](https://github.com/microsoft/semantic-kernel/pull/14700)):
  Google AI embedding requests are now batched to the API's 100-input limit.
- **Fleet** ([#57838](https://github.com/fleetdm/fleet/pull/57838), TypeScript/React): the
  script batch page shows an error instead of spinning forever when the batch no longer exists.
- **Remotion** ([#13614](https://github.com/remotion-dev/remotion/pull/13614)): late stream
  writes from a cancelled Lambda renderer.
- **Payload CMS** ([#19438](https://github.com/payloadcms/payload/pull/19438)): await a remote
  JSON schema before validating against it.

**What worked:** small PRs with a failing-first test; answering reviews quickly; going back to
maintainers who already trusted the work; fixing what a release had just broken. **What
didn't:** crowded repos where the maintainer fixes it first, and volume: maintainers notice how
many PRs arrive before they judge their quality, so I cap it per repository.
<!--/long-->
<!--short:
LLM Tornado ([#205](https://github.com/lofcz/LLMTornado/pull/205), C#: parallel tool calls run
twice, 117 merged there), Haystack ([#12662](https://github.com/deepset-ai/haystack/pull/12662):
async paths drifted from sync, [write-up](https://portfolio-alexgonzalez33.vercel.app/writing/haystack-async-concurrency)),
NVIDIA NeMo Agent Toolkit ([#2523](https://github.com/NVIDIA/NeMo-Agent-Toolkit/pull/2523)),
Microsoft semantic-kernel ([#14700](https://github.com/microsoft/semantic-kernel/pull/14700)),
Fleet ([#57838](https://github.com/fleetdm/fleet/pull/57838), TypeScript/React).
-->

---

## Projects

### tanda — the system behind my open-source work
[Code](https://github.com/pcbeingused33/tanda)

I built and maintain it. Coding agents (Claude Code, opencode, Codex or any CLI) share one
SQLite queue: some find bugs users hit in current code, others reproduce and fix them with a
failing test, and an independent reviewer re-runs that test before anything is published. I
set the rules: only fixes maintainers want, limits per repository, repos that reject
AI-assisted work skipped, AI use disclosed in every PR.
<!--long-->
- Each role may only set the verdicts its config allows; an agent that exits without a
  verdict sends its item to a human. Waiting is done by tanda, not by the agents, so idle roles
  cost no tokens. A local dashboard shows the queue.
- I track cost, requests, context size and merge rate per run, and change the setup from what
  the numbers show: moving reviewers to a cheaper model after a side-by-side test cut their cost
  about 2.5× at nearly the same verdict quality.
- Python 3.11+, no dependencies, MIT.
<!--/long-->

### llm-drift-lint — static checks for LLM calls that break when providers change
[Code](https://github.com/pcbeingused33/llm-drift-lint)

Finds Anthropic, OpenAI and Gemini SDK calls in Python code and checks each call against what
that model accepts today: sampling parameters newer models reject, `content[0].text` when the
first block is now a thinking block, defaults past their shutdown date. Every rule comes from a
bug fixed upstream.

<!--long-->
### async-parity — sync and async methods that drifted apart
[Code](https://github.com/pcbeingused33/async-parity)

Finds sync/async method pairs where a fix landed on one side only — the pattern behind the
Haystack async bugs above.
<!--/long-->

---

## Experience

### TECNOBIT (Grupo Oesía) — Fullstack Developer · Valdepeñas, Spain
**Aug 2022 – Nov 2022** · On-site

- Shipped features into a long-running internal Rails application maintained by a team of
  four engineers and a systems engineer.
- **Backend:** Ruby routines that pulled data from JSON files and the **Jira API**,
  transformed it and persisted it to PostgreSQL; multi-stage validation that gated document
  generation and downloads.
- **Frontend:** form-driven pages and PostgreSQL-backed views with role-dependent data, and
  the state of backend subprocesses shown so users could follow a download to completion.

### Le Wagon — Part-time Programming Teacher · Remote (France)
**Oct 2022**

- Taught the part-time flex cohort of the fullstack bootcamp: Ruby, object-oriented
  programming, SQL and PostgreSQL, HTML/CSS/JavaScript and Rails; live debugging with students.

### Churrería business — Manager, then founder & owner-operator · Spain / Toronto, Canada
**2023 – Jul 2026** *(business closed July 2026)*

<!--long-->
- Managed the family business in Catalonia, mainly through the summer seasons, and took it
  from a mobile trailer to fixed premises.
- Moved the business to Toronto on my own: signed a lease in Kensington Market, imported the
  production machinery, registered the business and obtained every permit to operate. Opened
  in December 2025 and ran it with no hires — production, service, purchasing, cash and
  compliance — until it closed in July 2026. Built its website and an AI chat widget scoped to
  the questions customers actually asked.
<!--/long-->
<!--short:
- Managed the family business in Spain, then moved it to Toronto on my own (lease, imported
  machinery, permits) and ran it with no hires until July 2026; built its website and an AI
  chat widget.
-->

---

## Education

**Le Wagon** — Fullstack Web Development bootcamp, 2022. Ruby, Ruby on Rails, JavaScript,
SQL/PostgreSQL, HTML/CSS.

**Self-directed, 2022 – 2025** — LaunchSchool coursework, coding challenges and independent
study alongside running the business.
