# ADR-0008: Use Conventional Branch

Status: Accepted

## Context

Branch names should show what kind of work a branch holds. Some AI tools, including Claude Code cloud sessions, set the branch name themselves.

## Considered options

- **[Conventional Branch](https://conventionalbranch.org/), such as `feat/csv-export`:** a published standard. It has no `docs` type, so documentation uses `chore/`.
- **The same types as commits, such as `docs/readme`:** one list to learn, but it differs from the published standard.
- **Short names without a type:** the simplest, but the name does not show the kind of work.

## Decision

Use Conventional Branch 1.1.0. Allow AI tool prefixes such as `claude/` only when the tool sets the name.

## Consequences

- Branch types and commit types differ, so agents must look them up instead of assuming they match.
- Branches created by Claude Code cloud sessions are valid without an exception.
