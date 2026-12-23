# ADR-0018: Keep running evals by hand

Status: Accepted

## Context

[ADR-0012](0012-test-every-skill-with-evals.md) requires evals for every skill, run by hand, and planned to run them in CI in v0.1. CI needs an API key and pays for every run. The thirteen cases cost about $0.30 on Claude Haiku 5.5 without the baseline, and about $7 for the full run.

## Considered options

- **By hand only:** no extra cost in CI, but someone can forget to run them.
- **Haiku in CI on every relevant push, and the full run by hand:** cannot be forgotten and is cheap, but shows only the problems that appear on Haiku.
- **Haiku on every relevant push, and one full run for each pull request, all in CI:** nothing to run by hand, but costs several times more.
- **The full run in CI on every relevant push:** the most complete and the most expensive.

## Decision

Run evals by hand only. The project owner does not want to add a budget for running them in CI.

This drops only the plan to use CI. The other rules in ADR-0012 still apply.

## Consequences

- The repository needs no API key.
- The reviewer has to check that the pull request reports the eval results when a skill or a convention changed.
