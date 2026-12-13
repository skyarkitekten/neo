# Using Neo

For the **operator** — usually the **Business Engineer (BE)** — driving the crew through the
Specification loop. Assumes Neo is already installed (see
[installing-neo.md](./installing-neo.md)). Terms in **bold** are in the
[glossary](../../glossary.md).

> **Status:** the Product loop (problem → PRD) and the Specification loop (PRD → Feature → Task)
> are `[live]` and interactive. The Coding
> loop that would then carry a Task to a draft PR autonomously is `[target]`; today the
> orchestrator and worker agents exist, but you drive the spec work hands-on with the BE at the
> gates. See [getting-started.md](../getting-started.md#whats-live-vs-target).

## The agents you'll invoke

| Agent (picker name) | Role | You invoke it? |
| --- | --- | --- |
| **Neo Product Engineer** (`product.engineer`) | Orchestrator for the Product loop — drives research → lenses → synthesis → **PRD** | Yes — if you need a PRD |
| **Neo Product Researcher / Product Coach / Design Thinking Facilitator / Systems Thinking Facilitator** | Product-loop workers: research fan-out, then the viability, desirability, and feasibility lenses | No — the Product Engineer wires them |
| **Neo Business Engineer** (`business-engineer`) | Orchestrator for the Specification loop — segments the PRD, runs Feature Agent and Task Planner for each segment, files the approved tasks, then spawns one session per task | Yes — if you want the loop driven rather than driving it by hand |
| **Neo Feature Agent** (`feature-agent`) | Drafts a **Feature** — What/Why/KPIs/verification — from a PRD segment, with you | Yes |
| **Neo Task Planner** (`task-planner`) | Splits a signed feature into **Tasks**, with you | Yes |
| **Neo Technical Engineer** (`technical-engineer`) | Orchestrator — takes a Task (issue/story) and drives research → plan → implement → review → draft PR | Yes |
| **Neo Researcher / Implementation Planner / Code Writer / Code Reviewer** | Coding-loop workers the orchestrator delegates to | No — the orchestrator wires them |

The workers are deliberately sharp and single-purpose; they don't know each other or the whole
spec. The orchestrator (and you) wire them together.

> **Neo Business Engineer needs the Copilot desktop app.** Spawning sessions is a desktop-app
> capability; in a bare terminal those tools don't exist and the agent will tell you so and stop
> after filing the tasks. Also **select it as your session agent** rather than asking another agent
> to delegate to it — session tools aren't passed down to a sub-agent two levels deep
> ([copilot-cli#3293](https://github.com/github/copilot-cli/issues/3293)).

The Product agents ship in the optional `neo-product` plugin. If it isn't installed they won't
appear in the picker — see [installing-neo.md](./installing-neo.md).

## Step 0 — Produce a PRD

The Specification loop starts from a **PRD/requirements segment**. If you already have one, skip
to step 1.

If you don't, select **Neo Product Engineer** in a Copilot desktop project session and give it the
problem or opportunity — not a solution. It fans out Product Researchers and runs the **viability**,
**desirability**, and **feasibility** lenses in separate coordinated sessions. Each lens can ask you
questions in its own session; answer there or in the Product Engineer chat if the app shows the
same question there. The lenses report findings back without sharing their full conversations.
Product Engineer synthesizes those findings and brings the finished PRD into your workspace.

You decide whether to proceed at synthesis, then **accept the PRD** at the end. That acceptance is
[Boundary 0](../../concepts/process-flow.md#boundary-0--product--specification) — the PRD is the
artifact that crosses it, and it's what you segment in step 1.

For discovery that spans sessions, work on a **parent feature branch** owned by the Product Engineer.
Optionally open a draft PR for the parent branch to make progress visible. Look in
`docs/design/<topic>/<topic>-ledger.md` for current status, decisions, open questions, and the next
action. Each phase gate is a checkpoint. Each completed Design Thinking or Systems Thinking activity
produces a separate checkpoint PR targeting the **parent feature branch**, not `main`. Review and
merge those PRs there; the Product Engineer integrates their handoffs into the parent ledger. A
checkpoint awaiting review stays pending, even if the facilitation activity itself is complete.

On desktop, the Product Engineer can start each facilitator in its own worktree. In bare Copilot CLI,
use a separate worktree checked out on a new sub-branch from the pushed parent, start the facilitator
there with the topic, parent branch, checkpoint ID, and assigned activity, then pass the checkpoint PR
URL back to the Product Engineer. Different people can run different activity branches without
editing the parent ledger. If Copilot asks to read activity references from a plugin installed
outside the worktree, grant access to those plugin files so the facilitator can follow the
checkpoint procedure.

After a phase gate or completed facilitation activity, start a fresh Product Engineer session **on
the parent feature branch** at its latest checkpoint, not a worktree based on `main`. For example:

> Resume `<topic>` from `docs/design/<topic>/<topic>-ledger.md` on `<parent-feature-branch>`.
> Read the ledger first. Tell me the current status, open or deferred questions, and next action
> before continuing. Don't re-ask settled questions.

The PRD stays a draft until every standing ledger requirement is addressed in the PRD or explicitly
waived by a human.

The loop is **upstream of**, not a replacement for, `feature-agent` and `task-planner`. It answers
*what should exist, and why*; the Specification loop answers *what to build*.

Without desktop session tools, Product Engineer can hand you a scoped assignment to run with a
lens you select directly. A directly selected lens asks and reports in its own chat.

## The Specification loop, step by step

This is the part that's `[live]`. It is **interactive and human-gated** — never autonomous — because
a bad split poisons everything downstream.

You can run the three steps below yourself, invoking each agent in turn, or hand the whole loop to
**Neo Business Engineer**, which sequences them for you. Either way the gates are identical: the
orchestrator drafts, sequences, and spawns, but **you sign the feature and you approve the task
set**. It cannot sign for you.

1. **PRD → Feature.** Invoke **Neo Feature Agent** with a PRD/requirements segment — from step 0,
   or one you already had. It drafts
   **What**, **Why**, optional **KPIs**, and **verification steps**, working with you. It stops at a
   **BE-signed feature** — it does not decompose tasks. Entry to *ready-to-work* requires What + Why
   + verification steps **and** your sign-off. If you can't verify it, it can't ship.

2. **Feature → Tasks.** Invoke **Neo Task Planner** on the signed feature. It proposes a breakdown,
   surfaces its uncertainty, and converges with you. Default to **logical chunks (vertical slices)**,
   not stack layers. Each Task is sized to **≈ one PR** and carries **validation criteria** that are
   machine-checkable. "Done" is a **BE-approved** task set, not an agent-emitted one.

3. **Task → draft PR** `[target for full autonomy]`. Invoke **Neo Technical Engineer** with a Task
   (filed as a GitHub Issue or Azure DevOps story). It branches from the spec (`feat/<issue-id>-<short-name>`),
   then runs research → plan → implement → review and opens a **draft** PR linked to the spec. It
   pauses twice for you: **`/fleet`** before research and planning, and **`/rubber-duck`** on the plan
   before implementation. Findings loop back to the writer until the reviewer approves. All work stays
   on that feature branch; it never commits to `main` and never merges.

   Occasionally a Task turns out not to fit in one reviewable PR. When that happens the Technical
   Engineer will tell you and **stack** it: one child session per layer, built bottom-to-top, each
   PR based on the one below. That's the exception — the default contract is still one Task, one
   draft PR — and like the Business Engineer's fan-out it needs the desktop app.

**Running the loop with Neo Business Engineer.** Invoke it with a PRD (or a single segment). It
proposes a segmentation, then for each segment runs the Feature Agent and stops for your sign-off,
runs the Task Planner and stops for your approval of the *set*, files each approved task as its
carrier issue, and spawns one session per task running the Technical Engineer — in parallel where
tasks are independent, stacked where one depends on another. It approves each child's plan, steers
them, and reports back every task, issue, branch, and draft PR.

## Your job at the gates

Neo puts the human where judgment is irreplaceable and lets machines handle the rest:

- **Author proof when you define the unit.** Verification steps at feature time; validation criteria
  at task time. Don't retrofit them.
- **Own the decomposition.** The task split is a conversation, not a hand-off. Push back when the
  planner is unsure.
- **Verify features yourself.** Verification is human judgment against the business contract;
  validation (tests + agents) is the machine's job against the spec. See
  [architecture.md § The core rule](../../concepts/architecture.md#the-core-rule).

## What "well-formed work" looks like

Before you file a Task for the orchestrator, make sure it meets the handoff bar — one feature of
origin, one-PR sizing, machine-checkable validation criteria. That's its own page:
[filing-work.md](./filing-work.md).

## Tuning the crew

If runs feel off, log them and read the per-agent stats to fix the weakest prompt — see
[../contributing/guides/observability.md](../../contribute/guides/observability.md). That's a
contributor-flavored task, but operators running many features find it worth it.
