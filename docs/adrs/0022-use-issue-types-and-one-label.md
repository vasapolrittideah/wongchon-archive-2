# ADR-0022: Use issue types and one label

Status: Accepted

## Context

GitHub gives a new repository ten labels, such as `bug` and `enhancement`. It also has a Type field with Bug, Feature, and Task, which personal accounts can use [since November 2026](https://github.blog/changelog/2026-11-11-issue-types-and-fields-are-available-for-personal-accounts/). Using both for the same thing lets them contradict each other.

## Considered options

- **The Type field, and one label for what GitHub has no field for:** nothing is recorded twice. The field is new, so older tools may not support it.
- **The default labels:** work everywhere, but repeat the Type field.
- **Labels with a prefix, such as `area:` and `priority:`:** suit projects with many issues or teams, but have to be created and maintained in every repository.

## Decision

- The Type field says what kind of issue it is.
- `needs-decision` is the only standard label. It marks an issue that waits for a person to decide.
- AI agents may add a label that exists, but never create one.
- A project that needs more labels lists them in its `CLAUDE.md`.

The project owner chose the recommended option, based on the tradeoffs above. No other reasons were given.

## Consequences

- One filter shows every issue that waits for a decision.
- GitHub drops the type without an error when the author has no push access, so an agent has to read the issue back.
- Every project that adopts Wongchon needs the label. Creating it is a candidate for the init command in v0.2.
