# Commits

Commits follow [Conventional Commits 1.0.0](https://www.conventionalcommits.org/en/v1.0.0/).

```text
<type>(<optional scope>): <title>

<optional body>

<optional footers>
```

## Type

| Type | Use for |
|---|---|
| `feat` | A new feature |
| `fix` | A bug fix |
| `docs` | Documentation only |
| `refactor` | A code change that neither fixes a bug nor adds a feature |
| `perf` | A performance improvement |
| `test` | Adding or correcting tests |
| `build` | The build system or dependencies |
| `ci` | CI configuration |
| `chore` | Anything else that does not change behavior |

Do not invent other types. If two types fit, the commit probably does two things. Split it.

## Title

- Write a command that completes "If applied, this commit will ...".
- Name what actually changes. Avoid vague titles such as `fix: fix bug` or `chore: update files`.
- Keep the whole first line within 72 characters.
- Start in lowercase after the colon, and do not end with a period.

## Body

Add a body when the title does not explain why the change is needed. Leave a blank line after the title, wrap lines at 72 characters, and explain what and why, not how.

## Issues

To mention an issue, use the footer `Refs: #12`. Put closing keywords such as `Closes: #12` in the pull request, not in a commit.

## Breaking changes

Add `!` before the colon, as in `feat!: drop support for Node 18`, and explain the change in a `BREAKING CHANGE: <description>` footer.

## Scope of a commit

One commit makes one logical change, and the project still works after it.

## Language

Use one language for everything in the repository, including commits, pull requests, and documents. Each project chooses its own. The types and other fixed keywords stay in English.

## Example

```text
fix: reject expired tokens at login

Tokens were only checked when they were created, so a stolen token
worked forever.
```
