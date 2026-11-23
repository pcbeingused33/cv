# Alex Castillo González

**Desarrollador de Software · Python / TypeScript / Ruby on Rails**

Santo Domingo, República Dominicana — UTC−4 · Remoto · Contratista independiente (pasaporte español) · Español (nativo), inglés (profesional)
[alex.castillog33@gmail.com](mailto:alex.castillog33@gmail.com) · [github.com/pcbeingused333](https://github.com/pcbeingused333) · [linkedin.com/in/alexcastillogonzalez](https://www.linkedin.com/in/alexcastillogonzalez) · [portfolio-alexgonzalez33.vercel.app](https://portfolio-alexgonzalez33.vercel.app)

---

## Resumen

Desarrollador de software con Python, TypeScript y Ruby on Rails. Trabajo con un pipeline de
agentes de programación con IA que diseñé y opero: encuentra errores reales en proyectos de
código abierto, los reproduce, los corrige con un test que falla antes del arreglo y pasa
cada cambio por una revisión independiente antes de publicarlo. También construyo de principio
a fin: servicios en Python con su batería de tests, front ends en Next.js e infraestructura
en AWS con Terraform y CI/CD en GitHub Actions. Antes: fullstack Rails en TECNOBIT, profesor
en Le Wagon y un negocio que fundé y llevé yo solo en Toronto.

---

## Competencias

**Backend** — Python · pytest · asyncio · Ruby on Rails · PostgreSQL · APIs REST

**Web** — TypeScript · JavaScript · Next.js · React · Tailwind · HTML/CSS

**Infraestructura y herramientas** — AWS (Lambda, DynamoDB, ECR, IAM) · Terraform · Docker ·
CI/CD con GitHub Actions · Vercel · Git (GitHub, GitLab)

**Ingeniería asistida por IA** — agentes de programación (Claude Code, Codex, opencode) ·
revisión independiente · APIs de LLM (Anthropic, OpenAI, Gemini), streaming y tool calls

---

## Experiencia

### Ingeniería open source con un pipeline de agentes — Diseñador y operador · Remoto
**Ago 2026 – actualidad**

- Diseñé y opero un pipeline de agentes de programación con roles fijos: encontrar un error
  que sufren los usuarios, reproducirlo, corregirlo con un test que falla primero, pasar una
  revisión independiente y responder a la revisión de los mantenedores. Yo decido dónde
  trabaja y el nivel de calidad que debe superar.
- **Haystack** ([#12662](https://github.com/deepset-ai/haystack/pull/12662)): la ruta async
  se había desviado de la síncrona: sin límite de concurrencia en las llamadas de embeddings
  y un `asyncio.Lock` compartido entre event loops. 18 PRs fusionados en el framework de deepset
  ([artículo](https://portfolio-alexgonzalez33.vercel.app/writing/haystack-async-concurrency)).
- **LiteLLM** ([#44795](https://github.com/BerriAI/litellm/pull/44795)): una llamada en
  streaming a Vertex AI costaba menos que la misma sin streaming, porque el stream se
  tarifaba sin su región. Ahora ambos modos se tarifan igual.
- **LLM Tornado** ([#205](https://github.com/lofcz/LLMTornado/pull/205), C#): tres tool calls
  en paralelo se ejecutaban seis veces porque cada fin de bloque volvía a emitir todas. 99
  PRs fusionados en ese repositorio.
- En total, 1.659 pull requests fusionados en 394 proyectos (el 82 % de los resueltos, comprobado el 22-11-2026),
  consultables en el [merge log](https://portfolio-alexgonzalez33.vercel.app).

### Churrería Calderón — Fundador y único operador · Toronto, Canadá
**Sep 2025 – Jul 2026** *(negocio cerrado en julio de 2026)*

- Trasladé mi negocio de España a Toronto por mi cuenta: alquiler, importación de maquinaria,
  registro y permisos. Lo llevé sin empleados (producción, clientes, compras, caja y
  normativa) y construí su web con un chat de IA para las preguntas de los clientes.

### Churrería familiar — Encargado · Cataluña, España
**2023 – Ago 2025** · sobre todo temporadas de verano

- Gestioné producción, servicio, compras y caja; la pasé de un remolque a un local fijo.

### TECNOBIT (Grupo Oesía) — Desarrollador Fullstack · Valdepeñas, España
**Ago 2022 – Nov 2022** · Presencial; además **Le Wagon** — profesor de programación a tiempo parcial (oct 2022)

- Entregué funcionalidades en una aplicación interna Rails de larga vida, en un equipo de
  cinco: rutinas Ruby que cargaban archivos JSON y datos de la **API de Jira** en PostgreSQL
  con validación en varias fases, y vistas según el rol del usuario.

---

## Proyectos

**[tanda](https://github.com/pcbeingused333/tanda)** — ejecuta una flota de agentes de
programación alrededor de una cola SQLite, con revisión obligatoria y un panel local.
Python 3.11+, sin dependencias, MIT.

**[llm-drift-lint](https://github.com/pcbeingused333/llm-drift-lint)** — linter en Python
para llamadas a SDK de LLM que se rompen cuando cambia el proveedor; cada regla sale de un
error corregido upstream.

---

## Formación

**Le Wagon** — bootcamp de desarrollo web fullstack, 2022. Formación autodidacta desde entonces.
