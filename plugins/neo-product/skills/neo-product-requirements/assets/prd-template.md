# Product Requirements Document (PRD)

**Product/Feature Name:** **Author:** **Status:** Draft | In Review | Approved **Last Updated:** **Version:**

---

<!-- Write for a reader who was not in the session: name things instead of numbering them, spell out acronyms on
     first use, and link with words. See the neo-plain-language skill. Delete this comment. -->

## TL;DR

> One or two sentences. What are we building and why does it matter right now?

---

## Problem Statement

What specific problem are we solving? Who experiences it, how often, and what's the current cost of not solving it?
Anchor in data or customer evidence — not assumptions.

**Current state:** What users/customers do today. **Pain:** What's broken, slow, or missing. **Why now:** Why this is
the right time to solve it.

---

## Narrative

Tell a compelling story. Use storytelling techniques to create a vivid picture of how this feature positively impacts
users and the business. This section is for executives — make it concrete, make it land.

---

## Goals & Success Metrics

### Business Goals

| Goal | Metric | Target | Timeframe |
| ---- | ------ | ------ | --------- |
|      |        |        |           |

### User Goals

What does success look like from the user's perspective?

### Non-Goals (Out of Scope)

Be explicit. What are we deliberately _not_ solving in this release?

---

## Target Users

**Primary persona:** [Name/role] — who they are, what they care about, how they'll use this.

**Secondary persona (if applicable):** [Name/role]

Focus on behavior and motivation, not demographics.

---

## User Stories & Use Cases

### Core Use Cases

**Use Case 1: [Name]**

- Actor: [Who]
- Trigger: [What prompts this action]
- Flow: [What they do]
- Outcome: [What success looks like]

### User Stories (prioritized)

```
As a [user type], I want to [do something] so that [I can achieve a goal].
```

Tag each: P0 (must-have) | P1 (should-have) | P2 (nice-to-have).

---

## Solution Overview

High-level description of what we're building. Focus on "what," not "how." Include diagrams, flows, or wireframe
references when available.

---

## Functional Requirements

Number requirements once, in order, across all three priorities. Give each a short name and lead with the name
when you mention it elsewhere ("the audit export, requirement 4"). Write acceptance criteria as plain bullets
under the requirement; do not number them.

### P0 — Must Have (Launch Blockers)

**1. [Short requirement name]**

What the product must do, in one or two sentences.

Acceptance criteria:

- [Something a person can check]

### P1 — Should Have

**N. [Short requirement name]**

Requirement, then acceptance criteria as bullets.

### P2 — Nice to Have

**N. [Short requirement name]**

Requirement, then acceptance criteria as bullets.

---

## User Experience

Step-by-step flow of the product, highlighting key interactions and capabilities. Be detailed and opinionated. Link to
designs (Figma, etc.) when available.

---

## Technical Considerations

- **Architecture:** Constraints, patterns, or dependencies.
- **Integrations:** Systems this must connect to.
- **Data:** What's needed, stored, or exposed.
- **Performance:** Latency, throughput, scale expectations.
- **Security/Compliance:** Regulatory or access control requirements.

---

## Dependencies & Risks

### Dependencies

| Dependency | Team/Owner | Status |
| ---------- | ---------- | ------ |

### Risks & Mitigations

| Risk | Likelihood | Impact | Mitigation |
| ---- | ---------- | ------ | ---------- |

---

## Milestones & Sequencing

Break the work into milestones. Do not use specific dates — use relative timeframes (e.g., "XX weeks").

| Milestone | Scope | Timeframe |
| --------- | ----- | --------- |
|           |       |           |

---

## Go-to-Market Considerations

- **Launch type:** GA | Beta | Phased rollout | Feature flag
- **Target segment for initial rollout:**
- **Internal enablement:** Sales, CS, Support training needed?
- **External comms:** Changelog, release notes, marketing?

---

## Open Questions

| Question | Owner | Due |
| -------- | ----- | --- |
|          |       |     |

---

## Appendix

- Supporting research, customer interviews, competitive analysis, data pulls.
- Previous decisions and rationale.
- Change log.
- Name-to-code map (only if needed): one table that maps each plain name used above to the code and source it
  had in the working documents, so evidence can still be traced. Keep those codes out of the main text.
