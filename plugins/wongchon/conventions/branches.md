# Branches

Branch names follow [Conventional Branch 1.1.0](https://conventionalbranch.org/).

```text
<type>/<description>
```

## Type

| Type | Use for |
|---|---|
| `feat/` | A new feature |
| `fix/` | A bug fix |
| `hotfix/` | An urgent fix for production |
| `release/` | Preparing a release, such as `release/v1.2.0` |
| `chore/` | Everything else, including documentation, tests, and refactoring |

These are not the same as commit types. There is no `docs/` branch, for example. Use `chore/`.

Use a type from the table for branches created by AI agents too. A name should say what the work is, not which tool did it.

Some tools create a branch with a name of their own, such as `claude/bright-fox-a1b2` or `worktree-bright-fox`. Rename it before the first push:

```bash
git branch -m feat/export-to-csv
```

Keep the tool's name only when the branch is already pushed, or when the environment does not allow pushing to another branch.

## Description

- Say what the branch is for in a few words, such as `feat/export-to-csv`.
- Use only lowercase letters, numbers, hyphens, and dots. Do not start or end with a hyphen or a dot, or put two of them next to each other.
- Include the issue number when there is one, such as `fix/issue-12-login-timeout`.

## Use

- Create every branch from the latest `main`. Never commit to `main` directly.
- Use one branch for one topic.
- Merge within a couple of days. If the work takes longer, split it.
