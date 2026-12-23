# ADR-0008: Use Conventional Branch

Status: Accepted

## Context

Branch names should show what kind of work a branch holds. Some AI tools, including Claude Code cloud sessions, set the branch name themselves.

## Considered options

For the format:

- **[Conventional Branch](https://conventionalbranch.org/), such as `feat/csv-export`:** a published standard. It has no `docs` type, so documentation uses `chore/`.
- **The same types as commits, such as `docs/readme`:** one list to learn, but it differs from the published standard.
- **Short names without a type:** the simplest, but the name does not show the kind of work.

For branches created by AI agents:

- **A type that describes the work, such as `feat/`:** the name is useful to reviewers, but the agent has to rename branches that a tool created.
- **The tool's prefix, such as `claude/`:** no renaming, but generated names say nothing about the work.

## Decision

Use Conventional Branch 1.1.0, with a type that describes the work for every branch, including those created by AI agents. Agents rename a branch that a tool named, such as `claude/...`, before the first push. They keep the tool's name only when the branch is already pushed or the environment does not allow another one.

## Consequences

- Branch types and commit types differ, so agents must look them up instead of assuming they match.
- A Claude Code cloud session may need the user's permission to push to a renamed branch.
- The standard also accepts AI tool prefixes such as `claude/`, so a branch that keeps one is still valid.
