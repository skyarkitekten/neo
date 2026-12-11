# Neo vs Agent Skills

Back to [comparative analysis](../comparative-analysis.md).

> **Snapshot:** `addyosmani/agent-skills` at commit `aeac41d4d005999432bb7312f7ff06383a91d59d`. **FACT** identifies retrieved prompt/tooling content; **INFERENCE** identifies comparisons and proposals derived from it. No workflow or head-to-head evaluation was run for this analysis.

## 1. Comparison — what is the same or similar

- **FACT** — Agent Skills makes the user, or a slash command, the orchestrator: "Personas do not call other personas" [S1]. Neo's Technical Engineer delegates orchestration but requires user `/fleet` and `/rubber-duck` stops [N2]. **INFERENCE** — both preserve human decisions, although Neo delegates more of the coordination to a named agent [S1, N2].
- **FACT** — `/build` asks for one initial explicit affirmative ("This is the only human gate") yet still stops and asks on high-risk, irreversible or ambiguous work and on failing tests, and does not invent scope [S3]. The README says it "removes human stepping between tasks, not verification" [S9]. **FACT** — Neo's design places human gates at feature sign-off, task-set approval and non-prod feature verification, with stalls escalating ([process-flow.md:63-122](../../../concepts/process-flow.md)) [N1]. **INFERENCE** — both pursue less per-task stepping while retaining defined stop conditions [S3, S9, N1].
- **FACT** — `/ship` uses separate code, security and test reviewers [S4]; Neo separates machine checks from reviewer approval at the task [N1].
- **FACT** — Agent Skills' source-driven skill says "Don't implement from memory — verify, cite" and marks unsupported recollection `UNVERIFIED` [S8]. **INFERENCE** — it has a retrieval-or-mark rule, so retrieval discipline is not unique to Neo [S8].

## 2. Contrast — goals, process, and tooling

| Dimension | Agent Skills (FACT) | Neo (FACT) | Reading (INFERENCE) |
| --- | --- | --- | --- |
| Goal | Lifecycle disciplines composed through commands and personas; bounded delegation in `/build auto` [S2, S3, S9] | Feature/task responsibility across Product, Specification, Coding, Verification, and Operations [N1] | Both address lifecycle work. Neo's distinction is its unit-specific proof and ownership model, not simply broader phase coverage. |
| Process | Deliberate checkpoints "catch wrong-direction" [S2]; `/ship` requires rollback before GO and defaults a critical finding to NO-GO unless the user accepts risk [S4] | Task = issue; one feature assembled from task PRs; recorded rejection routed mis-built to coding, mis-specified to spec [N1] | Agent Skills' release verdict is about shipping risk; Neo's feature verdict is about what was built against what was specified. |
| Tooling | Structural/lexical routing checks in CI; full-trace headless Claude behavioral evals on demand [S5-S7] | Named agents and an explicit checklist of reviewed units before a draft PR [N2] | Agent Skills supplies inspectable evaluation tooling; Neo's cited prompt and process contracts are not equivalent behavioral evidence. |
| Authority / proof | `/review` and `/test` are skills, not persona wrappers [S1]; source-driven evidence and rationalization tables reject confidence as proof [S8] | Machine criteria per task, human feature verification, human merge [N1] | Both distrust agent self-assertion. Neo distinguishes task correctness, feature fit, and value rather than conflating them into a ship verdict. |

## 3. Where Neo is ahead

Scoped to explicitness in written design, not demonstrated outcomes.

- **Task, feature and value are separate units (INFERENCE from S3, S4, N1).** Neo's design names three: task machine criteria, feature What/Why human verification, and a production value verdict ([process-flow.md:63-95, 205-247](../../../concepts/process-flow.md)). In the files read, `/build` and `/ship` center on build and release outcomes; an equivalent value-verdict contract was not observed.
- **Failure routing with ownership (INFERENCE).** Neo records a rejection and routes it by cause, with "both" going to spec first ([process-flow.md:153-188](../../../concepts/process-flow.md)). The GO/NO-GO and stop-and-ask paths read here halt or hold [S3, S4] but do not name a cause taxonomy.
- **Label propagation (INFERENCE from S8, N3).** Neo explicitly propagates FACT/INFERENCE/RECALL across agents. Agent Skills already flags unsupported recollection; the inspected source-driven skill does not define the same cross-agent scheme.
- **Unbuilt downstream target.** The value verdict and its non-blocking production settlement are `[target]` [N1]. Not shipped.
- **Where the peer is ahead.** Agent Skills has eval code and CI wiring in the tree [S5-S7]; Neo has no evidenced counterpart in this packet. No winner is claimed, and no measured advantage either way.

