# ADR-0021: Write issues in two formats

Status: Accepted

## Context

Wongchon has standards for commits, branches, and pull requests, but none for issues. AI agents write issues through the API or an MCP tool, and neither of them applies an issue template, so the rules have to be in a skill.

Large open source projects mostly separate bug reports from other issues. Almost all of them ask why a change is needed. Acceptance criteria are rare there, but [GitHub](https://docs.github.com/en/copilot/tutorials/coding-agent/get-the-best-results) recommends them for issues that an agent will work on.

## Considered options

- **Two formats, one for work and one for bugs:** agents know when the work is done, and a bug report keeps its steps to reproduce. There are two formats to remember.
- **One format for every issue:** the easiest to remember, but a bug report could miss the steps to reproduce.
- **A clear title with an optional description:** the fastest, but a new AI session does not know the background.

For extra headings:

- **`Starting points`, for files and examples that help:** saves the agent a search. Wrong information leads it to the wrong place, and an agent can usually find the files by itself.
- **`Verification`, as in a pull request:** repeats what `Done when` already says.

## Decision

| Work and features | Bugs |
|---|---|
| `Why` | `Steps to reproduce` |
| `Done when` | `Expected` |
| `Out of scope`, when needed | `Actual` |
| | `Environment`, when it matters |

- Every point under `Done when` can be checked. The `Verification` section of the pull request answers each of them.
- The title says what and where, so that a reader understands it without opening the issue. Work is written as a command. A bug names the problem, not the fix.
- A title has at most 72 characters and no prefix such as `feat:` or `[Bug]`.
- One issue covers one problem, and its description stays up to date instead of leaving decisions in the comments.

The project owner chose the recommended format and asked for titles that are not too short to understand. The project owner left out both extra headings. The reason for leaving out `Starting points` was not recorded.

## Consequences

- A script can check the headings, the length, and the prefix, but not whether a title is clear.
- We found no study that measures whether `Done when` or `Out of scope` improves the result.
- The pull request convention has to say that `Verification` answers `Done when`.
