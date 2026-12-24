# ADR-0038: Use `forge`, `checks`, and `roadmap` as the commit scopes

Status: Accepted

## Context

[ADR-0023](0023-list-only-the-scopes-that-recur.md) named the scope for the rules on branches, commits, pull requests, and merging `git`. Most of these rules are about the platform that hosts the repository, not about Git. The rules for issues and labels had no scope, and `git` does not describe them.

Wongchon supports only GitHub today ([ADR-0002](0002-support-github-only.md)). The project owner wants a name that still fits if it supports GitLab or Bitbucket later, so that the scope does not have to change again.

## Considered options

- **`forge`:** a word for platforms such as GitHub and GitLab, whatever the vendor. Nothing else in this repository uses it. Fewer people know it, so it needs an explanation.
- **`workflow`:** easy to understand and not tied to a vendor. This repository already uses the word for the workflow in CI, which belongs to `checks`, and it could come to mean every stage of the process.
- **`github`:** easy to understand and fits everything in the group today, but not other platforms.
- **`git`, as before:** short, but does not fit issues, labels, and milestones.
- **`git` and `issues`:** separates code from planning. Pull requests stay under `git`, and `issues` would be used rarely.

## Decision

Use `forge`, `checks`, and `roadmap`. `forge` replaces `git`, and also covers the rules for issues, labels, and milestones. The list is in `CLAUDE.md`.

These parts of [ADR-0023](0023-list-only-the-scopes-that-recur.md) stay the same: the hook and the checks in CI are `checks`, every other change has no scope, and a topic gets a scope only when changes to it keep coming back.

The project owner chose `forge` so that the scope does not have to change when Wongchon supports another platform.

## Consequences

- Commits made before this decision keep `git`. To see the whole history of these rules, search for both names.
- Supporting another platform does not need a new scope. It still needs a new ADR that replaces [ADR-0002](0002-support-github-only.md).
- The skill `git-workflow` keeps its name.
