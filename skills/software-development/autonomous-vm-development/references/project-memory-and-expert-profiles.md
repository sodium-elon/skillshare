# Project Memory and Expert Profiles

Use this reference when John wants Hermes to behave like a durable coding expert with project-specific memory and specialist subagents.

## Core pattern

Do not stuff full project knowledge into Hermes profile memory. Hermes memory is small and always injected; use it only for compact index facts. Store real project memory on disk where every relevant profile can read it.

Recommended shape:

```text
/home/john/agent-state/projects/<project-slug>/
  project.md
  conventions.md
  decisions.md
  examples.md
  open-questions.md
  links.md
```

In each repo, add or maintain an `AGENTS.md` that points to the project memory directory and names the files to read before coding.

## Multi-profile coder setup

Use named Hermes profiles for durable experts:

- `coder` — software-engineering orchestrator; reads project memory and decomposes work.
- `coder-frontend` — React/TanStack/Next.js, UX, accessibility, browser verification.
- `coder-backend` — APIs, databases, reliability, tests, infra.
- `coder-reviewer` — code review, simplification, security and test gaps.

Use `delegate_task` only for short-lived subtasks whose answer immediately returns to the parent context. Use Kanban for durable named worker profiles, audit trails, human comments, restarts, and multi-step engineering pipelines.

## Project overlap

For overlapping projects, link rather than duplicate:

```text
/home/john/agent-state/projects/new-app/examples.md

Useful references:
- /home/john/agent-state/projects/old-app/conventions.md
- /home/john/code/old-app/AGENTS.md
- /home/john/code/old-app/src/components/Button.tsx
```

Before reusing patterns, read the referenced memory and examples. Do not assume two projects share dependencies or conventions just because one is an example for the other.

## Shared non-code data

Some durable data belongs outside project folders, especially data used by more than one profile. Example:

```text
/home/john/agent-state/health/garmin.sqlite
```

`coder` may inspect or build software around that database; a separate domain profile such as `sports` should own interpretation and recurring ingestion/reporting. Keep raw measurements and history in SQLite/files, not Hermes memory.
