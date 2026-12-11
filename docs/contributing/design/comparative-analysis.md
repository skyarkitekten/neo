# Comparative Analysis — Neo, Superpowers, agent-skills, Pocock's skills, spec-kit, and hve-core

**FACT — Product direction (user, 2026-10-16):** Neo's goal is to move software teams from
"in the loop" to "on the loop", reimagine SDLC roles and phases, and move the organizing principle
from specifications to verifications. Popularity and framework size are explicitly not the
yardstick.

**INFERENCE — Proposed positioning:** Neo should make it possible for teams to **delegate
execution while retaining authority over intent, constraints, evidence, and exceptions**.
Verification-driven delivery is the ambition; the existence of agent prompts and boundary
documents does not establish that Neo already delivers it.

This is a product analysis, not a new operating contract or an approved implementation plan.
The [glossary](../../glossary.md), [architecture](../../concepts/architecture.md), and
[process-flow](../../concepts/process-flow.md) remain authoritative. No proposal here relaxes
current sign-off, human verification, or merge requirements.

## Framework breakdowns

Each analysis covers similarities, differences in goals/process/tooling, where Neo's design is
ahead, and features to reference or adopt. Adoption entries are candidates, not approved changes.

| Framework | Detailed analysis | Main learning opportunity |
| --- | --- | --- |
| **obra/superpowers** | [Neo vs Superpowers](./comparative-analysis/superpowers.md) | Bounded autonomous execution, decision records, and pressure-tested disciplines |
| **addyosmani/agent-skills** | [Neo vs Agent Skills](./comparative-analysis/agent-skills.md) | Delegation checkpoints, exception handling, and behavioral evaluation |
| **mattpocock/skills** | [Neo vs Matt Pocock's Skills](./comparative-analysis/matt-pocock-skills.md) | Explicit human/agent decision classes, vertical slices, and separate review axes |
| **github/spec-kit** | [Neo vs Spec Kit](./comparative-analysis/spec-kit.md) | Artifact consistency, clarification, and evidence-shaped bug verification |
| **microsoft/hve-core** | [Neo vs HVE Core](./comparative-analysis/hve-core.md) | Honest assessment states, authorized resumption, and evaluation governance |

The breakdowns use revision-pinned primary-source readings from 2026-10-17. They refine the
earlier snapshot below; neither reading exercises the frameworks in a delivery comparison.

For the cross-framework recommendations mapped to the existing G1–G5 gaps, see the
[framework adoption summary](./framework-adoption-summary.md). It consolidates the individual
Adopt / Adapt / Reference findings without treating them as approved changes.

## 1. The yardstick: credible delegation

**INFERENCE — Working distinction, derived from the user's goal:**

| Posture | What the human is doing | What allows work to progress |
| --- | --- | --- |
| **In the loop** | Repeatedly directing, coordinating, or approving routine execution: specs, plans, tasks, code | Another human instruction or approval |
| **On the loop** | Setting intent and authority, examining evidence, and deciding exceptions or changes of direction | Evidence and decisions within explicitly delegated authority; human judgment where reserved |

These are comparison terms, not replacements for Neo's canonical vocabulary. On-the-loop does
not mean out-of-the-loop, and a workflow can mix both postures. A deliberate human acceptance
decision can be compatible with oversight; requiring someone to shepherd every routine step is
the dependency the proposed model should reduce.

**INFERENCE — The shift is not "discard specifications".** A spec describes the intended
solution. A verification-driven model also asks, before execution, what would establish success
or show that the solution was wrong. Conformance to the spec is necessary but insufficient:
evidence must be able to reopen the specification.

**FACT — Neo already distinguishes different kinds of proof in its design [N1].** Machine task
validation, human non-production feature verification, and post-deployment value settlement are
not interchangeable. The latter can disprove value even when the feature works as specified.
Their definitions and timing belong to
[the two fits](../../concepts/process-flow.md#the-two-fits), not to this comparison.

**INFERENCE — Compare operating models on these questions, not on a single autonomy score:**

| Dimension | Question to ask |
| --- | --- |
| **Authority** | Which decisions can agents make, who grants that authority, and which decisions remain human? |
| **Evidence** | What must be observed before work advances? Is it an executed check, an observation, or an author's assertion? |
| **Human attention** | Which gates require judgment, which only coordinate work, and which can be evaluated without interrupting a person? |
| **Exception handling** | What stops execution, who responds, and what context reaches that person? |
| **Learning** | Can a failure change the spec or the problem framing, rather than merely trigger another code revision? |
| **Proportionality** | Does a small or reversible change have an appropriate path without bypassing needed proof? |
| **Operational assurance** | Which behaviors are written in prompts, exercised in evaluations, or demonstrated in a real delivery run? |

Gate count remains a useful descriptive measure only when accompanied by gate purpose, decision
owner, frequency, and waiting time. More gates are not inherently safer; fewer gates are not
inherently better delegation.

## 2. The peers through this lens

**Evidence scope.** The peer mechanisms below summarize retrieved prompts and supporting
tooling, with refreshed source evidence in the framework breakdowns [P1]–[P5]. They do not
describe behavior exercised in this analysis. The interpretations in the last column are
`INFERENCE` from those mechanisms. Missing coverage in inspected sources is not proof that a
peer cannot support it.

| Model | What organizes the work | Human involvement and evidence in the snapshot | Relevance to Neo's goal — INFERENCE |
| --- | --- | --- | --- |
| **Superpowers** [P1] | Engineering disciplines and an execution sequence: brainstorm, plan, implement, review, finish | Subagent execution, spec and quality review, explicit stopping conditions, recorded decisions, and pressure-testing of skills | Useful for letting execution continue without constant direction. Test whether its stopping conditions preserve the authority the team intended to retain. |
| **agent-skills** [P2] | Lifecycle skills, user-directed orchestration, and specialist review perspectives | Phase checkpoints; an automatic build mode after approval; structure, routing, and behavioral evaluations | Useful for separating routine execution from evidence-based checkpoints. Its phase coverage alone does not establish on-the-loop operation. |
| **Pocock's skills** [P3] | Human intent clarification and composable, ticket-sized work | Grilling before implementation; HITL/AFK designation in `wayfinder`; separate Standards and Spec review perspectives | Explicitly choosing where humans participate is more relevant than an overall autonomy label. Borrow the decision boundary, not necessarily the whole workflow. |
| **spec-kit** [P4] | A specification and its related planning and task artifacts | Clarification, read-only cross-artifact analysis, constitution gates, implementation templates, and a bug extension with reproduction evidence | Strong input to maintaining coherent intent and honest verification results. Artifact consistency and a reproduced fix still do not establish feature value. |
| **hve-core** [P5] | Engineering standards, research–plan–implement workflows, and review | Independent plan critique, routed RPI review, behavioral-evaluation tooling, and durable tracking; a separate multi-perspective code-review workflow | Useful for making delegated work inspectable and resumable. Standards compliance and a favorable plan verdict are different from a demonstrated business outcome. |
| **Neo — current prompts and design** [N1]–[N4] | Product, Specification, and Coding roles; task-sized specifications; explicit human authority | Human feature sign-off and task-set approval; user gates in the Coding prompt; reviewer–writer feedback; draft-PR handoff. Feature verification and value-feedback machinery remain target design | A foundation for credible delegation, but repeated user stops and incomplete outcome feedback prevent treating the target as demonstrated. |
| **Neo — proposed direction** | Evidence about outcomes and the authority needed to act on it | Agents execute within an agreed scope; humans govern intent, evidence quality, exceptions, and reserved decisions | A product hypothesis to test, not a peer-ranking advantage that Neo has already earned. |

**INFERENCE — Positioning:** the useful distinction is not "peers generate specs; Neo verifies".
The peers also contain checking and review mechanisms. Neo's opportunity is to connect
**delegated execution, feature-level judgment, and value feedback** into a coherent operating
model. The snapshot does not establish that this combination is unique or operationally superior.

Harness constraints still matter when they determine whether a team's intended workflow can run.
**FACT — Neo's task-session spawning requires the Copilot desktop host [N2].** That is a
deployment constraint to disclose, not a score for how many harnesses each project supports.

## 3. Reimagining roles and phases

**INFERENCE — Role hypothesis, based on the user's direction and the authority/evidence
contracts [N1]–[N3]:** assigning today's job titles to agents is insufficient. The meaningful
change is what people remain accountable for and what execution they no longer need to
coordinate. These are proposed accountabilities, not new shipped roles or mandatory staffing.

| Function | Shift in human work | Agent contribution | Judgment or authority that must stay explicit |
| --- | --- | --- | --- |
| **Product and business** | From translating intent at every handoff to framing the problem, acceptable outcomes, and conditions for changing direction | Research, challenge assumptions, draft candidate features and evidence requirements | Which problem matters; whether evidence justifies continuing, changing, or stopping |
| **Engineering** | From directing each implementation step to shaping technical constraints, delegated decisions, and assurance methods | Plan, implement, run checks, reconcile findings, and present evidence | Acceptable technical risk; scope changes; unresolved tradeoffs; release authority under current policy |
| **Quality and verification** | From treating testing as a downstream phase to designing and challenging the evidence throughout delivery | Prepare reproducible scenarios, execute machine-checkable validation, expose counterexamples and missing evidence | Human feature verification remains human under Neo's current contract |
| **Operations and value** | From reporting system health alone to making delivered outcomes observable and actionable | Instrument, collect observations, detect invalid or incomplete evidence, and prepare a verdict | An accountable value-settlement owner and a decision on misses or inconclusive results; not yet operationally assigned |

This does not make domain judgment an agent task or require every person to become an agent
supervisor. The role proposal assumes teams want less execution coordination; that assumption
has not been tested with users in this analysis.

### A feedback view of the lifecycle

**INFERENCE — Proposed overlay, not a replacement phase taxonomy:** connect the existing loops
by the decisions evidence should enable. Verification is not merely an extra testing phase
after implementation.

| Activity | Relation to today's model | Decision enabled |
| --- | --- | --- |
| **Frame the outcome** | Product and feature definition | Is the problem worth solving, and what result would matter? |
| **Design evidence and delegate** | Feature verification steps, task validation criteria, KPI authoring, and task approval | What would count as success or failure, and what may proceed without another human decision? |
| **Execute and validate** | Coding and machine-checkable task validation | Does the implementation satisfy its task contract within the authorized scope? |
| **Verify the feature** | Human, non-production feature verification | Does the assembled feature solve the intended problem, including attempts to expose failure? |
| **Release and observe** | Existing release authority, then Operations | Is release authorized, and is the evidence needed for later evaluation actually being collected? |
| **Settle value and revise** | Target Operations feedback edge | Did the feature matter, is the evidence inconclusive, or should the team change its solution or framing? |

The last activity is delayed feedback, not a reason to hold every release until its KPI window
has elapsed. **FACT — The owning model makes KPI settlement non-blocking [N1].**

**FACT — The design routes a mis-built feature back to Coding, a mis-specified feature back to
Specification, and both to Specification first [N1].** That is more useful to this thesis than
another forward-only phase. **INFERENCE:** verification should enable correction at the level
where the error arose, not reward repeated implementation of a mistaken spec.

Extending falsifiability to a universal build-entry gate is still an open design decision, as is
the signal that should reopen the overall problem rather than a feature. Preserve those questions
from [the framework gap analysis](./framework-gap-analysis.md#open-questions); do not present this
overlay as having resolved them.

## 4. Neo's foundations and the gaps that matter

The local facts below describe artifacts, not runtime observations. Sources [N1]–[N6] distinguish
prompt policy, target design, and missing operational evidence.

| Documented foundation — FACT | What it supports, and what it does not establish — INFERENCE |
| --- | --- |
| Human feature sign-off, task-set approval, and draft-PR-only behavior are explicit in the agent prompts [N2] | Authority is visible. It does not follow that every procedural stop needs a person, or that the prompt is an independently enforced control. |
| Feature verification and production value settlement are distinct; KPI authoring requires a metric, instrumentation, a window, and a falsifier [N1] | The design can reject "works as specified" as sufficient proof of value. It does not demonstrate an operating settlement loop. |
| Evidence labels and retrieval rules are shipped instructions [N4] | Evidence provenance can be audited. Correct labels alone do not establish a claim's truth or an agent's compliance. |
| Reviewer findings return to the writer; verification and operations feedback are described as target edges [N1, N2] | Local correction exists in the prompts. End-to-end learning remains an implementation and evaluation question. |
| The task is carried by the issue/story rather than a parallel task-spec document [N4] | This removes a duplicate artifact to synchronize. It does not prevent drift between intent, the tracker, code, checks, and observations. |
| Lifecycle hooks and an analyzer support agent-operation logging [N5] | Tool activity is observable. These logs are not feature-verification results, business telemetry, or a measurement of human oversight burden. |

### Delegation blockers

**FACT — Authority ambiguity [N2].** The Technical Engineer prompt requires "the user" at
`/fleet` and `/rubber-duck`; the Business Engineer agent is also instructed to approve child
session plans. The inspected text does not say whether a coordinator can discharge those user
gates. **INFERENCE:** resolve decision ownership before claiming fan-out reduces human
interruptions. Do not compute a human gate total from an ambiguous policy.

**FACT — The operating evidence is incomplete [N3].** The getting-started document disclaims
proven end-to-end execution, the task-handoff schema is provisional, and the system model supplies
no measured rates. Status language also differs: getting-started calls the Coding crew live,
while the process model marks Coding internals and downstream boundaries as target.
**INFERENCE:** report "prompts ship; integrated behavior remains unproven by these artifacts",
not "nothing has ever run" or "the verification loop is live".

**FACT — Value feedback has a destination but not a completed operating path [N1, N6].**
Process-flow names an Operations → Specification verdict obligation. The system-boundary diagram
instead points delayed telemetry to Product. The inspected design does not reconcile those
destinations or specify a concrete disposition for an unmet or inconclusive value result.
**INFERENCE:** this is central to the user's goal. Accelerating delivery without resolving who
judges outcomes and what changes afterward leaves the outer loop open.

**FACT — Small-change entry is not the same as a lightweight policy [N2].** Product discovery is
optional, and the Technical Engineer accepts issue-based fixes and refactors. The old statement
that every change must begin with a PRD was too strong. **INFERENCE:** the remaining question is
how direct entry carries appropriate authority, validation, and verification without needless
ceremony or an assurance bypass.

**INFERENCE — Assurance should justify delegation [N2–N5, P1, P2, P5].** Static configuration
checks and prompt instructions are not substitutes for evidence that agents stop on missing
proof, preserve scope, and escalate correctly. Consumer branch protection and host policy may
enforce additional limits; their configuration was not examined here. The absence of a registered
Neo enforcement hook does not establish the absence of controls.

## 5. What to borrow, and in what order

**INFERENCE — Candidate learning priorities**, derived from the blockers above and the peer
snapshot. These are not an approved feature backlog. Prefer mechanisms that make delegated
decisions reliable over importing a checklist or adding agents for their own sake.

| Priority | Borrowing or experiment | Why it serves on-the-loop oversight |
| --- | --- | --- |
| **Make authority explicit first** | Pocock's explicit HITL/AFK distinction; Superpowers' stated stop conditions [P1, P3] | Specify which decision classes can be delegated, which evidence they require, and when human authority is needed. Keep every existing gate in force while evaluating alternatives. |
| **Test delegation behavior** | Pressure scenarios, behavioral evals, and hve-core's Vally approach [P1, P2, P5] | Exercise missing evidence, scope changes, misleading success reports, and appropriate escalation. Routing and schema checks alone cannot answer these questions. |
| **Challenge evidence independently** | hve-core's plan critique; agent-skills and Pocock's review perspectives [P2, P3, P5] | Separate the author's account from checks that can falsify it. More reviewers are not automatically more independent evidence; execution results and user observations still matter. |
| **Preserve coherent intent** | spec-kit's bounded clarification and read-only artifact analysis [P4] | Resolve ambiguity before delegation and detect contradictions afterward. Consistency is a supporting check, not proof of problem–solution or value fit. |
| **Make oversight resumable** | hve-core's durable tracking and Superpowers' recorded decisions [P1, P5] | Let a person understand what was authorized, attempted, observed, and left unresolved without reconstructing a transcript. Link records to the tracker instead of creating a competing spec. |
| **Exercise the complete feedback path** | Neo's own two-fits and failure-routing design [N1, N6] | Follow a feature through a human verification result and, where KPIs apply, a value verdict and disposition. This is a distinct need; the snapshot does not identify a peer mechanism that closes it for Neo. |

**INFERENCE — Evidence that is useful for oversight should identify** the claim or criterion,
the artifact/version and environment observed, the method and producer, the result, and known
limits. A human must be able to distinguish failed evidence from absent, stale, or inconclusive
evidence. This is a proposed requirement to evaluate, not a new handoff schema.

**INFERENCE — Candidate escalation signals** include contradictory or stale evidence, an
unapproved scope or risk change, a recurring failure, and a change of tools or capabilities that
invalidates previous assurance. Signals and permissions are separate: detecting a condition
does not authorize an agent to change policy. Missing evidence must not become success merely
to keep a workflow moving.

The existing discipline, prompt-size, portability, and extension ideas remain possible means,
not goals of this analysis. Adopt them only where they address a demonstrated delegation or
evidence problem.

## 6. How the thesis could be tested

**INFERENCE — Product hypothesis:** on comparable work, teams can spend less attention
coordinating routine execution while retaining or improving their ability to detect incorrect,
unsafe, or valueless outcomes. Less human activity is not success if needed interventions are
missed.

The inspected artifacts supply no outcome or oversight-cost baseline [N3, N5]. The following are
proposed measures, not current results or numeric targets:

| Measure | What to record | What not to infer |
| --- | --- | --- |
| **Outcome and learning** | Human feature-verification results; for KPI-bearing features, the outcome against its declared baseline/window/falsifier and the resulting decision | A favorable telemetry change alone does not establish causality; a disproved hypothesis can still produce useful learning |
| **Oversight burden** | Human attention and waiting time per comparable feature, separating judgment, routine coordination, authority ambiguity, and rework | Fewer approvals or more completed PRs do not by themselves mean better delivery |
| **Intervention quality** | Justified escalations, unnecessary escalations, and failures discovered later that should have prompted intervention | Fewer escalations are not always desirable |
| **Evidence reliability** | Claims backed by reproducible observations; missing, stale, contradictory, or inconclusive results; escaped defects | Passing more checks or receiving more reviewer approvals is not a sufficient quality measure |
| **Feedback closure** | Value verdicts owed versus settled after their windows, plus a recorded owner and disposition | Completing a dashboard or recording a metric does not close the learning loop |

Start with an observed end-to-end run under current authority. A later comparison of alternative
delegation policies would need explicit approval, comparable work and risk, and a way to detect
missed interventions. Baselines, acceptable tradeoffs, observation windows, and targets must be
agreed before claiming improvement.

**INFERENCE — System risk [N5, N6]:** faster agents can fill an unchanged human decision queue.
The response should not be to weaken checks under pressure. Similarly, fast task-validation
signals can distract from slower value evidence. These are hypotheses supported by the design's
feedback structure, not measured effects.

### Decisions and assumptions still open

| Question | Current evidence or gap | Why it matters |
| --- | --- | --- |
| Which decisions move from per-instance approval to delegated policy? | Current human gates are explicit, but coordinator versus user authority is unresolved [N2] | "On the loop" needs a decision model, not an autonomy switch |
| Who judges value, and what happens on a miss or inconclusive verdict? | Target obligation and destination exist; operational assignment and disposition remain incomplete [N1, N6] | A team needs a decision after observation, not merely telemetry |
| When does evidence reopen a feature versus the product framing? | Process-flow and a diagram differ; the framework gap analysis also leaves strategic reopening open [N6] | Prevents silently routing a strategic problem into another implementation task |
| Which evidence is needed before build entry? | KPI falsifiability exists; extending it to all build entry is an open design choice [N1, N6] | Avoids calling an unapproved new gate an existing requirement |
| Do target teams want this division of responsibility, and can they use it? | No interviews or observed team workflows were gathered for this refinement | Role changes and reduced coordination remain product hypotheses, not validated user needs |

**Scope and PRD status.** This refinement used focused product and systems lenses, grounded in
local authority and verification research. A separate empathy/design study was not run because
the task was to refine the comparison, not validate a new experience or select an implementation.
**PRD not started:** the user has supplied a direction, not approved a particular solution to
build. The proposed roles, delegation policies, and evidence mechanisms remain discussion inputs.

## 7. Evidence and limitations

Neo's local contracts were read for this refinement. Initial peer readings were on 2026-10-11,
with spec-kit and hve-core spot-checks on 2026-10-16. The framework breakdowns add pinned-source
readings on 2026-10-17 and qualify the earlier findings. No peer workflow was behaviorally
exercised. `FACT` means retrieved artifact content, not an independently observed outcome;
`INFERENCE` means interpretation or proposal grounded in that content.

### Local sources

- **[N1] Verification and feedback contracts:** `docs/concepts/process-flow.md:108-119`
  (task validation and PR handoff), `:153-188` (feature verification and triage), `:195-209`
  (feedback edges), `:215-247` (two fits and KPI authoring), `:278-281` (baseline/holdout).
  Retrieved by `verification-research`, `FACT`.
- **[N2] Authority and entry paths:** `plugins/neo-core/agents/neo.business-engineer.agent.md:59-60`,
  `:92-99`, `:130`, `:141-162`; `plugins/neo-core/agents/neo.technical-engineer.agent.md:3`,
  `:87-98`, `:112-139`; `docs/guides/using-neo.md:40`; `AGENTS.md` guardrails and
  `docs/contributing/guides/enforcement.md` for the distinction between prompts, opt-in hooks,
  and consumer-controlled branch protection. Retrieved by `human-authority-research`, `FACT`.
- **[N3] Status and limits of demonstrated behavior:** `docs/getting-started.md:24-31`,
  `docs/contributing/reference/task-handoff-schema.md:15-16`,
  `docs/concepts/process-flow.md:9-23`,
  `docs/design/system-models/neo-agentic-sdlc-stocks-flows.md:8-12`.
  Retrieved by the authority and verification researchers, `FACT`.
- **[N4] Evidence and carrier rules:** `plugins/neo-product/skills/neo-evidence-standard/SKILL.md`
  (skill loaded in this session);
  `plugins/neo-core/skills/neo-task-authoring/SKILL.md:8,21`;
  `docs/contributing/reference/task-handoff-schema.md:56-60`.
  Carrier locators retrieved by `human-authority-research`, `FACT`.
- **[N5] Observability limits:** `plugins/neo-core/hooks/scripts/log-event.sh:49-62`,
  `plugins/neo-core/scripts/analyze_agent_logs.py:4-8`,
  `docs/design/system-models/neo-agentic-sdlc-stocks-flows.md:298-300`.
  Retrieved by `verification-research`, `FACT`; the log schema does not itself record feature
  outcomes or human gate waiting time.
- **[N6] System dynamics and unresolved decisions:**
  `docs/design/system-boundaries/neo-agentic-sdlc.md:228` (telemetry destination),
  `:393-394` (modeled gate pressure);
  `docs/design/system-models/neo-agentic-sdlc-stocks-flows.md:245-248` (unclosed value feedback);
  [framework-gap-analysis.md](./framework-gap-analysis.md#open-questions) (build-entry
  falsifiability and strategic reopening). Design artifacts, not measured effects.

### Peer source indexes

Each breakdown carries the fetched revision, primary-source links, and scope limitations:

- **[P1] [Superpowers sources](./comparative-analysis/superpowers.md#sources-and-limits):**
  design approval, bounded execution, task review, verification, pressure scenarios, and hooks.
- **[P2] [Agent Skills sources](./comparative-analysis/agent-skills.md#sources-and-limits):**
  orchestration, build/ship commands, source-driven evidence, and evaluation tooling.
- **[P3] [Pocock sources](./comparative-analysis/matt-pocock-skills.md#sources-and-limits):**
  grilling, wayfinder, ticket decomposition, implementation, and review.
- **[P4] [Spec Kit sources](./comparative-analysis/spec-kit.md#sources-and-limits):**
  persistence, analyze/clarify/converge, bug verification, issue export, and hooks.
- **[P5] [HVE Core sources](./comparative-analysis/hve-core.md#sources-and-limits):**
  RPI authority/review, perspective review, Vally, and durable tracking.

**Limits.** This is not a head-to-head delivery experiment. It does not establish a unique
winner, a complete absence of peer capabilities, or causal improvements in team outcomes.
The earlier popularity and catalog-size comparisons, numeric positioning chart, and blanket
claims that more gates are an advantage have been removed. Current contract ambiguities and
design-status differences are carried forward rather than silently resolved.
