# Neo vs Superpowers

Back to [comparative analysis](../comparative-analysis.md).

> **Snapshot:** `obra/superpowers` at commit `bb92a77741419a4ab5f06e711a283343f1ada0c3`. **FACT** identifies retrieved prompt/tooling content; **INFERENCE** identifies comparisons and proposals derived from it. No head-to-head delivery run was performed for this analysis.

## 1. Comparison — what is the same or similar

- **FACT** — Superpowers gates building on human approval of the design: "Nothing gets built until your human partner approves the full description", with explicit human opt-out or approved-spike exceptions [S2]. **FACT** — Neo puts a human acceptance at the Product PRD boundary ([process-flow.md:33-50](../../../concepts/process-flow.md)) [N1]. **INFERENCE** — both treat human intent sign-off as the entry ticket to autonomous work [S2, N1].
- **FACT** — Superpowers' task review checks spec compliance and quality, and the implementer never substitutes self-review [S3]. The reviewer prompt says to "Treat implementer report as unverified claims" [S4]. **FACT** — Neo pairs machine task checks with reviewer approval before a human-reviewed draft PR ([process-flow.md:108-122](../../../concepts/process-flow.md)) [N1]. **INFERENCE** — the independent-reviewer stance is shared [S3, S4, N1].
- **FACT** — Superpowers bounds its fix loop and has the controller adjudicate lingering findings after a retry cap [S3]; Neo's Technical Engineer stops when the same finding recurs without progress ([neo.technical-engineer.agent.md:139](../../../../plugins/neo-core/agents/neo.technical-engineer.agent.md)) [N2].

## 2. Contrast — goals, process, and tooling

| Dimension | Superpowers (FACT) | Neo (FACT) | Reading (INFERENCE) |
| --- | --- | --- | --- |
| Goal | Autonomous execution after human design sign-off, without routine check-ins between tasks [S1, S3] | Human feature and task-set sign-off; human feature verification in non-prod [N1] | Superpowers emphasizes uninterrupted execution within approved intent. Neo's on-the-loop direction concerns accountability across task, feature, and value; its mandatory user stops remain [N2]. |
| Process | Brainstorm, plan, subagent-driven execution; the spec binds execution, and a ledger records decisions with their rationale and risk [S3] | Product PRD, feature (What/Why), task = issue, task PRs assembled into one feature, then feature verification [N1] | Superpowers records execution under a spec; Neo explicitly changes the unit of judgment from task back to feature. |
| Tooling | SessionStart skill injection, per-harness installers, SDD progress ledger; pressure-scenario method for writing skills [S1, S3, S6, S8, S9] | Named specialist agents and a per-unit review checklist; the issue carries the task [N1, N2] | Session bootstrap and skill routing differ from Neo's explicit orchestrator entry. A ledger is useful working state, not a replacement specification. |
| Authority / proof | Fresh evidence before completion claims [S5]; reviewer normally reads supplied test evidence rather than repeating the suite, with focused testing for specific doubts [S4] | Machine criteria per task, human verification per feature, human merge [N1] | Both require verification evidence. Neo's additional feature/value distinctions remain partly target design. |
| Stops | Defined exceptions for destructive/security-sensitive actions, external side effects, and a plan with no viable path [S3] | Ambiguous scope and stalled reviews escalate; user gates before research and implementation [N2] | Superpowers grants more routine execution discretion in its prompt. That is not evidence of safer or more effective delegation. |

## 3. Where Neo is ahead

Scoped to what is designed or written, not shown to perform better.

- **Shipped design explicitness (INFERENCE from S3, N1).** Neo's design separates feature (What/Why, human-verified) from task (machine criteria), and says a recorded rejection routes mis-built to coding, mis-specified to spec, both to spec first ([process-flow.md:153-188](../../../concepts/process-flow.md)). In the files read, Superpowers' execution treats the spec as binding and escalates a broken plan [S3]; a rejection-routing taxonomy tied to a human feature check was not observed there.
- **Evidence provenance (INFERENCE from S5, N3).** Neo's evidence standard propagates FACT/INFERENCE/RECALL labels between agents. The inspected Superpowers completion skill requires fresh evidence but does not define the same research-label propagation contract.
- **Unbuilt downstream target.** The Operations-to-Spec value verdict, with metric, instrumentation, window and falsifier, is `[target]` ([process-flow.md:205-247](../../../concepts/process-flow.md)) [N1]. It is a design position, not a shipped capability.
- **Not established.** No measured advantage in defects, rework or cycle time. Superpowers already has verification; this is not a claim that it lacks any, nor a verdict on a winner.

## 4. Features to reference or adopt

Candidates only; none are approved. Neo's human review and merge policy stays as is.

