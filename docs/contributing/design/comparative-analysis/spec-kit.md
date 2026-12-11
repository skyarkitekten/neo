# Neo vs Spec Kit

Back to [comparative analysis](../comparative-analysis.md).

> **Snapshot:** `github/spec-kit` at commit `c6a4c18f1d01a8bec241c618eb6dfea952508744`. **FACT** identifies retrieved template, documentation, and test content; **INFERENCE** identifies comparisons and proposals derived from it. No workflow or head-to-head evaluation was run here.

## 1. Comparison — what is the same or similar

- **FACT** — Spec Kit's `clarify` asks bounded questions and saves answers into the spec; a spike may skip it with a warning [S4]. Neo requires human agreement on feature intent and task decomposition [N1]. **INFERENCE** — both resolve ambiguity before delegation; Spec Kit's opt-out does not imply an equivalent waiver in Neo.
- **FACT** — `plan` reports unresolved constitution-gate violations as errors, and `analyze` treats constitution conflicts as critical [S3, S5]. Neo also names required entry criteria and owners [N1]. **INFERENCE** — both specify gates; calling Spec Kit's entire workflow advisory would misrepresent these commands.
- **FACT** — `taskstoissues` turns tasks into issues on the current remote, de-duplicating by task ID [S9]. **FACT** — Neo's task is an issue or story ([process-flow.md:63-95](../../../concepts/process-flow.md)) [N1]. **INFERENCE** — both end up with issues as the unit of delegated work [S9, N1].
- **FACT** — The bug extension requires a reproduction command, exit status, and excerpt; verdicts distinguish verified, partial, and failed, with not-run checks visible [S8]. Neo's Technical Engineer accepts issue-based bugs and refactors [N2]. **INFERENCE** — both accommodate fixes, but accepting a bug issue is not the same as a dedicated evidence-producing bug workflow.

## 2. Contrast — goals, process, and tooling

| Dimension | Spec Kit (FACT) | Neo (FACT) | Reading (INFERENCE) |
| --- | --- | --- | --- |
| Goal | Specification as the source of intent; "implementation is evidence ... not a replacement source of intent" [S1] | Move teams from spec-driven toward verification, with human feature verification and a target value verdict ([process-flow.md:153-247](../../../concepts/process-flow.md)) [N1] | Spec Kit centers the spec and what must agree with it; Neo asks whether the built feature is right and valuable. |
| Process | `converge` treats spec.md, plan.md and tasks.md as the sole source of intent and ONLY appends convergence tasks, no spec, plan or code rewrite [S2]; teams may change the intended contract explicitly [S1] | Recorded rejection routed mis-built to coding, mis-specified to spec, both to spec first [N1] | Both separate fixing code from changing intent. Spec Kit appends tasks; Neo routes to the owning stage. |
| Tooling | Agent command templates, extension hooks, optional issue export; `analyze` is read-only, and tests check hook-error wording [S3, S9-S11] | Named specialist agents, issue-as-task, desktop-host orchestration, draft-PR handoff [N1, N2] | Different orchestration units: commands manipulating related artifacts versus agent roles carrying tasks between loops. A template-wording test is not a runtime evaluation. |
| Authority / proof | Persistence strategy is team-chosen; intended contract changes must be explicit [S1]. Bug verification records what was actually reproduced [S8] | Machine criteria per task, human verification per feature, human merge; value settlement is target design [N1] | Both can challenge implementation and revise intent. Neo more explicitly distinguishes task conformance, human feature judgment, and production value. |

## 3. Where Neo is ahead

Scoped to explicit design, not outcomes.

- **Task-native issue, no competing task spec (INFERENCE from S1, S9, N1).** Spec Kit's tasks.md is a source of intent that `taskstoissues` copies into issues, which creates two representations to keep aligned. Neo's task is the issue itself ([process-flow.md:63-95](../../../concepts/process-flow.md)). This is a smaller drift surface, not immunity to drift, and no measured result is offered.
- **Separate human feature verification and value fit (INFERENCE).** Spec Kit's bug workflow proves a reproduction [S8]. Neo's design adds a human non-prod feature verification, then a production value verdict that does not block ([process-flow.md:205-247](../../../concepts/process-flow.md)) [N1]. The value verdict is `[target]`, not shipped.
- **Failure diagnosis contract (INFERENCE).** Neo names a destination per cause ([process-flow.md:153-188](../../../concepts/process-flow.md)). This is not a claim that Spec Kit cannot revise the spec, since it allows explicit contract changes [S1]; it is a claim about how explicit the routing is in the files read.
- **Not established.** Spec Kit has no PRD-to-value chain in the files read, but whole-repo absence is not claimed; for example, `taskstoissues` does not itself create a PR [S9], and nothing says the repo lacks one. No winner is claimed.

