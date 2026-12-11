# Neo vs Matt Pocock's Skills

Back to [comparative analysis](../comparative-analysis.md).

> **Snapshot:** `mattpocock/skills` at commit `49dd158d1076134a641b33efb035946536778336`. **FACT** identifies retrieved prompt content; **INFERENCE** identifies comparisons and proposals derived from it. No behavioral or head-to-head evaluation was performed here.

## 1. Comparison — what is the same or similar

- **FACT** — The `grilling` skill walks the whole open-question frontier in rounds; the agent finds facts, the user owns decisions, and the user confirms shared understanding [S3]. **FACT** — Neo's Product boundary ends in a human-accepted PRD ([process-flow.md:33-50](../../../concepts/process-flow.md)) [N1]. **INFERENCE** — both reserve decisions for a human and let the agent gather facts [S3, N1].
- **FACT** — `to-tickets` cuts work into tracer bullets, a "narrow but COMPLETE path through every layer", each demoable or verifiable alone, with blockers and user approval before publishing [S5]. **FACT** — Neo's task is an issue with machine criteria, and the task set is human-approved ([process-flow.md:63-95](../../../concepts/process-flow.md)) [N1]. **INFERENCE** — both decompose into independently checkable, human-approved work units [S5, N1].
- **FACT** — `implement` invokes TDD, typecheck, the full suite and code review [S7]; `implement-spec` runs a task graph in parallel worktrees into one integration branch [S8]. **FACT** — Neo assembles multiple task PRs into one feature ([process-flow.md:133-137](../../../concepts/process-flow.md)) [N1].

## 2. Contrast — goals, process, and tooling

| Dimension | Pocock skills (FACT) | Neo (FACT) | Reading (INFERENCE) |
| --- | --- | --- | --- |
| Goal | Composable skills; the README cautions that process-owning frameworks can "take away your control" [S1] | Explicit roles, artifacts, and owners across loop boundaries [N1]; on-the-loop oversight is the user's stated direction in the overview | A real tension: choosing each tool versus delegating a defined process. Neo must demonstrate that its structure preserves control without making the human coordinate every step. |
| Process | Every wayfinder ticket is HITL or AFK; HITL needs a real live human exchange; research is AFK, prototyping and grilling HITL, implementation either [S4] | Task machine criteria, feature human verification, recorded rejection routed by cause [N1] | The peer classifies by decision class per ticket; Neo classifies by unit level (task vs feature). Different axes. |
| Tooling | Human-invoked skills, issue tickets, a readiness label, and a map issue linking work; parallel worktrees can feed one integration branch [S1, S4, S5, S8, S9] | Named agents; issue/story as task; desktop-host session spawning and a draft PR per task [N1, N2] | Both use issues. Labels/maps organize the peer's work; Neo formalizes the issue's parent-feature and PR relationship. Neither is inherently drift-free. |
| Authority / proof | `code-review` runs Standards and Spec in parallel and says "Do not merge or rerank findings"; with no spec it reports unavailable, not a silent pass [S6] | Reviewer approval, human feature verification, value verdict as `[target]` [N1] | The peer's proof is code-level and orthogonal; Neo's reaches a feature and a value check. |

## 3. Where Neo is ahead

Scoped to explicit design, not demonstrated outcomes.

- **Feature-level verification and value verdict, with failure routing (INFERENCE from S4-S8, N1).** Neo specifies a human feature verification in non-prod, a recorded rejection routed mis-built to coding, mis-specified to spec, both to spec first ([process-flow.md:153-188](../../../concepts/process-flow.md)), and a target production verdict with metric, instrumentation, window and falsifier ([process-flow.md:205-247](../../../concepts/process-flow.md)). In the files read, the verification stages are per skill (TDD, review, integration branch) [S7, S8]; a feature-level verdict with failure routing was not observed.
- **Feature-to-task-to-PR contract (INFERENCE from S4, S5, S8, N1).** Neo defines the signed parent feature, approved task set, and task PRs that must assemble before feature verification. Pocock also uses issues and human-approved decomposition; the comparative advantage is Neo's explicit cross-loop contract, not exclusive use of a tracker.
- **Unbuilt downstream target.** Boundaries 2 and 3 and the value verdict are `[target]` ([process-flow.md:9-23](../../../concepts/process-flow.md)) [N1]. The value verdict is not shipped.
- **Not established.** No measured advantage; the peer's composability may suit teams better, and no winner is claimed.

## 4. Features to reference or adopt

