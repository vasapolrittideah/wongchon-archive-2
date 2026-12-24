# ADR-0030: Require branches to be up to date before merging

Status: Accepted

## Context

The ruleset for `main` ([ADR-0016](0016-enforce-rules-with-rulesets-ci-and-a-hook.md)) required the checks in CI to pass, but a pull request could pass them on an older `main`. Several sessions now open pull requests at the same time. Two of them can pass on their own and still break something together without a merge conflict. The check for ADR numbers ([ADR-0029](0029-check-the-numbers-of-adrs-in-ci.md)) also finds a duplicate only after the branch has merged `main`.

## Considered options

- **Require an up-to-date branch:** the checks run on what will be on `main`. After each merge, every other open pull request has to be updated and checked again.
- **Do not require it, as before:** less waiting, and enough when only one pull request is open at a time.

## Decision

The ruleset for `main` has **Require branches to be up to date before merging** turned on.

The project owner chose the recommended option, based on the tradeoffs above. No other reasons were given.

## Consequences

- After a merge, someone has to update the other open pull requests, with **Update branch** on GitHub or by merging `main` into the branch.
- The checks take less than a minute, so the extra wait is short. If many pull requests are open at once, this has to be considered again.
- This applies to this repository only. The convention for merging does not ask other projects for it.
