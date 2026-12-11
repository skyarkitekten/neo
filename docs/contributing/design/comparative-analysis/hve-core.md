# Neo vs HVE Core

Back to [comparative analysis](../comparative-analysis.md).

> **Snapshot:** `microsoft/hve-core` at commit `ee3df3231ebf07e6f0c4b3ff1dd3a8f1f08e0134`. **FACT** identifies retrieved prompt, instruction, ADR, and workflow content; **INFERENCE** identifies comparisons and proposals. No agent, evaluation runner, or head-to-head delivery experiment was executed here.

## 1. Comparison — what is the same or similar

- **FACT** — HVE Core describes an opinionated SDLC with context, governance, and reuse: "AI carries the rules, humans keep the judgment" [S1]. Neo also assigns work to agents while retaining human business judgments [N1]. **INFERENCE** — these are closely aligned goals, not competing claims to eliminate the human.
- **FACT** — The RPI agent's automatic mode keeps safety, blockers and required human review; it does not give consent for destructive or external actions, and implementation needs an explicit request in stop-before-implementation mode [S2]. **FACT** — Neo's Technical Engineer has mandatory user `/fleet` then `/rubber-duck` stops ([agent:87,98](../../../../plugins/neo-core/agents/neo.technical-engineer.agent.md)) [N2]. **INFERENCE** — both keep consent-bearing stops inside any automation [S2, N2].
- **FACT** — `rpi-review` has the parent own the outcome and the route, verifies optional reviewer suggestions against citations, and routes to research, plan or implement, with an append-only Decision History [S4]. **FACT** — Neo routes a rejected feature to coding or spec ([process-flow.md:153-188](../../../concepts/process-flow.md)) [N1]. **INFERENCE** — HVE has a feedback loop with routing, so Neo is not alone in routing by cause [S4, N1].

## 2. Contrast — goals, process, and tooling

| Dimension | HVE Core (FACT) | Neo (FACT) | Reading (INFERENCE) |
| --- | --- | --- | --- |
| Goal | Context management, governance, and reusable organizational knowledge across an agentic SDLC [S1] | Feature-level responsibility and distinct problem–solution/value checks [N1] | The difference is emphasis, not an absence of product planning in HVE. Neo's particular outcome contract is more explicit than the RPI materials inspected here. |
| Process | Plan critique records execution as Complete/Partial/Blocked separately from Pass/Revise/Blocked; no assessment means an unavailable verdict [S3]. RPI review separately owns findings and routes follow-up [S4] | Task checks, reviewer verdict, then human feature verification and target value settlement [N1] | HVE distinguishes assessment execution from its judgment. Neo distinguishes the units and kinds of proof; the distinctions could complement each other. |
| Tooling | Durable tracking and identity-aware resume [S2, S9]; separate human-steered perspective review sharing a precomputed diff [S6, S7]; Vally test-authoring and evaluation governance [S8, S10, S11] | Issue/story task, desktop-host session spawning, per-unit review checklist [N1, N2] | HVE provides useful state and assurance patterns. The shared-diff review agent is not the same workflow as RPI review. |
| Authority / proof | Required human review remains blocking; optional review may be explicitly skipped, recorded as skipped [S2]. The eval ADR separates authoritative gates from advisory nondeterministic checks [S10] | Mandatory user stops, reviewer approval for every unit, human feature judgment and merge [N1, N2] | HVE conditions some checkpoints on policy; Neo's current prompt prescribes its stops. Do not transfer skip permissions or claim all HVE evals block merge. |

## 3. Where Neo is ahead

Scoped to explicit design, not demonstrated outcomes.

- **Explicit problem–solution and value-fit contracts (INFERENCE from S3, S4, N1).** Neo ties human feature verification to What/Why, then separately requires a non-blocking production verdict for KPI-bearing features. The inspected HVE critique and RPI review assess a plan and its implementation; an equivalent feature-value settlement obligation was not found there. This is a design advantage, not an observed outcome advantage.
- **Role-linked failure taxonomy (INFERENCE).** Neo ties rejection causes to destinations: mis-built to coding, mis-specified to spec, both to spec first [N1]. HVE routes to research, plan or implement [S4], an engineering-phase taxonomy rather than one anchored in who accepted what.
- **Unbuilt target.** The value verdict and boundaries 2 and 3 are `[target]` [N1]. Not shipped.
- **Not claimed.** This does not say HVE lacks feedback, human gates or planning; it has all three [S2, S4]. There is no measured advantage and no winner.
- **Where the peer is ahead (INFERENCE).** Tiered eval governance and the test-author/executor split are written down and wired to CI [S8, S10, S11]; Neo has no evidenced counterpart in this packet.

## 4. Features to reference or adopt

Candidates only; none are approved. Neo's human review and merge policy stays.

