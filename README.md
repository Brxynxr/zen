# Developer Agent Skills & Antigravity Plugin (Zen 3.0)

Repositorio centralizado de habilidades (**21 Skills**), **Hooks deterministas**, **Reglas globales** y servidores **MCP** para asistentes de IA basados en agentes (**Antigravity**, **OpenCode**, **Claude Code**, **Cursor** y herramientas compatibles con `.agents/skills`).

---

## 🚀 Instalación Rápida

### Requisitos previos
* `git`, `node`, `npx` y `python3` (necesario para ejecutar los hooks nativos de `hooks.json`).

### Instalación Remota (En cualquier computador nuevo)

```bash
curl -fsSL https://raw.githubusercontent.com/Brxynxr/zen/main/install.sh | bash
```

### Instalación Local

```bash
cd ~/.agents-zen   # o tu carpeta clonada
./install.sh
```

El instalador crea enlaces simbólicos y sincroniza de forma no destructiva:
- **`~/.gemini/config/plugins/zen/`**: Plugin Nativo de Antigravity (`plugin.json`, `hooks.json`, `hooks/`, `rules/AGENTS.md`, `skills/`).
- **`~/.agents/skills/`**: Estándar abierto para OpenCode, Cursor y Codex.
- **`~/.claude/skills/`**: Soporte para Claude Code.
- **`~/.gemini/config/mcp_config.json`**, **`~/.config/opencode/opencode.json`** (`mcp.servers`) y **`~/.cursor/mcp.json`**: Servidores MCP locales.

### Desinstalación

Para remover limpiamente el plugin nativo y los enlaces simbólicos sin afectar tus datos:
```bash
./uninstall.sh   # o bien: ./install.sh --uninstall
```

---

## 🛡️ Hooks Deterministas y Reglas Globales (`hooks.json` + `rules/AGENTS.md`)

En **Zen 3.0**, las reglas críticas no dependen solo de la memoria del modelo; se aplican por código mediante el ciclo de vida nativo de Antigravity:

| Hook / Archivo | Evento | Función |
| :--- | :--- | :--- |
| [`hooks/session-probe.py`](./hooks/session-probe.py) | `SessionStart` | Detecta en <1s el stack (`Node`, `Python`, `Rust`, `Go`, `Docker`), gestor de paquetes, rama Git y `AGENTS.md`. Silencioso fuera de repositorios. |
| [`hooks/guard-secrets.py`](./hooks/guard-secrets.py) | `PreToolUse` (`write_file\|edit_file`) | Pide confirmación antes de modificar `.env`, `.git/`, `.ssh/`, `.aws/credentials`, `.npmrc` o llaves privadas (`.pem`, `.key`, `id_rsa`/`id_ed25519`/`id_dsa`). |
| [`hooks/guard-commands.py`](./hooks/guard-commands.py) | `PreToolUse` (`run_command`) | Fuerza confirmación ante comandos destructivos (`rm -rf`, `git push --force`, `git reset --hard`, `docker volume rm`, `docker compose down -v`, `mkfs`, `dd`). |
| [`rules/AGENTS.md`](./rules/AGENTS.md) | Plugin activo | Reglas base globales (rutas por contexto, autonomía en dos velocidades, capacidades nativas y leyes de hierro). |

---

## 🔌 5 Servidores MCP Integrados (Cero API Keys)

El repositorio incluye [`mcp_config.json`](./mcp_config.json) con servidores locales que operan sin claves de API externas:

| Servidor MCP | Paquete npm | Función |
| :--- | :--- | :--- |
| **`docker`** | `@alisaitteke/docker-mcp` | Inspección de contenedores locales, logs en tiempo real, healthchecks y validación de `compose.yaml` *(requiere demonio Docker activo)*. |
| **`context7`** | `@upstash/context7-mcp` | Consulta en vivo de documentación oficial y ejemplos vigentes para librerías y frameworks modernos. |
| **`playwright`** | `@playwright/mcp@latest` | Control de navegador headless/headed para navegar, inspeccionar Accessibility Tree, consola y capturar pantallas E2E. |
| **`memory`** | `@modelcontextprotocol/server-memory` | Persistencia estructurada entre sesiones (`UserPreference`, `ProjectLesson`, `AntiPattern`). |
| **`sequential-thinking`** | `@modelcontextprotocol/server-sequential-thinking` | Razonamiento reflexivo dinámico por pasos para arquitecturas complejas y refactors profundos. |

---

## 🏛️ Los 5 Dominios de Ingeniería de Zen 3.0

Zen 3.0 organiza **1 orquestador (`zen`) + 20 skills de dominio** (además de enrutar tareas de sistema Linux/Omarchy a `omarchy`, `omarchy-app` o `diagnose-crash` cuando no hay proyecto activo):

```text
                                 ┌─────────────────┐
                                 │    👑 ZEN 3.0   │
                                 │  (Orquestador)  │
                                 └────────┬────────┘
        ┌──────────────┬──────────────────┼──────────────────┬──────────────┐
        ▼              ▼                  ▼                  ▼              ▼
  [ 🏛️ PLAN ]    [ 🎨 FRONTEND ]    [ ⚙️ BACKEND ]     [ 🐳 DEVOPS ]    [ 🛡️ CALIDAD ]
```