Candidates only; none are approved. Neo's human review and merge policy is unchanged.

| Mechanism | Candidate | Neo fit | Verification experiment / guardrail |
| --- | --- | --- | --- |
| HITL/AFK by decision class [S4] | Adapt | Distinguish unresolved human decisions from execution-ready work in an approved task set | Independently classify the same work, then simulate it under a proposed policy. **Go** if required human decisions are recognized consistently; **stop** if agents impersonate a human decision. Current mandatory stops remain regardless of any label [N2]. |
| Tracer-bullet slices and blocking edges [S5] | Adapt | Prefer useful vertical slices while retaining machine-checkable task criteria | Decompose a feature and exercise the dependency order. **Go** if task checks and assembled-feature verification are both meaningful; **stop** if every task passes but the feature has no demonstrable outcome. Do not force every technical prerequisite to be independently user-demoable. |
| Orthogonal Standards/Spec reviews; unavailable proof stays unavailable [S6] | Adopt | Task review without hiding missing requirements behind good code quality | Withhold the task spec. **Go** if the report preserves Standards findings but identifies Spec review as unavailable; **stop** if a Standards pass becomes overall approval. |
| Uncertainty index: the map is an index, not a store; fog means you cannot yet state the question precisely [S4] | Reference | Upstream Product and Spec exploration, where open questions precede a PRD | Build one index for a real initiative. **Go** if every entry points to an artifact held elsewhere and edits create no divergent copy; **stop** if the index starts holding content that competes with the PRD. |

## Sources and limits

All locators are Pocock files at the pinned commit, retrieved by researcher `pocock-evidence` via the GitHub contents API with a raw Accept header; a browser shows JSON metadata. Where no quote appears the claim is the researcher's summary.

- [S1] [README.md](https://api.github.com/repos/mattpocock/skills/contents/README.md?ref=49dd158d1076134a641b33efb035946536778336) — "take away your control"; "small, easy to adapt, composable".
- [S2] [SCOPE.md](https://api.github.com/repos/mattpocock/skills/contents/SCOPE.md?ref=49dd158d1076134a641b33efb035946536778336) — observed session failure; `.out-of-scope/` (summary).
- [S3] [skills/productivity/grilling/SKILL.md](https://api.github.com/repos/mattpocock/skills/contents/skills/productivity/grilling/SKILL.md?ref=49dd158d1076134a641b33efb035946536778336) — rounds over the question frontier (summary).
- [S4] [skills/engineering/wayfinder/SKILL.md](https://api.github.com/repos/mattpocock/skills/contents/skills/engineering/wayfinder/SKILL.md?ref=49dd158d1076134a641b33efb035946536778336) — HITL/AFK at lines 75-80; the map is an index rather than a store, with imprecise questions retained as fog.
- [S5] [skills/engineering/to-tickets/SKILL.md](https://api.github.com/repos/mattpocock/skills/contents/skills/engineering/to-tickets/SKILL.md?ref=49dd158d1076134a641b33efb035946536778336) — "narrow but COMPLETE path through every layer".
- [S6] [skills/engineering/code-review/SKILL.md](https://api.github.com/repos/mattpocock/skills/contents/skills/engineering/code-review/SKILL.md?ref=49dd158d1076134a641b33efb035946536778336) — "Do not merge or rerank findings".
- [S7] [skills/engineering/implement/SKILL.md](https://api.github.com/repos/mattpocock/skills/contents/skills/engineering/implement/SKILL.md?ref=49dd158d1076134a641b33efb035946536778336); [S8] [skills/engineering/implement-spec/SKILL.md](https://api.github.com/repos/mattpocock/skills/contents/skills/engineering/implement-spec/SKILL.md?ref=49dd158d1076134a641b33efb035946536778336) (summaries).
- [S9] [docs/agents/triage-labels.md](https://api.github.com/repos/mattpocock/skills/contents/docs/agents/triage-labels.md?ref=49dd158d1076134a641b33efb035946536778336) — ready-for-agent label (summary).
- [N1] [process-flow.md](../../../concepts/process-flow.md), lines cited inline. [N2] [neo.technical-engineer.agent.md](../../../../plugins/neo-core/agents/neo.technical-engineer.agent.md), lines 87, 98.

**Limits.** The inspected behavior is prompt policy, not measured compliance. HITL/AFK is explicit in `wayfinder`; `to-tickets` instead uses a readiness label. Grilling is rounds-based, not the earlier one-question-at-a-time description. Neo's downstream verification remains target design.
