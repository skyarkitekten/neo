---
name: neo-plain-language
description: Use whenever an agent writes something a person will read — a PRD, synthesis, research report, feature, task, plan, review, verification report, PR description, or chat reply. Defines who the reader is, the rule against shorthand codes and unexplained acronyms, which reference codes may stay, and the self-check to run before finishing. Load it before writing and before passing work to another agent.
---

# Plain language

This skill exists because a PRD shipped with about 600 code references in 673 lines. Tests were T1 to
T9, concepts C1 to C8, hypotheses H1 to H12, and sources "SYN §4.3". Nobody outside the session
could read it. Each agent had invented its own codes, and they piled up as the work passed from one
agent to the next.

## The reader

You write for a person who was not in the session. They have not seen your working notes, the other
agents' reports, or the list where you numbered things. They read the document once, top to bottom,
and they should not need to look anything up to follow it.

This applies to files you write and to what you say in chat.

## The rule

> **Name things. Don't number them.**
> **Keep a code only when a later step or a machine reads it, and show it beside a plain name.**

1. **Give each thing a short name and keep using it.** Write "the viability interviews", not T9.
   Write "the breach policy", not C3. Choose the name once and don't vary it.
2. **Write assumptions, hypotheses, findings and risks as sentences.** Rank, confidence and risk
   level can sit in table columns. The thing itself is a sentence, not a code.
3. **Link with words.** Use a real link whose text names the document and the section, such as
   `[the synthesis, Conflicts](../synthesis.md#conflicts)`. Don't write "SYN §4.3".
4. **Spell out an acronym the first time you use it.** If you use it only once or twice, drop it and
   use the words. Acronyms every reader in the field knows, such as API or SLO, can stay.
5. **Replace shorthand wherever it came from.** It doesn't matter who made the code: you, another
   agent, or a source note that calls a finding OBS-1. If the reader doesn't need it, use words. A
   level number coined during the work ("level 5 change") becomes what it means ("a rule change").
6. **Pass names between agents, not codes.** A code in your report becomes a code in the next
   agent's document.

## Codes that stay

The test is what the code is for, not who made it. A code stays when a later step, a machine or a
person looking something up needs it. Show it next to a plain name, and lead with the name in prose.

| Code                                             | Why it stays                                    |
| ------------------------------------------------ | ----------------------------------------------- |
| Requirement numbers and P0/P1/P2 in a PRD        | The Specification loop splits the PRD by them   |
| Unit ids in an implementation plan               | The orchestrator assigns and tracks units by id |
| Verification case IDs, tiers, criterion numbers  | The evidence manifest records them              |
| Diagram shorthand, such as R1 and B1 for loops   | A diagram label has no room for the full name   |
| Issue and PR numbers, commit hashes, file paths  | They are the real address of the thing          |
| A source's own identifier, if needed to find it  | Give it once, beside a description              |
| `FACT`, `INFERENCE`, `RECALL — UNVERIFIED`       | Owned by the `neo-evidence-standard` skill      |

For a source's own identifier, write "the Harbour Street cafe (C2 in the survey)" or "the contract
clause on hours (clause 7.2)". After that, use the description.

This skill does not change the evidence labels or loosen the evidence standard. Every claim keeps
its label and what the label requires: a locator for `FACT`, the facts it rests on for `INFERENCE`,
the caveat for `RECALL — UNVERIFIED`. When you rewrite a sentence to remove a code, those stay.

Calling something an assumption says how sure the team is. It is not an evidence label and does not
replace one.

Ordinary numbers are not codes. Numbered steps, scores, counts and ranks are fine.

If someone needs other codes to trace evidence, put them in an appendix: one table that maps each
plain name to its code and source. Keep them out of the main text.

## Example

Before:

> V1 (A6): GAP. No buyer identified. C2 targets SRE, not budget owners (INFERENCE from F3, F7; SYN
> §4.3). T9 tests with a process owner, then a sponsor.

After:

> Who pays is an open assumption: no buyer has been identified. `INFERENCE`: the containment record
> is aimed at the site reliability team, not at the people who hold the budget. This rests on the
> interview finding and the pricing finding in
> [the synthesis, Conflicts](../synthesis.md#conflicts). The viability interviews will test it with
> a process owner, then a sponsor.

The claim is the same. The shorthand is gone. The evidence label, the facts it rests on and the link
to the source are still there.

## Check before you finish

- [ ] Could someone who was not in the session read this top to bottom without a lookup table?
- [ ] Is every code in the main text one of the codes that stay, shown beside a plain name?
- [ ] Does every claim still carry its evidence label and what that label requires?
- [ ] Is every acronym spelled out on first use, or dropped?
- [ ] Does every cross-reference say in words what it points to?
- [ ] Does each thing have one name, used the same way throughout?
