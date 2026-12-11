# Product ledger: <topic>

- Parent feature branch: `<branch>`
- Current phase and status: <phase, status>

## Checkpoint index

| ID | Phase gate or facilitation activity | Status | Artifacts | Source PR or commit |
| -- | ----------------------------------- | ------ | --------- | ------------------- |

Use one stable ID per phase gate or facilitation activity. Activity statuses: `Assigned`, `Pending review`,
`Integrated` (merged and handoff applied), `Blocked`, or `Canceled` (explicit human decision). Phase gate
statuses: `Passed` or `Blocked`. Keep distinct pending activities visible; update a row rather than adding
a second row on resume.

## Decision log

| ID | Date (YYYY-MM-DD) | Human's exact words | Source and Git provenance |
| -- | ----------------- | ------------------- | ------------------------- |

Quote only words received directly or available verbatim in an attributable source. Link that source and its
commit if available. If this ledger first records the decision, use `Recording commit: git blame this row on
the parent branch` rather than guessing the SHA of the commit being written. Use a new row for a superseding
decision and reference the earlier ID. If a quote spans lines or would break the table, link from the row to a
verbatim quote block under this section. Do not copy secrets or material not approved for the repository.

## Standing PRD requirements

| ID | Requirement | Source checkpoint or decision | Disposition | PRD section or explicit waiver |
| -- | ----------- | ----------------------------- | ----------- | ------------------------------ |

Dispositions: `Open`, `Addressed` (link to the PRD section), or `Waived` (link to the human's explicit
waiver in the decision log). An open question is not a waiver.

## Open and deferred questions

| ID | Question | Status | Source | Owner, revisit condition, or resolution |
| -- | -------- | ------ | ------ | -------------------------------------- |

Statuses: `Open`, `Deferred`, `Resolved`. Retain resolved entries or link to their logged resolution so a
fresh session can tell what was already answered.

## Next action

<One concrete action, including a dependency or approval if blocked. Update at every checkpoint.>