## 4. Features to reference or adopt

Candidates only; none are approved. Neo's human review and merge policy stays.

| Mechanism | Candidate | Neo fit | Verification experiment / guardrail |
| --- | --- | --- | --- |
| Read-only cross-artifact analysis [S3] | Adopt | Check PRD, feature, and task-set consistency before task-set approval | Seed a contradiction. **Go** if analysis reports it without changing artifacts; **stop** if it silently edits or misses the seed. A coherent spec still needs outcome verification. |
| Bounded clarification, with answers persisted [S4] | Adapt | Feature-authoring questions before human sign-off | Seed an ambiguity with a human-resolved answer. **Go** if it is recorded in the authoritative artifact and downstream tasks use it; **stop** if the agent invents the answer. Do not import an opt-out from Neo's current sign-off rules. |
| Evidence-shaped bug report: command, exit status, excerpt, status vocabulary [S8] | Adapt | Issue-based bugs accepted by the Technical Engineer [N2] | Run two bug issues, one fixed and one not reproducible. **Go** if a reviewer can tell verified from not-run at a glance; **stop** if not-run is ever treated as pass. |
| Append-only convergence [S2] | Reference | Report implementation divergence without rewriting accepted intent | Introduce a divergence. **Go** if corrective work is proposed and routed for the required human approval; **stop** if new scope starts executing automatically. Re-sign a changed feature before re-decomposition. |

## Sources and limits

All peer locators are raw files at the pinned commit, fetched by researcher `spec-kit-evidence`. Where no quote appears the claim is the researcher's summary.

- [S1] [docs/concepts/spec-persistence.md](https://raw.githubusercontent.com/github/spec-kit/c6a4c18f1d01a8bec241c618eb6dfea952508744/docs/concepts/spec-persistence.md), lines 8, 15-30 — "implementation is evidence ... not a replacement source of intent".
- [S2] [templates/commands/converge.md](https://raw.githubusercontent.com/github/spec-kit/c6a4c18f1d01a8bec241c618eb6dfea952508744/templates/commands/converge.md) — spec.md, plan.md and tasks.md as sole source of intent; append only.
- [S3] [templates/commands/analyze.md](https://raw.githubusercontent.com/github/spec-kit/c6a4c18f1d01a8bec241c618eb6dfea952508744/templates/commands/analyze.md) — "STRICTLY READ-ONLY".
- [S4] [templates/commands/clarify.md](https://raw.githubusercontent.com/github/spec-kit/c6a4c18f1d01a8bec241c618eb6dfea952508744/templates/commands/clarify.md) (summary); [S5] [templates/commands/plan.md](https://raw.githubusercontent.com/github/spec-kit/c6a4c18f1d01a8bec241c618eb6dfea952508744/templates/commands/plan.md) — constitution gate ERROR (summary).
- [S8] [extensions/bug/commands/speckit.bug.test.md](https://raw.githubusercontent.com/github/spec-kit/c6a4c18f1d01a8bec241c618eb6dfea952508744/extensions/bug/commands/speckit.bug.test.md) — "Do not over-claim".
- [S9] [extensions/github/commands/speckit.github.taskstoissues.md](https://raw.githubusercontent.com/github/spec-kit/c6a4c18f1d01a8bec241c618eb6dfea952508744/extensions/github/commands/speckit.github.taskstoissues.md) — current remote only, task-ID dedup (summary).
- [S10] [extensions/README.md](https://raw.githubusercontent.com/github/spec-kit/c6a4c18f1d01a8bec241c618eb6dfea952508744/extensions/README.md); [S11] [tests/test_command_template_hooks.py](https://raw.githubusercontent.com/github/spec-kit/c6a4c18f1d01a8bec241c618eb6dfea952508744/tests/test_command_template_hooks.py) — mandatory hook wording (summary).
- [N1] [process-flow.md](../../../concepts/process-flow.md), lines cited inline. [N2] [neo.technical-engineer.agent.md](../../../../plugins/neo-core/agents/neo.technical-engineer.agent.md), lines 3, 87, 98.

**Limits.** Only the gate excerpt of `implement.md` was read. Hook invocation requirements are in the templates [S3]; [S11] tests their error-reporting wording, not agent compliance. The issue-export command's scope does not establish the absence of PR support elsewhere. Neo's downstream verification remains target design.
