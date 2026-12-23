# ADRs

An ADR (Architecture Decision Record) captures one decision: what was chosen, what else was considered, and why. New team members and new AI sessions read it instead of asking the same question again.

## When to write one

Write an ADR when both of these are true:

1. There was more than one reasonable option.
2. Later work depends on the choice, or changing it later would be expensive.

This covers every kind of decision, including process and tools, not only architecture.

| Decision | ADR |
|---|---|
| Which database to use | Yes |
| How pull requests are merged | Yes |
| What to name a variable | No, it is easy to change |
| How to fix a bug that has one clear fix | No, there was nothing to choose |

Write it when the decision is made, and include it in the same pull request as the work that follows from it.

## Where

Keep ADRs in `docs/adrs/`, one file for each decision, named `NNNN-short-title.md`. `NNNN` is a four-digit number. Start at `0001`, continue from the highest number, and never reuse one.

`docs/adrs/README.md` lists every ADR with its number and title. If the project already keeps ADRs somewhere else, use that place and its numbering.

## Format

```markdown
# ADR-0002: Store orders in PostgreSQL

Status: Accepted

## Context

What makes this decision necessary, in a few sentences.

## Considered options

- **PostgreSQL:** the main advantage and disadvantage.
- **SQLite:** the main advantage and disadvantage.

## Decision

What was chosen, and the reason that settled it.

## Consequences

- What becomes easier, what becomes harder, and what has to be done because of it.
```

Keep it to about one page. Keep the headings and the status in English, and write the rest in the project's language.

## Status

| Status | Meaning |
|---|---|
| `Proposed` | Waiting for a person to decide |
| `Accepted` | A person has decided |
| `Superseded by [ADR-0007](0007-short-title.md)` | Replaced by a newer ADR |

A person decides. An AI agent may write an ADR, but uses `Accepted` only for a decision that a person has made.

## Only what is true

Record the options and reasons that were really considered. Do not make up options to fill the section, or guess at reasons. If they are not known, ask. If there is no answer yet, write "Not recorded" in that place.

Facts that explain an option, such as a known limit of a tool, may be added. Do not present them as the team's reasons.

## Changing a decision

Do not rewrite an accepted ADR. Write a new one, and change only the status line of the old one to point to it.

An ADR that has not been merged yet can still be edited.

## Links

Write the link text as `ADR-` and the number, without the title. In a list of ADRs, add the title after the link:

```markdown
- [ADR-0002](0002-store-orders-in-postgresql.md): Store orders in PostgreSQL
```
