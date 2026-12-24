# ADR-0029: Check the numbers of ADRs in CI

Status: Accepted

## Context

[ADR-0016](0016-enforce-rules-with-rulesets-ci-and-a-hook.md) left everything about ADRs to a human. Several sessions now work on this repository at the same time, and twice in one day two pull requests took the same number. Nothing checked it, and an agent happened to notice.

## Considered options

- **Check the numbers and the list in CI:** a number that is used twice cannot reach `main`. The second pull request still has to change its number.
- **Leave it to a human, as before:** nothing to maintain, but a duplicate is easy to miss.

## Decision

A script checks that no number is used twice, and that the list in `docs/adrs/README.md` matches the files. It runs in the check `Pull request rules`, which is already required. Whether a decision needs an ADR, and whether the ADR is good, is still left to a human.

The project owner chose the recommended option, based on the tradeoffs above. No other reasons were given.

## Consequences

- Two branches can still take the same number. The second one fails after it has merged `main`, and the message gives the next free number.
- The script is part of the plugin, but other projects have to add it to their own CI. That is a candidate for the init command in v0.2.
