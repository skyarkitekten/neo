# neo-verification

The Neo verification loop for GitHub Copilot CLI. A spec says what we want, and this plugin produces
the evidence that shows what we got. The model never certifies its own work: deterministic checks do
that, together with an independent agent that tries to falsify the change.

> **Version 0.2 is a standalone preview.** Nothing in `neo-core` hands work to this plugin yet. To use
> it, select **Verification Loop** as the session agent and give it a task, a feature or a draft PR.
> See [verification-loop.md](https://github.com/skyarkitekten/neo/blob/main/docs/contributing/design/verification-loop.md)
> § Rollout for the remaining work.

## What's inside

- **Agents** (`agents/`):
  - `verification-loop`: the orchestrator, and where to start. It pins the source, confirms the
    acceptance criteria can be checked by a machine, and drafts a verification plan for you to
    approve. It then runs every check itself, asks the validator for an independent review, and
    reports a merge decision based on the evidence. It never fixes code and never merges.
  - `validator`: an independent, read-only verifier. It sees only the task, the commits and the
    locked checks. It never sees the builder's plan or reasoning. It confirms each check fails at
    base and passes at head, and audits the diff for checks that were changed after they were
    locked. It returns an **evidence manifest**. You can also invoke it directly.
- **Skills** (`skills/`):
  - `neo-verification-template`: the verification plan, with its case matrix, evidence layers and
    result definitions.
  - `neo-evidence-manifest`: what counts as proof. Covers the proof rule, risk tiers T0–T3, the
    integrity audit, the manifest format and the findings ledger.
  - `neo-evidence-standard`: the rule that every claim needs retrieved evidence, and the `FACT`,
    `INFERENCE` and `RECALL` labels. It's duplicated from `neo-core`, because a plugin can't use
    files outside its own folder.
  - `neo-plain-language`: the writing rule for reports a person reads. Cases are named, and IDs and
    tiers are shown beside a plain name. Also duplicated from `neo-core`.
- **Hooks** (`hooks/hooks.json`, v1 schema):
  - **Logging** through `hooks/scripts/log-event.{sh,ps1}`. A logging failure never blocks a tool
    call. This is the only thing the manifest registers. If `neo-core` is installed too, each event
    is logged twice until #75 is fixed.
  - An opt-in **locked-checks guard** in `hooks/scripts/guard-locked-checks.{sh,ps1}`. It stops the
    builder from editing checks after they are locked. It ships **unregistered**, and it only slows
    edits down. The real protection is the validator's `git diff <lock>..<head>` audit. To opt in,
    see [enforcement.md § Locked checks](https://github.com/skyarkitekten/neo/blob/main/docs/contributing/guides/enforcement.md#locked-checks).

## Install

```
copilot plugin marketplace add skyarkitekten/neo
copilot plugin install neo-verification@neo
```

The plugin works on its own and doesn't require `neo-core`.

## Use

Select **Verification Loop** as the session agent and pass it a spec reference: an issue, an Azure
DevOps story, a task file or a PR number. It stops for your approval twice:

1. **The check set.** It shows you the case matrix and the exact commands before it runs anything.
2. **The merge decision.** It recommends one, lists the risks that remain and who owns each, and
   then you decide.

The consuming repo's `AGENTS.md` must name its test commands and where verification plans are
stored. If no location is named, the agent asks you for one.
