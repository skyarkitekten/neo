# Neo docs

The design record and manual for the **Neo Agentic SDLC**. Pick the section that matches your goal.

> **Status key:** `[live]` — built today · `[target]` — end-state design, not yet built. See
> [getting-started.md § What's live vs. target](./use/getting-started.md#whats-live-vs-target).

## Shared core — read first

- [`glossary.md`](./glossary.md) — the canonical vocabulary. Everything assumes these terms.
- [`concepts/architecture.md`](./concepts/architecture.md) — what Neo is: task = spec, the four
  loops, the verify/validate rule.
- [`concepts/process-flow.md`](./concepts/process-flow.md) — loop boundaries, integration modes,
  KPI settlement.

## How to use Neo

For people running Neo in their own repo.

- [`use/getting-started.md`](./use/getting-started.md) — start here: what Neo is, what's live, the
  quickest path in.
- [`use/guides/installing-neo.md`](./use/guides/installing-neo.md) — install `neo-core`, fix a
  blocked install, write your project's `AGENTS.md`, pick an integration mode, add a loop or stack.
- [`use/guides/using-neo.md`](./use/guides/using-neo.md) — produce a PRD with the Product loop, then
  drive the crew through the Specification loop.
- [`use/guides/filing-work.md`](./use/guides/filing-work.md) — what a well-formed Feature and Task
  look like before they enter the pipeline.

## How to contribute to Neo

For people changing Neo itself: agents, skills, hooks, and the plugin contracts.

- [`contribute/README.md`](./contribute/README.md) — the contributor hub and owner table.
- **Contracts** — [`contribute/reference/`](./contribute/reference/): plugin shape, core/stack
  split, task-handoff schema, hook contract.
- **Guides** — [`contribute/guides/`](./contribute/guides/): agent authoring, observability,
  enforcement, git cleanup.
- **Design rationale** — [`contribute/design/`](./contribute/design/): framework gap analysis,
  verification loop.
- **System design** — [`design/`](./design/): system boundaries and stocks-and-flows models.

## The one rule

**Define a thing once, in its owning doc, and link to it.** Don't restate.

| Topic | Owner |
| --- | --- |
| Vocabulary / term definitions | [`glossary.md`](./glossary.md) |
| What Neo is, the loops, the core rule | [`concepts/architecture.md`](./concepts/architecture.md) |
| Loop boundaries, integration modes, KPI settlement | [`concepts/process-flow.md`](./concepts/process-flow.md) |
| Which `tools:` aliases the Copilot CLI actually resolves | [`contribute/guides/agent-authoring-reference.md`](./contribute/guides/agent-authoring-reference.md) |
| Evidence discipline — retrieval, citations, FACT/INFERENCE/RECALL labels | the `neo-evidence-standard` skill, shipped in both plugins |
| Plain language — names instead of codes, which codes stay | the `neo-plain-language` skill, shipped in every plugin |

Repo-level layout, checks, and guardrails for working on Neo itself live in the root
[`AGENTS.md`](../AGENTS.md). None of `docs/` ships in a plugin.
