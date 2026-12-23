# ADR-0015: Scope this repository's commits by topic

Status: Superseded by [ADR-0023](0023-list-only-the-scopes-that-recur.md)

## Context

Under [ADR-0014](0014-use-only-listed-commit-scopes.md), a project that wants commit scopes has to list them. The project owner wants this repository to use them. One pull request here often changes a convention, a skill, and the evals for the same topic.

## Considered options

- **By topic (`git`, `adrs`, `evals`, `roadmap`):** short names, and one pull request usually matches one scope. The list grows with each new topic.
- **By folder (`conventions`, `skills`, `evals`, `adrs`, `roadmap`):** the list rarely changes. Most pull requests touch several folders, so they would have no scope.
- **By skill (`git-workflow`, `record-decision`, `evals`, `roadmap`):** matches the names that users see. The names are long and use up part of the 72 characters.

## Decision

Scope commits by topic. The list is in `CLAUDE.md`.

The project owner chose the recommended option, based on the tradeoffs above. No other reasons were given.

## Consequences

- `issues` and `glossary` are added to the list when work on those standards starts.
- Commits made before this decision have no scope and stay as they are.
