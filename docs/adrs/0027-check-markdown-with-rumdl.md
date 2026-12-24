# ADR-0027: Check and format Markdown with rumdl

Status: Accepted

## Context

Almost everything in this repository is Markdown, and nothing checked its format or its links. The repository has no `package.json`. Paragraphs are one long line each, and tables are not padded.

The options were tried on a copy of the repository in December 2026.

## Considered options

- **rumdl:** a linter and a formatter in one program, without Node. It left the long lines and the tables alone, and reported a link to a missing file. It is [in Beta](https://github.com/rvben/rumdl/blob/main/docs/stability.md), and a minor version may change its behavior.
- **markdownlint-cli2:** the more cautious choice. It needs Node 22 or Docker, fixes only some problems, and did not report the link to a missing file. It is also below version 1.0.
- **markdownlint-cli2 with Prettier:** the strictest format. There are two tools to maintain, and Prettier pads every table, so changing one cell can change the whole table in the diff.
- **dprint:** can leave tables alone, but it is only a formatter, so a linter is still needed.

## Decision

Use rumdl for this repository only. CI runs `rumdl check` on every pull request and does not fix anything. Two rules are off in `.rumdl.toml`: MD013 (line length) and MD041 (the first line is a heading).

The project owner chose the recommended option, based on the tradeoffs above. No other reasons were given.

## Consequences

- The version is pinned in the workflow, for both the action and the program, and in `README.md`. Update them together.
- CI now runs third-party code, which the check in [ADR-0016](0016-enforce-rules-with-rulesets-ci-and-a-hook.md) avoided. The action is pinned to a commit, and the job can only read the repository.
- Some fixes [change how a file renders](https://github.com/rvben/rumdl#pre-commit), so the diff has to be read after `rumdl fmt`.
- A repository admin has to add the check to the ruleset for `main` before it can block a merge.
- Adopters do not receive the check or its settings.