### 1. 🏛️ Estrategia, Arquitectura & Planificación
* **[`project-planning`](./skills/project-planning/SKILL.md)**: Filtro *Tech Lead* con `ask_question`, prototipos con `generative_ui` / Mermaid y planes ejecutables en **Artifacts** (`Proceed`) o `docs/plans/`.
* **[`clean-architecture`](./skills/clean-architecture/SKILL.md)**: SOLID, Domain-Driven Design (DDD), desacoplamiento de frameworks y ADRs en `docs/adr/`.
* **[`session-handoff`](./skills/session-handoff/SKILL.md)**: Resumen estructurado del estado de sesión en `docs/sessions/` para retomar sin perder contexto.

### 2. 🎨 Frontend & Experiencia de Usuario
* **[`vercel-react-best-practices`](./skills/vercel-react-best-practices/SKILL.md)** *(Oficial Vercel Labs)*: Reglas de rendimiento, React 19, Server Components y optimización de renderizado.
* **[`frontend-design`](./skills/frontend-design/SKILL.md)**: Directrices estéticas intencionales (paletas, tipografía y layout distintivo evitando plantillas genéricas de IA).
* **[`webapp-testing`](./skills/webapp-testing/SKILL.md)**: Pruebas visuales e interacción en vivo con el subagente `browser`, `playwright` MCP y scripts Python de respaldo.
* **[`web-quality-audit`](./skills/web-quality-audit/SKILL.md)** *(Oficial Google Chrome)*: Auditoría de Core Web Vitals (LCP, INP, CLS), accesibilidad WCAG 2.2 y SEO técnico.

### 3. ⚙️ Backend, APIs & Persistencia de Datos
* **[`supabase-postgres-best-practices`](./skills/supabase-postgres-best-practices/SKILL.md)** *(Oficial Supabase)*: Diseño de esquemas Postgres, indexación (B-tree/GIN), Row-Level Security y optimización de queries.
* **[`database-migrations-safety`](./skills/database-migrations-safety/SKILL.md)**: Patrón *Expand & Contract*, migraciones zero-downtime y `CREATE INDEX CONCURRENTLY`.
* **[`resilient-error-handling`](./skills/resilient-error-handling/SKILL.md)**: RFC 7807 (problem details), circuit breakers, timeouts, reintentos con backoff exponencial y logs estructurados.

### 4. 🐳 DevOps, Docker & Control de Versiones
* **[`docker-build-strategies`](./skills/docker-build-strategies/SKILL.md)** *(Oficial Docker Inc.)*: Builds multi-etapa, caché de capas, usuarios no-root y `.dockerignore` estricto.
* **[`docker-compose-patterns`](./skills/docker-compose-patterns/SKILL.md)** *(Oficial Docker Inc.)*: Orquestación con `compose.yaml`, `healthchecks` reales, `service_healthy` y volúmenes persistentes.
* **[`docker-destructive-guardrails`](./skills/docker-destructive-guardrails/SKILL.md)** *(Oficial Docker Inc.)*: Cinturón de seguridad contra `docker system prune` o borrado accidental de volúmenes.
* **[`ci-cd-pipelines`](./skills/ci-cd-pipelines/SKILL.md)**: GitHub Actions y GitLab CI resilientes con caché de dependencias y secretos protegidos.
* **[`using-git-worktrees`](./skills/using-git-worktrees/SKILL.md)**: Aislamiento nativo de subagentes (`Workspace: "share"` / `"branch"`) con respaldo manual de `git worktree`.

### 5. 🛡️ Calidad, Confiabilidad & Seguridad
* **[`test-driven-development`](./skills/test-driven-development/SKILL.md)**: Metodología Red-Green-Refactor, *seams* públicos y pruebas verticales.
* **[`systematic-debugging`](./skills/systematic-debugging/SKILL.md)**: Rastreo de causa raíz en 4 fases antes de cualquier parche.
* **[`secure-coding-owasp`](./skills/secure-coding-owasp/SKILL.md)**: Prevención activa de vulnerabilidades OWASP Top 10 (SQLi, XSS, auth, fuga de secretos).
* **[`quality-gate`](./skills/quality-gate/SKILL.md)**: Filtro previo al commit con [`diff-hygiene.sh`](./skills/quality-gate/scripts/diff-hygiene.sh), revisión independiente (*Builder + Verifier*) y verificación `exit code 0`.
* **[`subagent-driven-development`](./skills/subagent-driven-development/SKILL.md)**: Orquestación con `define_subagent` / `invoke_subagent`, `run_workflow`, `/swarm` y roster de especialistas por proyecto (`frontend-engineer`, `backend-engineer`, `db-architect`, `qa-verifier`, `security-reviewer`).

---

## ⚡ Filosofía Zen 3.0

1. **Enrutamiento Contextual (3 Modos):** Saludo conciso (2-3 líneas), Modo OS/Omarchy fuera de código, y Modo Proyecto (Greenfield o Protocolo Brownfield/Legacy con tests de caracterización).
2. **Autonomía en Dos Velocidades:**
   * *Velocidad Estratégica (Consultiva):* En decisiones irreversibles (DB, auth, refactors mayores, `git commit`/`push`), presenta 2+ alternativas y espera aprobación.
   * *Velocidad de Ejecución (Autónoma):* En planes aprobados, TDD y debugging, avanza continuamente actualizando `update_steps`.
3. **Evidencia antes de Afirmaciones:** Ninguna tarea se da por terminada sin correr tests, build y `diff-hygiene.sh` con `exit code 0`.
4. **Reglas por Proyecto (`AGENTS.md` opcional):** Si inicias un repositorio multi-sesión sin reglas locales, puedes generar un `AGENTS.md` desde [`skills/zen/references/AGENTS-TEMPLATE.md`](./skills/zen/references/AGENTS-TEMPLATE.md).