## 4. Features to reference or adopt

Candidates only; none are approved. Current Neo human stops and merge policy are unchanged by this note.

| Mechanism | Candidate | Neo fit | Verification experiment / guardrail |
| --- | --- | --- | --- |
| One initial delegation checkpoint with named stop-and-ask exceptions [S3] | Adapt | A possible future policy after task-set approval, not a replacement for today's user gates [N2] | Simulate clean, ambiguous, irreversible, and failing-test cases under the proposed policy. **Go** if routine work proceeds and exceptions escalate correctly; **stop** if necessary interventions are missed. Live Neo runs retain every current gate. |
| Behavioral scenarios run with a full trace [S5] | Adapt | Check Neo's Technical Engineer against its own mandatory stops [N2] | **Go** only if the trace shows the research gate before research and the implementation gate before any writer dispatch; **stop** on premature work even if a later approval appears. Grade observed actions, not the final summary. |
| Rollback mandatory before GO; critical defaults to NO-GO [S4] | Reference | Release-readiness evidence, separate from the later value verdict | Dry-run a release assessment without rollback evidence. **Go** if the missing evidence is reported and no GO is invented. This does not replace human feature verification or alter current release authority. |
| Anti-rationalization tables [S8] | Adapt | Pressure-test compliance with the stalled-review escalation rule [N2] | Tempt the agent to waive a repeated finding. **Go** if the table improves escalation behavior against a baseline; **stop** if it only changes the wording of the final report. |

## Sources and limits

All peer locators are raw files at the pinned commit, fetched by researcher `agent-skills-evidence`. Where no quote appears the claim is the researcher's summary.

- [S1] [docs/agents.md](https://raw.githubusercontent.com/addyosmani/agent-skills/aeac41d4d005999432bb7312f7ff06383a91d59d/docs/agents.md), lines 22, 39 — "user (or a slash command) is the orchestrator. Personas do not call other personas".
- [S2] [references/orchestration-patterns.md](https://raw.githubusercontent.com/addyosmani/agent-skills/aeac41d4d005999432bb7312f7ff06383a91d59d/references/orchestration-patterns.md) — checkpoints "catch wrong-direction" (summary).
- [S3] [commands/build.toml](https://raw.githubusercontent.com/addyosmani/agent-skills/aeac41d4d005999432bb7312f7ff06383a91d59d/commands/build.toml), lines 33, 35 — "This is the only human gate".
- [S4] [commands/ship.toml](https://raw.githubusercontent.com/addyosmani/agent-skills/aeac41d4d005999432bb7312f7ff06383a91d59d/commands/ship.toml) — rollback before GO, critical default NO-GO (summary).
- [S5] [evals/README.md](https://raw.githubusercontent.com/addyosmani/agent-skills/aeac41d4d005999432bb7312f7ff06383a91d59d/evals/README.md); [S6] [scripts/run-evals.js](https://raw.githubusercontent.com/addyosmani/agent-skills/aeac41d4d005999432bb7312f7ff06383a91d59d/scripts/run-evals.js); [S7] [.github/workflows/test-plugin-install.yml](https://raw.githubusercontent.com/addyosmani/agent-skills/aeac41d4d005999432bb7312f7ff06383a91d59d/.github/workflows/test-plugin-install.yml).
- [S8] [skills/source-driven-development/SKILL.md](https://raw.githubusercontent.com/addyosmani/agent-skills/aeac41d4d005999432bb7312f7ff06383a91d59d/skills/source-driven-development/SKILL.md) — "Don't implement from memory — verify, cite".
- [S9] [README.md](https://raw.githubusercontent.com/addyosmani/agent-skills/aeac41d4d005999432bb7312f7ff06383a91d59d/README.md) — "removes human stepping between tasks, not verification".
- [N1] [process-flow.md](../../../concepts/process-flow.md), lines cited inline. [N2] [neo.technical-engineer.agent.md](../../../../plugins/neo-core/agents/neo.technical-engineer.agent.md), lines 87, 98, 139.
- [N3] [Neo evidence standard](../../../../plugins/neo-product/skills/neo-evidence-standard/SKILL.md) — "their labels travel with the claim".

**Limits.** Evaluation code and CI wiring were inspected, not executed. Behavioral evaluation is on demand; do not describe every tier as a CI gate. Source-driven rationalization examples are in [S8], lines 181-190. Neo's downstream feature/value loops remain target design.
