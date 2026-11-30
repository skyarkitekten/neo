---
name: neo-domain-model
description: Use when authoring, extending, or checking a project domain model or ontology, or checking that a PRD segment, feature, or task uses defined terms. Defines the domain-model format (entities, attributes, relationships, invariants, ubiquitous language), the exact-match coverage rule, and the optional ontology layer. Load before writing or reviewing anything that introduces or relies on domain terms.
---

# Authoring a domain model

The domain model is the shared vocabulary of a project. It names the things the business cares about, how they relate, and the rules that always hold, so PRDs, features, and tasks all mean the same thing by the same word.

## Output Locations

There is one domain model per project.

| Artifact | Location |
|---|---|
| Domain model (required) | `docs/design/domain/domain-model.md` |
| Ontology (optional, Markdown) | `docs/design/domain/ontology.md` |
| Ontology (optional, machine-readable) | `docs/design/domain/ontology.jsonld` or `docs/design/domain/ontology.ttl` |

## Required sections

- **Entities** — every business concept that has identity or a lifecycle. Minimum: a name and a one-line description each.
- **Attributes** — per entity, the facts it carries. Minimum: attribute name and meaning; add type or allowed values when they matter to the business.
- **Relationships** — how entities connect, with cardinality (e.g. one Customer places many Orders; each Order belongs to exactly one Customer). Minimum: both entities, a verb, and the cardinality at each end.
- **Invariants** — business rules that must always hold (e.g. an Order total is never negative). Minimum: one plain-language statement per invariant, naming the entities it governs. Write a rule only if it is a real invariant, not a default.
- **Ubiquitous language** — a terms table covering every entity, attribute, and other term the project uses. Minimum: Term, Definition, and Aliases (use `—` when there are none).

| Term | Definition | Aliases |
|---|---|---|
| Customer | A person or company that places Orders. | Shopper, Buyer |
| Order | A Customer's confirmed request to purchase. | — |

## Lifecycle

- There is one model per project, not one per PRD.
- Each PRD extends it with the new terms or entities it needs.
- Existing terms keep their meaning and are never silently redefined.
- Changing the meaning of an existing term is a deliberate, human-approved decision (the BE, Business Engineer), recorded in the model alongside the change.

## Coverage rule

A term in a PRD segment, feature, or task is **covered** only if it matches a defined Term exactly, or matches one of that Term's listed Aliases.

Near-misses are **not** covered: synonyms, plurals or casing variants that are not listed, and close paraphrases. Raise each one to the BE, who decides one of: add an alias, add a new term, or reword the text. Never auto-resolve a near-miss by guessing which term was meant.

## Optional ontology

The ontology is a formal layer over the domain model: classes, properties, constraints, and mappings to external vocabularies.

- **Default format** — Markdown tables, as in the example below.
- **Alternative** — JSON-LD or Turtle, when a machine-readable format is needed.
- **Worth producing when** — the project integrates with external vocabularies or schemas, or several systems share the domain.
- **Never a blocker** — its absence blocks nothing; the domain model alone satisfies the coverage rule.

| Class | Property | Range | Constraint | Maps to |
|---|---|---|---|---|
| Customer | name | string | required | schema:name |
| Customer | places | Order | 0..many | — |
| Order | totalPrice | decimal | required, never < 0 | schema:totalPaymentDue |

## Template

```
# Domain model: <project>

## Entities
- <Entity> — <one-line description>

## Attributes
### <Entity>
- <attribute> — <meaning; type or allowed values if relevant>

## Relationships
- <Entity A> <verb> <Entity B> — <cardinality at each end>

## Invariants
- <rule that must always hold, naming the entities it governs>

## Ubiquitous language
| Term | Definition | Aliases |
|---|---|---|
| <term> | <definition> | <aliases or —> |
```
