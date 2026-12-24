# Issues

An issue tells someone who knows nothing about the background what is needed and when it is done. That reader is often a new AI session.

Write one issue for each problem. If two parts can be finished separately, they are two issues.

## Title

A reader should understand the title without opening the issue. Say what and where.

| Kind | Write | Example |
|---|---|---|
| Work or a feature | A command that says what to do | `Add CSV export to the reports page` |
| A bug | What goes wrong, not how to fix it | `Reports page shows yesterday's totals after a refresh` |

- Avoid titles that are too short or too vague to act on, such as `Export`, `Reports bug`, or `Improve the checkout`.
- Put code in backticks, such as names in the code, file names, paths, and commands: ``Explain `GLOSSARY.md` in the README``.
- Keep it within 72 characters. Backticks do not count.
- Do not add a prefix such as `feat:` or `[Bug]`. The type of the issue says that.

## Description

Use these headings in this order, and keep them in English. Leave out an optional heading that does not apply. Do not add others, and do not leave one empty.

Work or a feature:

| Heading | Answers | Include |
|---|---|---|
| `## Why` | What problem does this solve, and for whom? | Always |
| `## Done when` | How can someone tell that it is finished? | Always |
| `## Out of scope` | What could be mistaken for part of this, but is not? | When it is not obvious |

A bug:

| Heading | Answers | Include |
|---|---|---|
| `## Steps to reproduce` | What exactly makes it happen? Use as few steps as possible | Always |
| `## Expected` | What should happen? | Always |
| `## Actual` | What happens instead? Include the exact error text | Always |
| `## Environment` | Which version, browser, or system? | When it matters |

**Done when** lists results, not steps of the work. Someone has to be able to check each point. `The file opens in Excel with one row for each order` can be checked. `The export works well` cannot. If a point needs a certain command or tool to check it, name it there.

## Only what is known

Do not make up steps, causes, or requirements. If something that a required heading needs is missing, ask the person. If there is no answer yet and nothing else to write under that heading, write "Not known yet" there, and say so when you hand over the issue.

`Done when` holds only what has to be true, never an open question. Ask about details that are still open in chat. If one of them stops the work from starting, use the label `needs-decision`.

If you think you know the cause of a bug, still report what happens. Mark the cause as a guess.

## Type

Set the type of the issue: `Bug`, `Feature`, or `Task` for everything else. A project can have other types, which this command lists:

```bash
gh api repos/<owner>/<repo>/issue-types --jq '.[].name'
```

Create the issue with its type:

```bash
gh issue create --title "<title>" --body-file <file> --type Bug
```

Use the API instead when `gh issue create --help` does not list `--type`, or when the environment blocks `gh issue`, as Claude Code cloud sessions do:

```bash
gh api repos/<owner>/<repo>/issues -f title="<title>" -F body=@<file> -f type=Bug
```

Put a title that contains backticks in single quotes. Inside double quotes, the shell runs the text between them as a command.

To add a label, use `--label needs-decision` with the first command, or `-f "labels[]=needs-decision"` with the second.

GitHub drops the type and the labels without an error when the author is not allowed to set them. Read the issue back after creating it, and tell the person if something is missing.

## Labels

| Label | Use for |
|---|---|
| `needs-decision` | Work that cannot start until a person decides something. Write the question under `Why`. Remove the label after the decision |

Do not use labels for what GitHub already has a field for, such as the type.

A project can list more labels in its `CLAUDE.md`. Use only labels that exist. Never create one. Propose it to the person you work for instead. The one exception is `/wongchon:setup-project`, which creates `needs-decision` after the person has agreed.

## After it is created

- When something is decided or changes, update the description. A reader should not have to collect the answer from the comments.
- A pull request closes the issue, as described in `pull-requests.md`.

## Example

Title: `Add CSV export to the reports page`

```markdown
## Why

Accountants copy the monthly report into a spreadsheet by hand, which takes about an hour and causes mistakes.

## Done when

- A button on the reports page downloads the report that is shown
- The file opens in Excel with one row for each order
- Thai product names are readable in the file

## Out of scope

- Exporting to PDF
```
