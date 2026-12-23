# ADR-0014: Use only the commit scopes that a project lists

Status: Accepted

## Context

[ADR-0007](0007-use-conventional-commits.md) chose Conventional Commits, which allow an optional scope, as in `fix(pricing): ...`. The convention did not say when to use one or which names are allowed. Agents could each invent their own, and the checks planned for v0.1 would have nothing to compare a scope with.

## Considered options

When a project uses scopes:

- **Only when the project lists them:** large projects can show which part changed, small ones do nothing, and a script can check the names. Projects that want scopes have to maintain a list.
- **Never:** the simplest, and leaves more room in the title. In a large project, the title does not show which part changed.
- **Always:** every title looks the same. Scopes use up part of the 72 characters, and a change that touches several parts has no clear scope.

When a project has a list:

- **Use a scope when the change is about exactly one:** the title never gives wrong information. A script can check that a scope is in the list, but not that one is missing.
- **Require a scope every time:** a script can check everything. Every project needs a scope for changes that fit nowhere else, and a change to several parts has to pick one.

## Decision

Use a scope only when the project lists its scopes in its `CLAUDE.md`, and only when the change is about exactly one of them. Otherwise leave the scope out. Agents never invent a scope.

The project owner chose the recommended option for both questions, based on the tradeoffs above. No other reasons were given.

## Consequences

- A project that used scopes before adopting Wongchon has to list them to keep using them.
- A hook or CI can check that a scope is in the list, but cannot tell when one was forgotten.
- The same rule applies to pull request titles, because they follow the commit format.
