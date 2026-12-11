# Product-loop facilitator checkpoint

The Product Engineer owns `docs/design/<topic>/<topic>-ledger.md` on the parent feature branch. A
Design Thinking or Systems Thinking facilitator owns a separate sub-branch and worktree for their
activity, starting from the pushed parent checkpoint. The same contract applies if a human invokes
the facilitator directly for a Product-loop topic. Do not write to the parent ledger from a sub-branch.

Before writing, verify the topic, checkpoint ID, parent branch and current branch. The current branch
must be the activity's sub-branch, distinct from both the parent and the repository default branch.
If the parent or assignment is unknown, stop before editing, committing, or pushing and identify the missing
input. Read the parent ledger from your base before asking questions; don't repeat settled questions.

At the end of each completed activity, including when a session ends at that activity boundary,
write `docs/design/<topic>/checkpoints/<checkpoint-id>.md` with these sections:

- **Activity and status** — checkpoint ID, phase, activity, and outcome;
- **Artifacts** — relative links, with status and purpose;
- **Decisions** — date, attributable source and verbatim words when available; flag anything that
  still needs human confirmation instead of reconstructing a quote;
- **Standing PRD requirements** — proposed obligations and their sources;
- **Open and deferred questions** — include resolved questions and their resolution when applicable;
- **Next action** — the recommended follow-up or blocker.

Use the checkpoint ID assigned by the Product Engineer. Commit only the activity's artifacts and
handoff, following the consuming repository's commit conventions. Push the sub-branch without force
and open a draft PR or update the existing PR with that branch as the head and the **parent feature
branch** as the explicit base (for example, `gh pr create --draft --base <parent> --head <sub-branch>`).
Verify the live PR's head and base, then return its URL, checkpoint ID, handoff path, and commit SHA
to the Product Engineer. Leave marking the PR ready, approving it, and merging it to a human.
If a push or PR fails, return the persisted local commit
and exact blocker; never report it as integrated. Do not begin a new activity on the same sub-branch.
Report missing prerequisites to the Product Engineer rather than doing unassigned activities to fill the gap.
