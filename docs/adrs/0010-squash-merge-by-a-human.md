# ADR-0010: Squash merge, by a human only

Status: Accepted

## Context

AI agents do most of the work, and humans are accountable for the result. The history of `main` should be easy to read, and the point of approval should be clear.

## Considered options

For the merge method:

- **Squash:** one commit for each pull request. The separate commits remain only in the pull request.
- **Merge commit:** keeps every commit, but the history is harder to read.
- **Rebase:** a linear history that keeps every commit, but rewrites them and loses their verified signatures.

For who merges:

- **A human, always:** a clear approval for every change, but each one waits for a person.
- **An agent, when told to or when checks pass:** faster, but approval becomes less clear.

## Decision

Allow squash merging only. A human always merges, and merging counts as approval. An agent that is asked to merge gives the person the link to the pull request instead.

## Consequences

- Requiring a formal approval does not suit a project with one maintainer, because GitHub does not let authors approve their own pull requests, and an agent may open them from the maintainer's account.
- GitHub adds a `Co-authored-by` line for Claude even when the default message is set to the title only. We accept it.
