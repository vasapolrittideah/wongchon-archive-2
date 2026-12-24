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

## Scope

A scope names the part of the project that changed, as in `fix(pricing): round discounts to the nearest cent`. Use one only when the project lists its scopes in its `CLAUDE.md`:

```markdown
## Commit scopes

- `pricing`: prices and discounts
- `checkout`: the cart and payment
```

- Read the list before you write the first commit.
- Decide by what the change is about, not by which files it touches. Renaming a pricing function is about `pricing`, even when a file in checkout calls it.
- When the change is about exactly one scope in the list, use that scope.
- When it is about several scopes or none, leave the scope out.
- When the project has no list, never use a scope, even if earlier commits have one.
- Do not invent a scope. Propose a new one to the person you work for instead.

## Title

- Write a command that completes "If applied, this commit will ...".
- Name what actually changes. Avoid vague titles such as `fix: fix bug` or `chore: update files`.
- Put code in backticks, such as names in the code, file names, paths, and commands: ``docs: explain `GLOSSARY.md` ``.
- Keep the whole first line within 72 characters. Backticks do not count.
- Start in lowercase after the colon, and do not end with a period.

In a shell, backticks inside double quotes run the text as a command. Use single quotes, or read the message from standard input when it contains a single quote:

```bash
git commit -m 'fix: return an empty list from `find_users`'
```

## Body

Add a body when the title does not explain why the change is needed. Leave a blank line after the title, wrap lines at 72 characters, and explain what and why, not how.

## Issues

To mention an issue, use the footer `Refs: #12`. Put closing keywords such as `Closes: #12` in the pull request, not in a commit.

## Breaking changes

Add `!` before the colon, as in `feat!: drop support for Node 18`, and explain the change in a `BREAKING CHANGE: <description>` footer.

## Size of a commit

One commit makes one logical change, and the project still works after it.

## Language

Use one language for everything in the repository, including commits, pull requests, and documents. Each project chooses its own. The types and other fixed keywords stay in English.

## Example

```text
fix: reject expired tokens at login

Tokens were only checked when they were created, so a stolen token
worked forever.
```