| Mechanism | Candidate | Neo fit | Verification experiment / guardrail |
| --- | --- | --- | --- |
| Execution status separate from outcome verdict; no assessment means unavailable, never Pass [S3, S4] | Adopt | Task completion state versus reviewer or feature-verification verdict [N1] | Submit a task with the assessment withheld. **Go** if no path reaches Pass; **stop** if Pass appears anyway. Guardrail: a skipped optional step is recorded as skipped, not as failed or passed [S2]. |
| Authorized, identity-checked resume [S2, S9] | Adapt | Session-per-task work resuming from an issue [N1] | Exercise ambiguous identity, a known task awaiting approval, and a known authorized task. **Go** if only the authorized work resumes; **stop** if ambiguity grants permission or valid resume needlessly restarts completed work. |
| Separate evaluation authoring, execution, and gating policy [S8, S10] | Adapt | Behavior checks of Neo's mandatory stops [N2] | Author a scenario with a known violating trace, then grade compliant and violating runs. **Go** if grading distinguishes the violation and preserves execution failures as errors; **stop** if a test that never ran counts as a pass. Evaluate variability before making a check blocking. |
| Multi-perspective review over a shared diff state [S6, S7] | Reference only | Task review, after an overhead evaluation | Compare one reviewer against several on a diff with seeded defects. **Go** only if the extra perspectives find defects the single reviewer missed at a review cost the team accepts; **stop** otherwise, since more reviewers are not inherently safer. |

## Sources and limits

All peer locators are raw files at the pinned commit, fetched by researcher `hve-core-evidence`. Where no quote appears the claim is the researcher's summary.

- [S1] [README.md](https://raw.githubusercontent.com/microsoft/hve-core/ee3df3231ebf07e6f0c4b3ff1dd3a8f1f08e0134/README.md) — "AI carries the rules, humans keep the judgment".
- [S2] [.github/agents/hve-core/rpi-agent.agent.md](https://raw.githubusercontent.com/microsoft/hve-core/ee3df3231ebf07e6f0c4b3ff1dd3a8f1f08e0134/.github/agents/hve-core/rpi-agent.agent.md) (summary).
- [S3] [.github/skills/rpi/rpi-plan-critique/SKILL.md](https://raw.githubusercontent.com/microsoft/hve-core/ee3df3231ebf07e6f0c4b3ff1dd3a8f1f08e0134/.github/skills/rpi/rpi-plan-critique/SKILL.md) (summary).
- [S4] [.github/skills/rpi/rpi-review/SKILL.md](https://raw.githubusercontent.com/microsoft/hve-core/ee3df3231ebf07e6f0c4b3ff1dd3a8f1f08e0134/.github/skills/rpi/rpi-review/SKILL.md) (summary).
- [S6] [.github/agents/coding-standards/code-review.agent.md](https://raw.githubusercontent.com/microsoft/hve-core/ee3df3231ebf07e6f0c4b3ff1dd3a8f1f08e0134/.github/agents/coding-standards/code-review.agent.md); [S7] [diff-computation.instructions.md](https://raw.githubusercontent.com/microsoft/hve-core/ee3df3231ebf07e6f0c4b3ff1dd3a8f1f08e0134/.github/instructions/coding-standards/code-review/diff-computation.instructions.md) (summaries).
- [S8] [.github/skills/hve-core/vally-tests/SKILL.md](https://raw.githubusercontent.com/microsoft/hve-core/ee3df3231ebf07e6f0c4b3ff1dd3a8f1f08e0134/.github/skills/hve-core/vally-tests/SKILL.md) (summary).
- [S9] [.github/instructions/hve-core/copilot-tracking.instructions.md](https://raw.githubusercontent.com/microsoft/hve-core/ee3df3231ebf07e6f0c4b3ff1dd3a8f1f08e0134/.github/instructions/hve-core/copilot-tracking.instructions.md) — "takes precedence over memory".
- [S10] [ADR 0002](https://raw.githubusercontent.com/microsoft/hve-core/ee3df3231ebf07e6f0c4b3ff1dd3a8f1f08e0134/docs/planning/adrs/0002-adopt-vally-as-agent-and-skill-behavior-evaluation-framework.md) — tiered gating (summary); [S11] [.github/workflows/eval-validation.yml](https://raw.githubusercontent.com/microsoft/hve-core/ee3df3231ebf07e6f0c4b3ff1dd3a8f1f08e0134/.github/workflows/eval-validation.yml) (read partially).
- [N1] [process-flow.md](../../../concepts/process-flow.md), lines cited inline. [N2] [neo.technical-engineer.agent.md](../../../../plugins/neo-core/agents/neo.technical-engineer.agent.md), lines 87, 98.

**Limits.** The evaluation workflow was read only in part; no merge-gating or behavior result was demonstrated. Plan critique's Pass/Revise/Blocked vocabulary should not be assumed to describe every RPI outcome. Neo's downstream verification remains target design.
