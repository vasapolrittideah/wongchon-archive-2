# ADR-0023: List only the scopes that recur

Status: Superseded by [ADR-0038](0038-use-forge-checks-and-roadmap-as-scopes.md)

## Context

[ADR-0015](0015-scope-commits-by-topic.md) gave this repository one commit scope for each topic, and a new one for each new standard. Of the first five commits on `main` after that, four had the scope `git`: a rule for commits, the check in CI, the move to Python, and the hook. The scope said little about what changed. `adrs` and `evals` were not used, and `issues` would have been used rarely.

## Considered options

- **Only topics that keep changing:** each scope tells the reader something. Someone has to notice when a new one is worth adding.
- **One for each standard, as before:** predictable, but several are rarely used, and `git` stays too broad.
- **The name of the folder:** easy to pick for a change in one folder. Most changes here touch several, and a name such as `conventions` does not say which rule changed.
- **No scopes:** the simplest, and enough for a small repository, but it drops what [ADR-0015](0015-scope-commits-by-topic.md) wanted.

For the rules on branches, commits, pull requests, and merging:

- **`git`:** short. It could be read as the tool.
- **`git-workflow`:** matches the name of the skill, but leaves only 52 of the 72 characters for a title such as `feat(git-workflow): ...`.

## Decision

Use `git`, `checks`, and `roadmap`. The hook and the checks in CI move from `git` to `checks`. Every other change has no scope. The list is in `CLAUDE.md`.

The project owner chose the recommended list, and was concerned about how many characters `git-workflow` takes. No other reasons were given.

## Consequences

- Commits made before this decision keep their scopes, so the hook appears under `git` in older history.
- A new standard starts without a scope, and gets one when changes to it keep coming back.
- The rule for other projects in [ADR-0014](0014-use-only-listed-commit-scopes.md) does not change.
