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

An AI tool's own prefix, such as `claude/`, is allowed only when the tool sets the branch name. When you choose the name, use a type from the table.

## Description

- Say what the branch is for in a few words, such as `feat/export-to-csv`.
- Use only lowercase letters, numbers, hyphens, and dots. Do not start or end with a hyphen or a dot, or put two of them next to each other.
- Include the issue number when there is one, such as `fix/issue-12-login-timeout`.

## Use

- Create every branch from the latest `main`. Never commit to `main` directly.
- Use one branch for one topic.
- Merge within a couple of days. If the work takes longer, split it.
