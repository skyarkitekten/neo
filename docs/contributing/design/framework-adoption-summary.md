# Framework Adoption Summary — Closing Gaps Without Adding Ceremony

**INFERENCE — Recommendation:** borrow mechanisms that make delegated work observable,
challengeable, and resumable before changing who may approve it. The peer findings provide useful
building blocks for on-the-loop oversight, but they do not by themselves resolve the problem
selection, falsifiability, and authority questions in the
[framework gap analysis](./framework-gap-analysis.md).

This document consolidates that analysis with the
[individual framework comparisons](./comparative-analysis.md#framework-breakdowns). It is a
summary of candidate changes, not an approved backlog, a PRD, or a revised operating contract.
**Adopt** means the source analysis recommends the mechanism; **Adapt** requires a Neo-specific
fit; **Reference** means study or evaluate it without committing to adoption. None means
implemented or approved.

**Evidence scope.** `FACT` below refers to what the inspected design documents say.
Coverage mappings, priorities, and proposed experiments are `INFERENCE` from those documents;
their recommendation labels do not become implementation facts. Peer source revisions and
retrieval limits remain in the individual analyses. The gap analysis's backlog statuses have
not been refreshed, and its illustrative leak estimates are not used as measured evidence.

## 1. What the peer findings contribute to G1–G5

**FACT — The gap analysis names the following unresolved areas.** The proposed contributions
and limits in the other columns are **INFERENCE**, not a re-scoring of its
[gap register](./framework-gap-analysis.md#the-gaps-g1g5-and-their-backlog-reconciliation).

| Gap in the completed analysis | Relevant peer contribution | What remains unresolved |
| --- | --- | --- |
| **G1 — Binding-constraint identification** | Spec Kit clarification and consistency checks; Pocock's uncertainty index can expose unanswered questions and contradictory intent (**A1, A6**) | A coherent, well-clarified problem can still be the wrong problem. These mechanisms do not establish a binding-constraint test or decide who may reject the framing. |
| **G2 — Falsifiability at build entry** | Consistency checks can detect missing evidence requirements; honest assessment states can prevent missing proof from becoming a pass (**A1, A2**) | Whether build entry should require a falsifiable hypothesis remains a product decision. Checking a field's presence does not establish that the hypothesis can actually be disproved. |
| **G3 — Falsification-framed verification** | Explicit reproduction evidence, independent review, and pressure scenarios strengthen attempts to find failures (**A2–A4**) | Agent-behavior tests and code review do not falsify a feature's business hypothesis. Feature-level counterexamples and pre-agreed failure conditions still need to be designed and judged. |
| **G4 — Strategic versus tactical reopening** | An uncertainty index, decision history, and controlled convergence preserve why a change was proposed (**A6**) | Recording a decision does not supply the signal for reopening the product framing rather than a feature. The destination, accountable decision-maker, and disposition of value evidence remain design work. |
| **G5 — Single-BE versus team-with-veto gate** | HITL/AFK classification and exception-based delegation clarify which decisions need humans (**A5**); review perspectives provide input (**A3**) | Neither task labels nor extra reviewer agents settle who holds human authority. A team veto, single signer, or delegated policy is a governance choice, not something to import implicitly. |

**INFERENCE — Coverage verdict:** none of G1–G5 is closed merely by adopting these mechanisms.
G1, G2, G4, and G5 retain explicit decision gaps; G3 gains useful evidence practices but still
needs business-level falsification. Several borrowings address execution reliability and
coordination costs outside G1–G5 and should not be forced into that register.

## 2. Consolidated adoption candidates

The families below group overlapping findings rather than proposing a new agent or skill for
each idea. **All entries are INFERENCE — evaluation candidates.** Source recommendations and
their original Adopt / Adapt / Reference distinctions are preserved in the next section.

| ID | Candidate family and Neo fit | Evidence needed before promoting it |
| --- | --- | --- |
| **A1** | **Clarify intent and check it without rewriting it.** Combine bounded clarification, read-only PRD/feature/task analysis, and outcome-oriented slices with explicit dependencies. Persist human answers in the authoritative artifact. | Seed ambiguity and a cross-artifact contradiction. Questions must reach the human; analysis must report without silently editing. Task checks and assembled-feature verification must both remain meaningful. A consistent spec is not proof that the problem matters. |
| **A2** | **Separate execution state from judgment.** Distinguish a completed run from a passing assessment. Pair verdicts with reproduction method, command/result evidence where applicable, and explicit missing, not-run, or inconclusive states. Treat implementer reports as claims to check. | Withhold an assessment, present a non-reproducible bug, and overstate a test result. None may become a pass. Keep task validation, human feature verification, and value settlement separate rather than forcing every kind of proof into a test exit code. |
| **A3** | **Review independent dimensions without hiding missing proof.** Preserve Standards and Spec findings separately. Consider a shared diff for additional perspectives only if the evaluation justifies their cost. | Withhold the spec: a Standards pass must not imply overall approval. Compare review approaches on seeded defects and human review effort; adopt extra perspectives only if they add useful detection. Reviewer count is not evidence independence or a human veto. |
| **A4** | **Evaluate agent behavior, not just prompt shape.** Combine pressure scenarios, full execution traces, anti-rationalization prompts, and separate test authoring, execution, and gating policy. | Exercise required approvals before action, stalled-review escalation, and misleading success claims. Grade actual tool actions and known violating traces, not final summaries. A runner failure is not a pass; variability must be understood before a check becomes blocking. |
| **A5** | **Make delegated decisions and exceptions explicit.** Combine HITL/AFK decision classes with a proposed initial authorization and named stop conditions. This is a policy experiment, not a new permission for current agents. | Simulate ordinary work, ambiguity, unapproved risk, and required human judgment. The proposed policy must preserve necessary interventions while reducing routine coordination. Resolve coordinator-versus-user authority before changing any existing stop. |
| **A6** | **Preserve decisions and resume only authorized work.** Combine decision rationale/risk records, progress ledgers, identity-checked resumption, an uncertainty index, and append-only proposals for convergence. Link working state to the issue rather than creating a second spec. | Interrupt and resume work with ambiguous identity and incomplete approvals. Resume only the correctly identified, authorized work; do not repeat completed work or invent consent. A divergence must produce a proposal and the required human decision, not silent scope expansion. |
| **A7** | **Keep release readiness distinct from feature success.** Use rollback evidence and explicit GO/NO-GO reasoning as a reference for the release boundary. | Remove required rollback evidence from a simulated assessment: no GO may be invented. A release-readiness verdict must not replace human feature verification or be reported as a production value verdict. |

## 3. Traceability to each framework

**FACT — These are the recommendations recorded in each source's adoption table.** Arrows map
them to the synthesis above; that grouping is **INFERENCE**. Reference-only items remain
reference-only even when grouped with an Adopt candidate.

| Source analysis | Original recommendations → consolidated family |
| --- | --- |
| [Superpowers](./comparative-analysis/superpowers.md#4-features-to-reference-or-adopt) | **Adapt:** ruling record → A6; pressure-scenario RED/GREEN → A4. **Reference:** implementer report as unverified claims → A2; progress ledger after compaction → A6. |
| [Agent Skills](./comparative-analysis/agent-skills.md#4-features-to-reference-or-adopt) | **Adapt:** initial checkpoint with stop-and-ask exceptions → A5; full-trace behavioral scenarios → A4; anti-rationalization tables → A4. **Reference:** rollback before GO and critical-finding NO-GO → A7. |
| [Matt Pocock's Skills](./comparative-analysis/matt-pocock-skills.md#4-features-to-reference-or-adopt) | **Adopt:** separate Standards/Spec reviews and unavailable-proof reporting → A3. **Adapt:** HITL/AFK classification → A5; tracer-bullet slices and blocking edges → A1. **Reference:** uncertainty index → A6. |
| [Spec Kit](./comparative-analysis/spec-kit.md#4-features-to-reference-or-adopt) | **Adopt:** read-only cross-artifact analysis → A1. **Adapt:** bounded, persisted clarification → A1; evidence-shaped bug report → A2. **Reference:** append-only convergence → A6. |
| [HVE Core](./comparative-analysis/hve-core.md#4-features-to-reference-or-adopt) | **Adopt:** execution status separate from verdict → A2. **Adapt:** authorized, identity-checked resume → A6; separate evaluation authoring/execution/gating → A4. **Reference only:** multi-perspective review over shared diff state → A3. |

This is mechanism-level borrowing, not a proposal to install the peer frameworks together or
copy their complete orchestration policies. It adds no adoption claims beyond the source
analyses.

## 4. Suggested evaluation order

**INFERENCE — Prioritize evidence before expanded authority.** This is an order for learning,
not an implementation commitment:

1. **Begin under the current rules: A1, A2, and A4.** Exercise intent consistency, honest
   assessment states, and compliance with existing gates. These can reveal failures without
   deciding G2 or delegating additional authority. Establish an observed baseline rather than
   inventing targets.
2. **Evaluate review quality and continuity: A3 and A6.** Check whether independent findings
   and durable state improve detection and resumption. Carry A7 into a release-boundary
   experiment when that boundary is in scope; do not make a non-blocking value window into
   a release gate.
3. **Evaluate A5 only against an explicit proposed authority policy.** Use the evidence from
   the earlier experiments to judge whether interventions are correctly placed. A live policy
   change requires a separate human decision; labels and simulations do not remove today's
   approvals.

Use the [comparison's outcome and oversight measures](./comparative-analysis.md#6-how-the-thesis-could-be-tested):
human coordination effort, necessary versus missed interventions, evidence reliability, escaped
failures, and closed feedback. More completed tasks, fewer gates, or additional agents do not
establish success. The source experiments are discriminating checks, not a statistical guarantee
from a single successful run.

## 5. What Neo must still decide or design

**FACT — The completed gap analysis leaves
[build-entry falsifiability, strategic reopening, and gate ownership open](./framework-gap-analysis.md#open-questions).**
The peer findings do not authorize resolving them by default.

**INFERENCE — The central remaining work is the outcome loop.** A decision ledger can preserve
an outcome verdict but cannot decide when it is due, who renders it, or what an unmet or
inconclusive result should trigger. Clarification can expose a weak hypothesis but cannot choose
the binding constraint. Those are Neo product and governance decisions, not missing peer tools.

Preserve the strengths already identified in the
[gap analysis](./framework-gap-analysis.md#where-neo-is-ahead-of-the-framework-do-not-regress)
and owned by [process-flow](../../concepts/process-flow.md): the verify/validate distinction,
separate problem–solution and value fits, falsifiable KPI authoring, and outcome-based evidence
for captive user populations. Preserve human ownership of feature failure diagnosis and the
spec-first repair order when both specification and implementation are wrong.

Do not silently import a controller's power to overrule reviewers, a peer's optional-review
waiver, an extra mandatory entry gate, or team-veto governance. Do not treat analysis as proof of
value, code tests as a substitute for human feature judgment, or recorded telemetry as a settled
value verdict.

**Status:** synthesis complete; adoption decisions and any resulting PRD remain separate.
The original gap register and peer analyses remain the sources for their respective findings.
