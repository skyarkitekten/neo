# Comparative Analysis — Neo vs. Superpowers, agent-skills, and Matt Pocock's skills

Why this document exists: three public "skills for coding agents" collections dominate the space
Neo works in. This document puts Neo next to them, names what Neo does that they don't, and lists
what Neo should borrow. Like [framework-gap-analysis.md](./framework-gap-analysis.md), it explains
the *why* and records a moving target at one point in time. It is not a contract. The live GitHub
backlog decides what gets worked on.

| Short name       | Repository                                                                    | Snapshot          |
| ---------------- | ----------------------------------------------------------------------------- | ----------------- |
| **Neo**          | [skyarkitekten/neo](https://github.com/skyarkitekten/neo)                     | `neo-core` 2.3.0  |
| **Superpowers**  | [obra/superpowers](https://github.com/obra/superpowers)                       | v7.0.0            |
| **agent-skills** | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills)         | v0.6.12           |
| **Pocock**       | [mattpocock/skills](https://github.com/mattpocock/skills)                     | v1.3.1            |

**Method and evidence.** Everything here was gathered on 2026-10-11 from each repository's live
contents (`gh api`, raw file fetches) and the GitHub REST API, following the
`neo-evidence-standard` skill. Counts and quotes are `FACT` as of that date. Comparisons and
judgments (positioning, "stronger/weaker", recommendations) are `INFERENCE` drawn from those facts.
agent-skills publishes its own comparison of itself, Superpowers, and Pocock
([`docs/comparison.md`](https://github.com/addyosmani/agent-skills/blob/main/docs/comparison.md)).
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

---

## 3. Where Neo is distinctive (do not regress)

These are things none of the three peers does (`INFERENCE` from the surveyed contents):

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
     separates verification from validation.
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
| C10 | **Adoption and bus factor.** 2 stars, 1 contributor. | agent-skills (79 contributors) | GitHub API |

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

**Do not borrow:**

- **Superpowers' "1% chance → MUST invoke" bootstrap.** It conflicts with Neo's explicit
  orchestrator entry points and adds a session-start hook. After #95, Neo avoids registering
  hooks that can affect every tool call.
- **Pocock's "no process ownership" stance.** Neo's whole bet is that the boundaries are where
  the value is.

---

## 6. Sources (retrieved 2026-10-11)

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

Star and fork counts are copied from the GitHub REST API exactly as returned. They change weekly,
so don't use them for anything beyond rough scale.
