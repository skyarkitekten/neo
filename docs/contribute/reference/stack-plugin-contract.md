# Stack Plugin Contract — the core/stack split

Terms in **bold** are defined in the [glossary](../../glossary.md).

This is the **normative** design for how Neo is decomposed into distributable plugins: what
`neo-core` owns, what a loop plugin (`neo-product`) or a stack plugin (`neo-react`,
`neo-dotnet`, …) adds, and the contract between them. It governs *which tier a rule belongs to*
and *how stack skills are discovered at runtime*.

It is the companion to [`plugin-contract.md`](./plugin-contract.md), which owns the mechanical
shape — folder layout, manifest fields, `neo-` naming. This doc owns the *split*: the tiers, the
late-binding rule, and the skill-description discovery format. When the two overlap, the
mechanical facts (paths, manifest keys) are `plugin-contract.md`'s; the design rationale is here.

> **Copilot-only (issue #34).** Neo ships for GitHub Copilot CLI only. The dual-harness design
> that first motivated this split — a Claude Code mirror, dual manifests, a `validate-mirrors.py`
> check — was dropped. The pre-#34 reasoning, including the executed migration plan, was removed
> along with the archive doc that captured it. This document is the live contract.

---

## Decisions

| # | Decision |
| --- | --- |
| 1 | **Monorepo.** One repo, one marketplace, many plugins. |
| 2 | **`neo-core` is the baseline; loop plugins and stack plugins are additive.** Every project installs `neo-core`. A **loop plugin** (`neo-product`, `neo-verification`) adds a whole loop; a **stack plugin** (`neo-react`, `neo-dotnet`, …) adds tech-specific skills. Both are opt-in. |
| 3 | **Stacks are generally skills, but not restricted to skills.** The IP is the harness; skills are what plug into it. |
| 4 | **Many stack skills will be sourced from third-party OSS**, not authored here. |
| 5 | **`master-control` stays in the repo and is not deployed.** It is the authoring prompt for building Neo, not a runtime agent. |

Example installs:

```
all projects          neo-core
projects 1, 2, 5      neo-core + neo-react + neo-dotnet
projects 3, 4         neo-core + neo-python + neo-agent-framework
project 6             neo-core + neo-rust
teams doing discovery neo-core + neo-product        (add a loop, not a stack)
teams gating on proof neo-core + neo-verification   (add a loop, not a stack)
```

---

## The three tiers

Every rule in the system belongs to exactly one tier. A rule living one tier away from where it
belongs is the repo's characteristic defect.

| Tier | Owns | Ships as | Varies by |
| --- | --- | --- | --- |
| **Process** | Loops, roles, proof mechanisms, orchestration, observability | `neo-core`, plus a **loop plugin** per optional loop (`neo-product`) | Which loops you run — never the stack or the project |
| **Technology** | How to build, test, and review in a given stack | `neo-react`, `neo-dotnet`, … | Stack |
| **Project** | Layout, exact commands, integration mode, gotchas, path-scoped rules | Consuming repo's `AGENTS.md` + `.github/instructions/` | Project |

**Test for placement:** if it changes when you switch stacks, it isn't core. If it changes when
you switch projects within the same stack, it isn't the stack plugin either — it belongs in the
consuming repo's `AGENTS.md`.

### Loop plugins

The tier answers *what a rule is about*; packaging answers *what you install*. Those are separate
axes, and the Process tier is the one place they come apart.

A **loop plugin** is Process-tier content — loops, roles, orchestration, observability — packaged
separately because the loop itself is optional. `neo-product` is the first: teams that already
have a PRD don't need the Product loop, so making every installer carry it would be dead weight.
`neo-verification` is the second: evidence-gated verification is opt-in while it is a preview.
What a loop plugin ships is still identical everywhere it *is* installed; only *whether* you run
that loop varies.

This is a packaging split, not a tier split. A loop plugin is still bound by every Process-tier
rule: it is stack-agnostic, it ships no `AGENTS.md`, and its content must not vary by project. If
something in a loop plugin would change per stack or per project, it is in the wrong tier and the
placement test above still applies unchanged.

The mechanical shape of a loop plugin is no different from any other — same folder layout, same
manifests, same hook contract, all owned by
[`plugin-contract.md`](./plugin-contract.md).

**The project tier is the consumer's obligation.** `neo-core` ships no `AGENTS.md` and no template
for one — Neo ships capability, not scaffolding. Every project installing `neo-core` must author
its own, because the core agents treat it as the source of truth for commands, layout, and style.
Without it the crew does not error — it runs, and the build-and-test gate self-corrects against
nothing. **This failure is silent**, so `neo-core` must state the requirement at install time
rather than assume it.

The same holds for **instruction files** (`.github/instructions/*.instructions.md`), and for them it
is not a choice: Copilot discovers instruction files by *location*, and a plugin's install directory
is not one of the discovery locations, so they **cannot** ship in a plugin at all. See
[`plugin-contract.md`](./plugin-contract.md) § 1. They are authored into the consuming repo, by the
same route that repo gets its `AGENTS.md`.

---

## What ships

| Artifact | Ships in | Notes |
| --- | --- | --- |
| `business-engineer` (orchestrator) | `neo-core` | Specification-loop orchestrator; needs the Copilot desktop app |
| `technical-engineer` (orchestrator) | `neo-core` | Coding-loop orchestrator |
| `researcher` | `neo-core` | |
| `implementation-planner` | `neo-core` | |
| `code-writer` | `neo-core` | Selects stack skills by description, never a hardcoded list |
| `code-reviewer` | `neo-core` | Same |
| `feature-agent` | `neo-core` | |
| `task-planner` | `neo-core` | |
| `neo-evidence-standard` skill | `neo-core` | Duplicated into `neo-product` and `neo-verification` — a plugin cannot reference files outside its own directory |
| `neo-plain-language` skill | `neo-core` | Duplicated into `neo-product` and `neo-verification`, for the same reason |
| `neo-feature-authoring` skill | `neo-core` | |
| `neo-task-authoring` skill | `neo-core` | |
| `product.engineer` (orchestrator) | `neo-product` | Entry point for the Product loop |
| `product.researcher` | `neo-product` | Fanned out in parallel by the orchestrator |
| `product.coach` | `neo-product` | Viability lens |
| `design.thinking` | `neo-product` | Desirability lens |
| `systems.thinking` | `neo-product` | Feasibility lens |
| `neo-product-requirements` skill | `neo-product` | Owns the PRD artifact and template |
| `neo-design-thinking` skill | `neo-product` | |
| `neo-systems-thinking` skill | `neo-product` | |
| `neo-evidence-standard` skill | `neo-product` | Copy of `neo-core`'s; keep every copy in step |
| `neo-plain-language` skill | `neo-product` | Copy of `neo-core`'s; keep every copy in step |
| `verification-loop` (orchestrator) | `neo-verification` | Entry point for the Verification loop; standalone, not yet handed work by `neo-core` |
| `validator` | `neo-verification` | Independent, read-only falsification; delegated to only by `verification-loop` |
| `neo-verification-template` skill | `neo-verification` | Owns the verification plan and case matrix |
| `neo-evidence-manifest` skill | `neo-verification` | Owns the proof rule, risk tiers, and evidence manifest |
| `neo-evidence-standard` skill | `neo-verification` | Copy of `neo-core`'s; keep every copy in step |
| `neo-plain-language` skill | `neo-verification` | Copy of `neo-core`'s; keep every copy in step |
| `guard-locked-checks.{sh,ps1}` | `neo-verification` | Opt-in `preToolUse` lock guard, shipped unregistered |
| Lifecycle hooks + `log-event.{sh,ps1}` | `neo-core`, `neo-product`, `neo-verification` | Duplicated, not shared — a plugin cannot reference files outside its own directory |
| `enforce-guardrails.{sh,ps1}` | `neo-core`, `neo-product` | Opt-in `preToolUse` guardrail scripts, shipped unregistered; duplicated like the logger |
| `analyze_agent_logs.py` | `neo-core` | Analyzes logs the core hooks emit — ships with them |
| **`master-control`** | **nothing** | Dev-time only |
| Stack skills (React, xUnit, Bicep, …) | `neo-<stack>` | Mostly not yet authored |

---

## master-control is not a runtime agent

`master-control` authors agents, skills, instruction files, hooks, and `AGENTS.md` files. It
participates in none of the loops — it is the prompt used to *build* Neo. It lives at the
repo root (`.github/agents/neo.master-control.agent.md`), which Copilot CLI auto-discovers for
anyone working *inside* this repo, while the plugin's agent path points at
`plugins/neo-core/agents/`. So it is visible to Neo developers and invisible to
installers, with no exclusion mechanism to maintain: a role is shipped iff its file lives under a
`plugins/*/` tree.

The repo file is the **canonical** authoring prompt. If it is mirrored anywhere else (e.g. a
Claude project's custom instructions), that copy is regenerated from the repo file, never the
reverse — versioned, reviewable, and diffable wins.

---

## Stack plugin contract

### Skills-first, but not skills-only

A stack plugin ships skills by default. It **may** ship more when a stack genuinely requires it
(decision 3). But treat a stack that wants its own *agent* as a signal, not a routine extension:
the loop shape is the IP, and a stack-specific agent means either the core role is mis-specified
or the work belongs in a skill. Require a written justification in the plugin's README before
adding one. Loops stay the same across stacks; that invariant is what makes `neo-core` worth
having.

### The late-binding rule

`neo-core` agents **cannot name stack skills** — the stack may not be installed. They must select
skills by *description matching*, never by name. `code-writer` states the correct rule:

> If a skill exists for the framework, library, or file type you're touching, prefer it over
> improvising. If none matches, proceed with the conventions in `AGENTS.md`.

Core agents therefore carry no hardcoded stack-skill lists.

### Skill description format — the discovery contract

Late binding puts the entire discovery burden on stack-skill descriptions. Skills load by
progressive disclosure: the agent sees only `name` + `description` until something matches. A
stack skill with a vague description **silently never loads**, and the coder improvises while
appearing to work correctly. This failure is undetectable at runtime, so it is the one to design
against.

Every stack skill must:

1. **Open with "Use when…"** — phrase as trigger conditions, not a capability description.
2. **Name concrete file triggers** — extensions (`.tsx`, `.csproj`, `.bicep`), and directory or
   filename conventions where they exist.
3. **Name the technology explicitly** — framework, library, and runtime by the names that appear
   in a task description.
4. **State the phase it serves** — implement, test, or review. Build-time skills (React, Angular,
   Web API, Bicep) are distinct from test-time skills (xUnit, Playwright); the description must
   make that distinction discoverable.
5. **Not overload** — one capability per skill, so the description stays sharp. A skill covering
   "React and testing and deployment" triggers wrongly in all three cases.

Bad: `React skill — helps with React code.`
Good: `Use when writing or reviewing React components — .tsx/.jsx files, hooks, component state,
props, or context. Implementation-phase skill; see the testing skill for component tests.`

This format is intended to ship as a `neo-stack-skill-authoring` skill in `neo-core` (planned,
not yet authored), so the contract becomes enforceable by the same mechanism as
`neo-task-authoring` and `neo-feature-authoring`. It cannot
be a shared file stack plugins import — [no cross-plugin file references](./plugin-contract.md#1-plugin-folder-shape)
means the core↔stack contract has to be documentation plus an in-core skill, not a shared schema.

### Skill naming

`neo-` naming is owned by [`plugin-contract.md` § 4](./plugin-contract.md#4-neo--naming). The
design reason it matters here:

| Skill origin | Name | Example |
| --- | --- | --- |
| **Authored by Neo** | `neo-` prefix | `neo-task-authoring`, `neo-react-components` |
| **Vendored from another plugin** | Keep the upstream name unchanged | `react-hooks` |

Bare skill names resolve by precedence, and Copilot ranks plugin skills near the **bottom** of its
load order — every project-local and personal skill location outranks them. So an unprefixed
`react` skill in `neo-react` is **silently shadowed** by any same-named skill in the consuming
repo: no error, no warning, and the agent loads someone else's instructions while appearing to
work. The `neo-` prefix costs nothing (core agents select by description, not name) and buys
shadowing protection.

Vendored skills keep their upstream name to preserve provenance — renaming diverges them from
upstream and turns re-syncing into a manual diff. Accept the collision risk explicitly and record
it in the skill's `PROVENANCE.md`; rename a specific skill only if it proves collision-prone in
practice.

### Third-party skill sourcing

Many stack skills are vendored rather than authored here (decision 4).

**Scope: other coding-agent plugins only** — `SKILL.md` files and their bundled `scripts/`,
`references/`, `assets/`. Not general OSS libraries, application code, or anything that becomes a
runtime dependency. Neo vendors *instructions*, not software. A `SKILL.md` is still a copyrighted
work.

**Provenance.** Every vendored skill carries a `PROVENANCE.md` recording: upstream repo URL,
license, version or commit SHA, date vendored, and **every local modification made**. Without the
last field, no one can tell Neo's adaptations from upstream behavior, and re-syncing becomes
guesswork.

**License compatibility.** Neo is MIT; vendoring is redistribution, so the upstream license must
permit it:

| License | Vendor? |
| --- | --- |
| MIT, Apache-2.0, BSD, CC0, CC-BY | Yes — with attribution as the license requires |
| CC-BY-SA, GPL family | No — copyleft terms conflict with MIT redistribution |
| Non-commercial (CC-BY-NC) | No — clients are commercial |
| No license stated | No — absence of a license means no grant of rights |

The last row catches the common case: a useful `SKILL.md` in an unlicensed GitHub repo is **not**
free to vendor. Ask upstream or write your own.

**Staleness.** A vendored skill is a fork the moment it lands and goes stale silently. Decide a
re-sync cadence per skill and record it in `PROVENANCE.md`.

**Alternative: reference, don't vendor.** Where an upstream skill is well-maintained and separately
installable, the stack plugin can document it as a recommended companion install rather than
copying it — avoiding the staleness and licensing burden at the cost of a multi-step install.
Prefer this where the upstream is healthy.

---

## Open questions

**Who authors the consuming repo's project-tier files?** With `master-control` undeployed, no
shipped artifact writes the consuming repo's `AGENTS.md` or its `.github/instructions/` — yet
`neo-core` depends on `AGENTS.md` for commands, layout, and the integration mode, and instruction
files have no other possible home. Options: (a) the Neo team runs `master-control` during client
onboarding as a service; (b) `neo-core` ships a thin setup skill that interviews the user and
writes both; (c) they're documented as a manual prerequisite. Option (b) is the only one that
scales, since a plugin can ship a skill that *writes into the working repo* even though it cannot
ship the files themselves.

**Stack plugin ↔ core version compatibility.** `neo-react` will assume core agent roles and skill
contracts that may change. Copilot's plugin entry fields (`name`, `source`, `version`, `agents`,
`skills`, `hooks`, `mcpServers`, `lspServers`, `strict`) include no dependency field, so a
`neo-react` requires `neo-core >= x` constraint is likely a documented convention plus a runtime
check, not a manifest feature. To confirm.
