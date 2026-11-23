# Alex Castillo González

**Software Developer · Python / TypeScript / Ruby on Rails**

Santo Domingo, Dominican Republic — UTC−4 · Remote · Independent contractor (Spanish passport) · Spanish (native), English (professional)
[alex.castillog33@gmail.com](mailto:alex.castillog33@gmail.com) · [github.com/pcbeingused333](https://github.com/pcbeingused333) · [linkedin.com/in/alexcastillogonzalez](https://www.linkedin.com/in/alexcastillogonzalez) · [portfolio-alexgonzalez33.vercel.app](https://portfolio-alexgonzalez33.vercel.app)

---

## Summary

Software developer working across Python, TypeScript and Ruby on Rails. I ship through a
pipeline of AI coding agents that I designed and run: it finds real bugs in open-source
projects, reproduces them, fixes them with a test that fails before the fix, and puts every
change through an independent review before it is published. I also build end to end —
Python services with their own test suites, Next.js front ends, AWS infrastructure in
Terraform with CI/CD on GitHub Actions. Earlier: fullstack Rails at TECNOBIT, teaching at
Le Wagon, and a business I founded and ran on my own in Toronto.

---

## Skills

**Backend** — Python · pytest · asyncio · Ruby on Rails · PostgreSQL · REST APIs

**Web** — TypeScript · JavaScript · Next.js · React · Tailwind · HTML/CSS

**Infra & tooling** — AWS (Lambda, DynamoDB, ECR, IAM) · Terraform · Docker · CI/CD with
GitHub Actions · Vercel · Git (GitHub, GitLab)

**AI-assisted engineering** — coding agents (Claude Code, Codex, opencode) · review gates ·
LLM APIs (Anthropic, OpenAI, Gemini), streaming and tool calls

---

## Experience

### Open-source engineering with an agent pipeline — Designer & operator · Remote
**Aug 2026 – present**

- Designed and run a pipeline of coding agents with fixed roles: find a bug users hit,
  reproduce it, fix it with a failing-first test, pass an independent review, then answer
  the maintainers' review. I decide where it works and set the quality bar it must clear.
- **Haystack** ([#12662](https://github.com/deepset-ai/haystack/pull/12662)): the async path
  had drifted from the sync one — no concurrency limit on embedding calls, an `asyncio.Lock`
  shared across event loops. 18 merged across deepset's framework
  ([write-up](https://portfolio-alexgonzalez33.vercel.app/writing/haystack-async-concurrency)).
- **LiteLLM** ([#44795](https://github.com/BerriAI/litellm/pull/44795)): a streamed Vertex AI
  call cost less than the same call non-streamed, because the stream was priced without its
  region. Both modes now price the same way.
- **LLM Tornado** ([#205](https://github.com/lofcz/LLMTornado/pull/205), C#): three parallel
  tool calls ran six times because each block end re-yielded every call. 99 merged there.
- In total, 1,659 merged pull requests across 394 projects (82% of those decided, checked 2026-11-22), all
  searchable in the [merge log](https://portfolio-alexgonzalez33.vercel.app).

### Churrería Calderón — Founder & owner-operator · Toronto, Canada
**Sep 2025 – Jul 2026** *(business closed July 2026)*

- Moved my business from Spain to Toronto on my own: lease, imported machinery, registration
  and permits. Ran it with no hires — production, customers, purchasing, cash, compliance —
  and built its website with an AI chat widget for customer questions.

### Family churrería business — Manager · Catalonia, Spain
**2023 – Aug 2025** · mainly summer seasons

- Managed production, service, purchasing and cash; took it from a trailer to fixed premises.

### TECNOBIT (Grupo Oesía) — Fullstack Developer · Valdepeñas, Spain
**Aug 2022 – Nov 2022** · On-site, then **Le Wagon** — part-time programming teacher (Oct 2022)

- Shipped features into a long-running internal Rails application in a team of five: Ruby
  routines loading JSON files and **Jira API** data into PostgreSQL with multi-stage
  validation, and role-dependent views.

---

## Projects

**[tanda](https://github.com/pcbeingused333/tanda)** — runs a fleet of coding agents around
one SQLite queue, with a review gate and a local dashboard. Python 3.11+, no dependencies, MIT.

**[llm-drift-lint](https://github.com/pcbeingused333/llm-drift-lint)** — a Python linter for
LLM SDK calls that break when providers change; every rule comes from a bug fixed upstream.

---

## Education

**Le Wagon** — Fullstack Web Development bootcamp, 2022. Self-directed study since.