| Mechanism | Candidate | Neo fit | Verification experiment / guardrail |
| --- | --- | --- | --- |
| Ruling record: what, why, cost if wrong [S3] | Adapt | Record authorized implementation decisions and the human's disposition of escalated stalls [N1] | Replay a stalled task. **Go** if a human can reconstruct the decision and its risk; **stop** if the record substitutes for a required escalation. Do not import the controller's reviewer-overruling authority. |
| Report treated as unverified claims [S4] | Reference | Strengthen the existing reviewer evidence contract | Seed a report that overstates test status. **Go** if review detects the mismatch against actual evidence; **stop** if it approves on the report alone. Choose reruns by evidence validity, not a blanket rule to trust or repeat every test. |
| Pressure-scenario RED/GREEN for prompt rules [S6] | Adapt | Test one rule such as "same finding twice stops" [N2] | Write a baseline scenario that tempts the agent. **Go** only if it fails without the rule and passes with it; a scenario that cannot fail the baseline is non-discriminating. |
| Progress ledger trusted after compaction [S3] | Reference | Neo's task is the issue; the ledger idea informs resume | Interrupt a task mid-way and resume from issue and git history only. **Go** if no work is duplicated or skipped. Guardrail: no second task spec that can drift from the issue. |

## Sources and limits

All locators are Superpowers files at the pinned commit, retrieved by researcher `superpowers-evidence` via the GitHub contents API with a raw Accept header. Opening a link in a browser returns JSON metadata, not rendered text. Where no quote appears, the claim is the researcher's summary.

- [S1] [README.md](https://api.github.com/repos/obra/superpowers/contents/README.md?ref=bb92a77741419a4ab5f06e711a283343f1ada0c3) — autonomous execution after human design sign-off (summary).
- [S2] [skills/brainstorming/SKILL.md](https://api.github.com/repos/obra/superpowers/contents/skills/brainstorming/SKILL.md?ref=bb92a77741419a4ab5f06e711a283343f1ada0c3), lines 179-193 — "Nothing gets built until your human partner approves the full description".
- [S3] [skills/subagent-driven-development/SKILL.md](https://api.github.com/repos/obra/superpowers/contents/skills/subagent-driven-development/SKILL.md?ref=bb92a77741419a4ab5f06e711a283343f1ada0c3), lines 17-31 — "spec is the binding authority, the plan is its argument".
- [S4] [skills/subagent-driven-development/task-reviewer-prompt.md](https://api.github.com/repos/obra/superpowers/contents/skills/subagent-driven-development/task-reviewer-prompt.md?ref=bb92a77741419a4ab5f06e711a283343f1ada0c3), lines 64, 73 — "Treat implementer report as unverified claims".
- [S5] [skills/verification-before-completion/SKILL.md](https://api.github.com/repos/obra/superpowers/contents/skills/verification-before-completion/SKILL.md?ref=bb92a77741419a4ab5f06e711a283343f1ada0c3) — "NO COMPLETION CLAIMS WITHOUT FRESH VERIFICATION EVIDENCE".
- [S6] [skills/writing-skills/SKILL.md](https://api.github.com/repos/obra/superpowers/contents/skills/writing-skills/SKILL.md?ref=bb92a77741419a4ab5f06e711a283343f1ada0c3) — "Writing skills IS Test-Driven Development applied to process documentation".
- [S7] [docs/testing.md](https://api.github.com/repos/obra/superpowers/contents/docs/testing.md?ref=bb92a77741419a4ab5f06e711a283343f1ada0c3) — describes Quorum behavior evaluation; the researcher could not locate the documented root `evals/` in the pinned tree.
- [S8] [hooks/hooks.json](https://api.github.com/repos/obra/superpowers/contents/hooks/hooks.json?ref=bb92a77741419a4ab5f06e711a283343f1ada0c3) and [S9] [hooks/session-start](https://api.github.com/repos/obra/superpowers/contents/hooks/session-start?ref=bb92a77741419a4ab5f06e711a283343f1ada0c3) — SessionStart injection (summary).
- [N1] [docs/concepts/process-flow.md](../../../concepts/process-flow.md), lines cited inline. [N2] [neo.technical-engineer.agent.md](../../../../plugins/neo-core/agents/neo.technical-engineer.agent.md), lines 87, 98, 139.
- [N3] [Neo evidence standard](../../../../plugins/neo-product/skills/neo-evidence-standard/SKILL.md) — "their labels travel with the claim".

**Limits.** The documented Quorum suite was not inspectable at this revision [S7]; pressure-scenario authoring is not proof of a passing behavioral evaluation. No tooling was executed. Neo's policies are instructions; its downstream feature/value loops remain target design.
