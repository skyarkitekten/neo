# Comparative Analysis — Neo vs. Superpowers, agent-skills, Pocock's skills, spec-kit, and hve-core

Why this document exists: Neo works in a space shared by two kinds of public project. Three are
"skills for coding agents" collections. The other two are spec-driven or standards-driven
toolkits, closer to Neo's own process focus. This document puts Neo next to all five, names what
Neo does that they don't, and lists what Neo should borrow. Like
[framework-gap-analysis.md](./framework-gap-analysis.md), it explains the *why* and records a
moving target at one point in time. It is not a contract. The live GitHub backlog decides what
gets worked on.

| Short name       | Repository                                                                    | Snapshot                                  |
| ---------------- | ----------------------------------------------------------------------------- | ----------------------------------------- |
| **Neo**          | [skyarkitekten/neo](https://github.com/skyarkitekten/neo)                     | `neo-core` 2.3.0                          |
| **Superpowers**  | [obra/superpowers](https://github.com/obra/superpowers)                       | v7.0.0                                    |
| **agent-skills** | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills)         | v0.6.12                                   |
| **Pocock**       | [mattpocock/skills](https://github.com/mattpocock/skills)                     | v1.3.1                                    |
| **spec-kit**     | [github/spec-kit](https://github.com/github/spec-kit)                         | v1.2.1                                    |
| **hve-core**     | [microsoft/hve-core](https://github.com/microsoft/hve-core)                   | 3.2.2 stable; v3.3.101 prerelease (below) |

**Method and evidence.** Everything here was gathered from each repository's live contents
(`gh api`, raw file fetches) and the GitHub REST API, following the `neo-evidence-standard`
skill. The first three peers were read on 2026-10-11. spec-kit and hve-core were read on
2026-10-11 by two research agents, and the figures used here were re-fetched on 2026-10-16
(see [§7](#7-caveats-and-conflicting-figures)). Counts and quotes are `FACT` as of their date.
Comparisons and judgments (positioning, "stronger/weaker", recommendations) are `INFERENCE`
drawn from those facts. agent-skills publishes its own comparison of itself, Superpowers, and
Pocock ([`docs/comparison.md`](https://github.com/addyosmani/agent-skills/blob/main/docs/comparison.md)).
This document uses it as a cross-check, not as a source to copy.

---

## TL;DR

The three peers are **skill libraries**. Each is a catalog of `SKILL.md` disciplines that runs on
any agent harness. Neo is an **agent crew with a process model**: named orchestrator agents,
specialist sub-agents, human gates at fixed points, and a hierarchy that runs PRD → Feature →
Task → PR, with skills playing a supporting role.

- **Neo is unique in three ways.** It covers product discovery before the spec, it has an
  explicit Feature/Task hierarchy with human-owned gates, and its evidence discipline is a
  shipped contract.
- **Neo is behind the peers in five ways.** It runs on one harness, it has no behavioral evals,
  it ships no TDD, debugging, or verification skills, it doesn't use anti-rationalization tables,
  and it has very little adoption.

The two process-focused peers are a closer match. **spec-kit** is a portable spec-driven
development toolkit that works with about 40 coding agents. **hve-core** is a large, heavily
validated catalog of Microsoft's engineering standards and planning agents. Against them, Neo has
the strongest design for the checkpoints between its loops and for proving that a feature
delivered value. It also has the least live coverage and the smallest reach.

```mermaid
quadrantChart
    title Positioning (INFERENCE — qualitative)
    x-axis Narrow lifecycle --> Broad lifecycle
    y-axis Human-gated --> Autonomous
    quadrant-1 Broad + autonomous
    quadrant-2 Narrow + autonomous
    quadrant-3 Narrow + gated
    quadrant-4 Broad + gated
    Superpowers: [0.35, 0.85]
    Pocock: [0.55, 0.5]
    agent-skills: [0.8, 0.4]
    spec-kit: [0.6, 0.45]
    hve-core: [0.9, 0.3]
    Neo: [0.75, 0.15]
```

---

## 1. At a glance

| Dimension | **Neo** | **Superpowers** | **agent-skills** | **Pocock** |
| --- | --- | --- | --- | --- |
| Self-description | "concept-to-spec-to-PR multi-agent coding system for GitHub Copilot CLI" | "complete software development methodology for your coding agents" | "Production-grade engineering skills for AI coding agents" | "Skills For Real Engineers… not vibe coding" |
| Primary unit | **Agents** (13) + skills (6 unique) | **Skills** (15) | **Skills** (25) + personas (4) + commands (9) | **Skills** (27 promoted, 38 total) |
| Organizing principle | Loops and boundaries: Product → Specification → Coding (→ Verification `[target]`) | One linear inner loop: brainstorm → worktree → plan → execute → review → finish | SDLC phases: Define → Plan → Build → Verify → Review → Ship | A composable toolbox. The chain is suggested, not enforced |
| Harnesses | **Copilot only**. Session spawning needs the Copilot desktop app | ~16 (Claude Code, Codex, Cursor, Copilot CLI, Gemini, Devin, Droid, Grok, Kimi, OpenCode, Pi, Qwen, Hermes, Muse, Antigravity…) | ~12 + `npx skills` (70+ agents) | Claude Code, Codex, Copilot, Gemini + `npx skills` |
| Human posture | **Gate-heavy**: BE signs features, approves task sets, and owns PRs. `/fleet` and `/rubber-duck` gates are mandatory | **Autonomous**: "Do not pause to check in…" Only four stop conditions | A checkpoint per phase. `/build auto` runs the whole plan after one approval | Heavy grilling up front, then mixed. Tickets are tagged HITL/AFK |
| End state | Draft PR per task. Never merges | Merge, PR, keep, or discard (`finishing-a-development-branch`) | `/ship` go/no-go with launch checklist | Draft PR (`implement-spec`, `pr`) |
| Skill/agent testing | Static validator (754 lines) + manual live-load check + weekly agentic docs audit | Plugin tests + pressure-test methodology + live-LLM evals ("Quorum", separate repo) | **3-tier evals in CI** (structure, routing, behavior) | `claude plugin validate`. No behavioral evals |
| Commits / contributors | 177 / 1 | 684 / 37 | ~677 / 79 | ~545 / ~1 human |
| Stars | 2 | 297,712 | 105,004 | 286,148 |
| License | MIT | MIT | MIT | MIT |

### Spec-driven and standards peers

|  | **Neo** | **spec-kit** | **hve-core** |
| --- | --- | --- | --- |
| Core idea | The spec is a means; human verification of the feature is the point. Specs are written at task size. | The spec is the source of truth that code is generated from. | "AI carries the rules, humans keep the judgment." |
| How it's built | Teams of agents, each led by an orchestrator agent | One agent running a sequence of prompt templates (`/specify`, `/clarify`, `/plan`, `/tasks`, `/analyze`, `/implement`, …), plus a separate workflow engine | A catalog: 64 agents, 59 instruction files, and 87 skills under `.github/` |
| Tools it runs in | Copilot CLI only; spawning one session per task needs the desktop app | 42 agent integration packages in source | VS Code extension and Copilot CLI |
| Link to issue trackers | The task *is* the GitHub Issue or Azure DevOps story; one draft PR per task | Optional `github` extension turns tasks into issues (`/taskstoissues`); it doesn't open PRs | `backlog-manager` agent covers Azure DevOps, GitHub, and Jira |
| Hooks | Ships logging hooks | Hooks run per extension | Hook format is defined, but no `hooks.json` is shipped |
| Checks on the framework itself | `validate-plugins.py` | ruff/pytest on three OSes; checks that its bash, PowerShell, and Python scripts behave alike | Many lint targets (including a cold-start prompt-budget lint), Vally behavioral tests of agents, CodeQL, OpenSSF Scorecard and Best Practices badges |
| Maturity | 2 stars, about 3 months old | 141,565 stars, 312 contributors, v1.2.1 | 1,529 stars, 98 contributors, 3.2.2 stable; calls itself "a source of patterns and learning rather than a stable platform" |

---

## 2. Each peer, in brief

### Superpowers (obra)

- **What it is.** A methodology that loads itself. A `SessionStart` hook injects
  `using-superpowers`, which says: "If you think there is even a 1% chance a skill might apply…
  you ABSOLUTELY MUST invoke the skill."
- **Its pipeline.** `brainstorming` → `using-git-worktrees` → `writing-plans` (tasks of 2–5
  minutes each, with exact paths and code) → `subagent-driven-development` (a fresh implementer
  per task, a spec-plus-quality review per task, then a whole-branch review) →
  `finishing-a-development-branch`.
- **How it runs.** It is built to run for hours. Instead of stopping to ask, it decides on its
  own and records each decision in a ledger: "Ruling: <what> — <why> — <what it costs if wrong>".
- **How it writes skills.** `writing-skills` (681 lines) applies TDD to the skills themselves:
  write a pressure scenario, watch the agent fail without the skill, write the skill, then close
  the loopholes.
- **How it tests.** Live-LLM evals run in tmux against Claude Code, Codex, and Gemini.
- **How it handles failures.** `diagnosing-superpowers` reads a session transcript and produces
  a scrubbed bug report.
- **How it governs contributions.** Strict. `AGENTS.md` cites a 94% PR rejection rate, requires
  contributors to disclose their model and harness, and requires PRs to target `dev`.
- **Weak spots.** It only covers the inner loop: no security, performance, deployment, or
  product discovery. It also carries the most ceremony for small changes.

### agent-skills (Addy Osmani)

- **What it is.** The whole product lifecycle as 25 skills, with a meta-skill router
  (`using-agent-skills`).
- **How it's used.** Nine slash commands (`/spec`, `/plan`, `/build`, `/test`, `/review`,
  `/ship`, …). Four reviewer personas (code, security, test, web-perf) run in parallel and merge
  in `/ship`.
- **Orchestration rule.** "The user (or a slash command) is the orchestrator. Personas do not
  invoke other personas."
- **What every skill must include.** A **Common Rationalizations** table (excuse → rebuttal),
  **Red Flags**, and an evidence-based **Verification** checklist.
- **Enforced limits.** The linter caps `SKILL.md` at 500 lines and descriptions at 1,024
  characters.
- **Its main differentiator: three tiers of evals.**
  - **Tier 1** checks structure.
  - **Tier 2** checks routing. It uses deterministic TF-IDF trigger/collision checks and runs in
    CI with `--min-rank1 95`.
  - **Tier 3** grades behavior. It runs a headless `claude` session and grades the trace.
  - Every skill must ship an eval case. A **rejection ledger** (`evals/skill-impact.md`) records
    proposals that failed their evals.
- **Weak spots.** Tier 2 matches words, not meaning. Its own data shows skills still fire
  unreliably. Several harness integrations are manual copy-paste. By its own admission, it has
  "less of a single opinionated 'run'".

### Pocock (Matt Pocock)

- **What it is.** One engineer's daily toolkit. It explicitly rejects frameworks that own the
  process: "they take away your control and make bugs in the process hard to resolve".
- **The core primitive is grilling.** The agent asks one question at a time, walks a design
  tree, and sends subagents to look up anything that has a factual answer.
- **The suggested chain.** `grill-with-docs` → `to-spec` → `to-tickets` (tracer-bullet slices
  with blocking edges) → `implement` / `implement-spec` (parallel implementers in worktrees plus
  a merger subagent) → `code-review` → `pr` → `retro`.
- **Who can invoke what.** Skills are split into user-invoked
  (`disable-model-invocation: true`) and model-invoked. No skill may call a user-invoked skill.
- **Large work.** `wayfinder` plans work that is too big for one session. It builds a map issue
  with typed decision tickets and a "fog of war" for work that can't be specified yet.
- **Code review.** It runs on two axes (Standards and Spec) as separate parallel subagents,
  reported side by side. Standards uses a fixed baseline of 12 Fowler smells.
- **Scope rules.** `SCOPE.md` and `.out-of-scope/*.md` record why proposals were rejected. New
  skills are closed: "If the behaviour composes from existing skills, it does not get a new one."
- **Weak spots.** No evals. One human maintainer. In practice it is Claude Code first. The
  `CONTRIBUTING.md` that a workflow links to doesn't exist.

### spec-kit (GitHub)

- **What it is.** A spec-driven development (SDD) toolkit. `specify init` writes a `.specify/`
  folder into the repo, and the spec becomes the source of truth that code is generated from.
- **Its pipeline.** One agent runs the command templates in order: a project **constitution**,
  then `/specify` → `/clarify` → `/plan` → `/tasks` → `/implement`, with `/analyze` and
  `/checklist` as quality passes. The unit of spec is a feature folder (`specs/###-feature/`).
- **Two commands worth noting.**
  - `/clarify` asks "up to 5 highly targeted clarification questions" and writes the answers
    back into the spec.
  - `/analyze` is a read-only consistency check across the spec, plan, and tasks.
- **Extensibility.** Five extensions in the core catalog (`agent-context`, `assess`, `bug`, `git`,
  `github`) and 182 entries in the community catalog, plus presets and workflow step packages.
  `assess` covers idea → go/kill; `bug` gives bugs their own lane.
- **How it tests itself.** ruff and pytest on three operating systems, and tests that its bash,
  PowerShell, and Python scripts behave the same.
- **Weak spots.** Gates are soft: the artifact chain is clear, but nothing stops a team from
  skipping a step. Its own docs name the main risk as "silent divergence" between `spec.md` and
  the lower-level artifacts (`docs/concepts/spec-persistence.md`). It has no PR step.

### hve-core (Microsoft)

- **What it is.** A large catalog that encodes engineering standards as reusable agents,
  instructions, and skills. Its README states the principle: "AI carries the rules, humans keep
  the judgment."
- **Its pipeline.** The RPI cycle (research → plan → implement → review) as `rpi-*` skills,
  with dated artifacts written to `.copilot-tracking/` so work can resume after the context is
  cleared.
- **Gates.** `rpi-plan-critique` assesses a plan independently, without editing it, and returns
  **Pass, Revise, or Blocked**. `rpi-review` grades findings by severity and routes follow-ups.
- **Upstream and tracker coverage.** `prd-builder`, `brd-builder`, design-thinking, and ADR
  agents sit before the spec. `backlog-manager` works with Azure DevOps, GitHub, and Jira.
- **How it tests itself.** Many lint and validation scripts, including
  `Test-AgentColdStartBudget.ps1`, which caps agent prompt size. Vally behavioral evals test
  what agents actually do. 14 skills ship their own `SECURITY.md`. It runs CodeQL and shows
  OpenSSF Scorecard and Best Practices badges.
- **Weak spots.** It defines a hook contract but ships no `hooks.json`. Version signals conflict
  (see [§7](#7-caveats-and-conflicting-figures)). It describes itself as "best treated as a source
  of patterns and learning rather than a stable platform, foundation, or production dependency."

---

## 3. Where Neo is distinctive (do not regress)

These are things none of the peers does (`INFERENCE` from the surveyed contents). Items 1–7 come
from the comparison with the skill libraries; items 8–12 from the comparison with spec-kit and
hve-core.

1. **A product loop before the spec.** `neo-product` runs a research fan-out and then three
   lenses: viability (Product Coach), desirability (Design Thinking), and feasibility/dynamics
   (Systems Thinking). The output is a **segmentable** PRD.
   - The nearest peers are agent-skills' `idea-refine`/`interview-me` and Pocock's grilling.
     Both clarify intent. Neither does market analysis or systems analysis.
2. **A Feature/Task hierarchy with human gates.**
   - Features are *verified* by humans. Tasks are *validated* by machines.
   - The BE owns Boundary 1 because "a bad split poisons everything downstream"
     ([process-flow.md](../../concepts/process-flow.md)).
   - Peers stop at spec → tickets (Pocock) or spec → plan (Superpowers, agent-skills). None
     separates verification from validation. spec-kit's `/checklist` tests the quality of the
     requirements, and hve-core's `rpi-review` tests conformance to the plan. Neither has a
     human verify the feature as a whole.
3. **Evidence discipline as a shipped contract.** `neo-evidence-standard` requires one of three
   labels on every claim: `FACT`, `INFERENCE`, or `RECALL — UNVERIFIED`. It adds the rule that
   "a URL you did not fetch is not a citation", and labels carry forward to every agent that uses
   the claim.
   - The peers have related ideas: agent-skills' `source-driven-development`, Pocock's `research`
     citations, and Superpowers' "evidence before assertions". None of them labels claims or
     carries labels from one agent to the next.
4. **The issue is the carrier, and one task maps to one draft PR.**
   - The task *is* the GitHub issue or Azure DevOps story.
   - The BE orchestrator spawns one child session per task, chaining sessions with
     `base_branch` when tasks depend on each other. Stacked PRs are used only when a plan can't
     be reviewed as one PR.
   - Pocock's `implement-spec` integrates everything on a single branch. Superpowers works
     inside one session.
5. **The validator checks the harness, not just the files.** `scripts/validate-plugins.py`
   catches failures where Copilot silently ignores something:
   - tool aliases that resolve to nothing (`search`, `web`, `github/*`);
   - host tools that aren't declared;
   - component paths that aren't declared (issue #81);
   - `preToolUse` hooks that fail closed (issue #95).

   None of the peers' validators checks whether the harness actually loads what was declared.
6. **Structured lifecycle logging.** Hooks on 8 events write JSONL, and
   `analyze_agent_logs.py` summarizes it. Superpowers' `diagnosing-superpowers` and Pocock's
   `retro` work from transcripts or memory after the fact, not from structured telemetry.
7. **A planned core/stack split.** `neo-core` stays language-agnostic. Stack plugins (React,
   TypeScript, …) will add skills that `code-writer` and `code-reviewer` pick by description. No
   peer formalizes this layering.
8. **Two fits, not one.** Neo checks whether the feature solved the problem *and* whether it
   delivered measurable value. KPI targets must be falsifiable before they are accepted, and
   internal line-of-business portfolios get a captive-population rule
   ([process-flow.md § The two fits](../../concepts/process-flow.md#the-two-fits)). Neither
   spec-kit nor hve-core has an equivalent.
9. **Every loop boundary is a contract.** Each one names its artifact, gate, owner, and what
   happens on rejection ([process-flow.md](../../concepts/process-flow.md)). spec-kit has an
   artifact chain with soft gates. hve-core's Pass/Revise/Blocked verdict applies to plans only.
10. **Failed verification is triaged.** A failure is classified as mis-built, mis-specified, or
    both, and the spec is fixed first
    ([neo-agentic-sdlc.md](../../design/system-boundaries/neo-agentic-sdlc.md)).
11. **Integration modes are tied to revert granularity.** Feature-branch squash versus tasks to
    main behind flags
    ([process-flow.md § Integration modes](../../concepts/process-flow.md#integration-modes)).
12. **No separate spec document to drift.** The tracker item *is* the spec, so there is nothing
    for spec-kit's "silent divergence" to happen to.

---

## 4. Where Neo lags (gaps)

| # | Gap | Who does it better | Evidence |
| --- | --- | --- | --- |
| C1 | **No behavioral evals.** Neo checks manifests and frontmatter but never runs an agent against a fixture to see whether it behaves. | agent-skills (3-tier, CI), Superpowers (pressure tests + Quorum) | agent-skills `evals/README.md`; Superpowers `docs/testing.md` |
| C2 | **No skills for engineering disciplines.** No TDD, debugging, verification-before-completion, or receiving-review skill. `code-writer` quality depends entirely on the consuming repo. Stack plugins (#16–#22) aren't built yet. | All three | Superpowers `test-driven-development`, `systematic-debugging`, `verification-before-completion`; Pocock `tdd`, `diagnosing-bugs` |
| C3 | **No anti-rationalization tables.** Neo's rules are written as imperatives. They don't anticipate the excuses an agent will use to skip them. | agent-skills (every skill), Superpowers (`using-superpowers`, SDD) | `skills/test-driven-development/SKILL.md` (agent-skills) |
| C4 | **Runs on one harness.** Copilot only, and spawning needs the desktop app. The peers support 4 to 16 harnesses, including Copilot CLI through a marketplace. | All three | Superpowers and Pocock README install sections |
| C5 | **Review is one-dimensional.** `code-reviewer` checks the unit against its acceptance criteria and style together. | Pocock (Standards vs. Spec as separate parallel subagents), Superpowers (spec compliance, then quality) | Pocock `code-review/SKILL.md` |
| C6 | **No autonomy dial.** Every task gets the `/fleet` and `/rubber-duck` gates, even trivial ones. | agent-skills `/build auto`, Superpowers "rulings, not stalls" | Neo `neo.technical-engineer.agent.md` § Rules |
| C7 | **No closed-loop diagnosis skill.** Neo collects logs but has no skill that turns them into a report or a fix. | Superpowers `diagnosing-superpowers`, Pocock `retro` | — |
| C8 | **No durable rejection record.** Decisions live in issues and design docs, but nothing records "proposals we turned down, and why". | agent-skills `evals/skill-impact.md`, Pocock `.out-of-scope/` | — |
| C9 | **Verification and deployment are `[target]`.** The loop ends at a draft PR. | agent-skills (`/ship`, launch checklists, observability) | Neo `process-flow.md` status column |
| C10 | **Adoption and bus factor.** 2 stars, 1 contributor. | agent-skills (79 contributors), spec-kit (312), hve-core (98) | GitHub API |
| C11 | **Nothing has run end to end.** Beyond C9, the Coding loop's internals and Boundary 2 are also `[target]`, and the end-to-end dry run (#23) is still open. | spec-kit, hve-core (shipped pipelines in use) | Neo `process-flow.md` status key |
| C12 | **No bug-fix or small-change lane.** Every change goes through PRD → Feature → Task. | spec-kit (`bug` extension) | spec-kit `extensions/bug/` |
| C13 | **No extension ecosystem.** The stack-plugin contract is designed, but no stack plugin exists. | spec-kit (5 core + 182 community extensions, presets) | spec-kit `extensions/catalog*.json` |
| C14 | **No security posture for the framework itself.** No threat models, CodeQL, or OpenSSF checks. | hve-core | hve-core `README.md` badges, `.github/codeql/`, skill `SECURITY.md` files |
| C15 | **Context lives only in the issue and the session.** Nothing durable records in-flight research or plans for resuming after the context is cleared. | hve-core (`.copilot-tracking/` dated artifacts) | hve-core `copilot-tracking.instructions.md` |

---

## 5. Recommendations — what to borrow

Ranked by leverage relative to cost (`INFERENCE`). Each would become an issue before any work
starts.

1. **Add Tier 1 and Tier 2 evals to `validate-plugins.py` (C1).**
   - Check routing for each agent `description` and each skill `description`: positive and
     negative trigger prompts, plus collision checks between descriptions. This is cheap and
     deterministic.
   - Then pressure-test `neo-evidence-standard` the way Superpowers does. Write a scenario where
     the agent is tempted to cite something it recalled, confirm it fails without the skill,
     and confirm it passes with it.
2. **Add Common Rationalizations and Red Flags sections (C3)** to `code-writer`, `code-reviewer`,
   `technical-engineer`, and `neo-evidence-standard`. The incident that `neo-evidence-standard`
   was written after is exactly what this format is meant to prevent.
3. **Ship stack-agnostic discipline skills in `neo-core` (C2).** Candidates:
   `neo-verification-before-completion`, `neo-tdd` (seam-based, after Pocock), and
   `neo-systematic-debugging`.
   - These are disciplines, not stack knowledge, so they belong in core under the
     [stack-plugin contract](../reference/stack-plugin-contract.md).
4. **Split code review into two axes (C5).** Run Spec (acceptance criteria) and Standards
   (repo conventions plus a fixed smell baseline) as two parallel `code-reviewer` calls, and
   report them unmerged.
5. **Add an autonomy gear (C6).** After the user approves `/rubber-duck`, allow a "run to draft
   PR" mode that records Superpowers-style rulings instead of stopping. Keep the human gates at
   Boundaries 0 and 1, where Neo's value lives.
6. **Add a `neo-diagnose` skill (C7)** that reads `.agent-logs/*.jsonl` through
   `analyze_agent_logs.py` and reports where time went, any repeated loops, and review stalls.
   Neo already collects better telemetry than its peers, so this mostly needs the skill on top.
7. **Add a rejection record (C8)**, for example `docs/contributing/design/out-of-scope.md`, to
   track decisions such as "no repo-root Claude tree" (#34) and "no shipped `preToolUse`" (#95).
8. **Make a deliberate harness decision (C4).** Copilot-only is a valid focus. Still, the skills
   that encode Neo's ideas (`neo-evidence-standard`, `neo-feature-authoring`,
   `neo-task-authoring`) are portable today. Publishing them as a standalone skill pack would
   carry Neo's ideas to other harnesses without porting the agent crew.
9. **Add a read-only consistency check (from spec-kit `/analyze`).** Cross-check the PRD,
   features, and tasks for gaps and contradictions before tasks are filed.
10. **Add a bounded clarifying-questions step (from spec-kit `/clarify`)** before feature
    sign-off, capped at about five questions.
11. **Add an independent plan critique (from hve-core `rpi-plan-critique`).** A reviewer that
    can't edit the plan returns Pass, Revise, or Blocked before `code-writer` starts.
12. **Make C1's evals behavioral per agent (from hve-core Vally).** For example: `task-planner`
    refuses to invent scope, and `researcher` labels recalled claims `RECALL — UNVERIFIED`.
13. **Add a cold-start prompt budget (from hve-core)** to `validate-plugins.py`, so agent prompts
    can't grow without anyone noticing.
14. **Run several reviewers over one diff (from hve-core).** This extends recommendation 4:
    compute the diff once and share it with each reviewer.

**Do not borrow:**

- **Superpowers' "1% chance → MUST invoke" bootstrap.** It conflicts with Neo's explicit
  orchestrator entry points and adds a session-start hook. After #95, Neo avoids registering
  hooks that can affect every tool call.
- **Pocock's "no process ownership" stance.** Neo's whole bet is that the boundaries are where
  the value is.
- **spec-kit's standalone spec document.** It is the source of the "silent divergence" risk that
  Neo's carrier rule avoids.

---

## 6. Sources

Retrieved 2026-10-11 unless marked otherwise.

- Neo: `AGENTS.md`, `README.md`, `plugins/*/plugin.json`, `plugins/neo-core/agents/neo.technical-engineer.agent.md`,
  `plugins/neo-core/skills/neo-evidence-standard/SKILL.md`, `docs/concepts/process-flow.md`, `scripts/validate-plugins.py`,
  `plugins/neo-core/hooks/hooks.json`; `gh repo view skyarkitekten/neo`.
- Superpowers: `README.md`, `AGENTS.md`, `docs/testing.md`, `hooks/hooks.json`, `.claude-plugin/plugin.json`,
  `skills/*/SKILL.md` (all 15), `git/trees/main?recursive=1`, `/contributors`, `/commits`, `/releases`, search API.
- agent-skills: `README.md`, `docs/comparison.md`, `docs/skill-anatomy.md`, `evals/README.md`, `CONTRIBUTING.md`,
  `references/orchestration-patterns.md`, `scripts/lib/skill-lint.js`, `.github/workflows/test-plugin-install.yml`,
  `.claude-plugin/*.json`; GitHub API metadata.
- Pocock: `README.md`, `SCOPE.md`, `AGENTS.md`, `.agents/invocation.md`, `.agents/install-block.md`,
  `.agents/adr/0002-ship-as-a-claude-code-plugin.md`, `.claude-plugin/plugin.json`, `skills/**/SKILL.md`,
  `.github/workflows/*`; GitHub API metadata.
- spec-kit (re-fetched 2026-10-16): `README.md`, `docs/concepts/spec-persistence.md`,
  `templates/commands/*.md`, `extensions/catalog.json`, `extensions/catalog.community.json`,
  `git/trees/main?recursive=1`, `/releases/latest`, `/contributors` (paginated).
- hve-core (re-fetched 2026-10-16): `README.md`, `plugin.json`,
  `.github/skills/rpi/rpi-plan-critique/SKILL.md`, `git/trees/main?recursive=1`, `/releases`,
  `/tags`, `/contributors` (paginated).

Star and fork counts are copied from the GitHub REST API exactly as returned. They change weekly,
so don't use them for anything beyond rough scale.

---

## 7. Caveats and conflicting figures

The spec-kit and hve-core comparison started from a write-up by two research agents
(2026-10-11). Re-fetching on 2026-10-16 changed several of its figures. This document uses the
re-fetched values.

| Figure | Research agents (2026-10-11) | Re-fetched (2026-10-16) |
| --- | --- | --- |
| spec-kit version | v1.1.3 | v1.2.1 (released 2026-10-16) |
| spec-kit contributors | 306 | 312 |
| spec-kit integrations | 38 in docs, 42 in source | 42 packages in source; the docs figure was not re-checked |
| spec-kit extensions | 181 | 182 community + 5 core |
| hve-core version | `plugin.json` 3.2.2 vs. tag v3.3.101 | Both true: 3.2.2 is the latest stable release; v3.3.101 is a prerelease (2026-04-25) |
| hve-core contributors | 30 | 98 (94 excluding bots) |
| hve-core agents / instructions / skills | 60 / 53 / 85 | 64 / 59 / 87 under `.github/` |
| hve-core threat models | "per-skill STRIDE models" | 14 skills ship a `SECURITY.md`; STRIDE lives in the `security-planning` skill |
