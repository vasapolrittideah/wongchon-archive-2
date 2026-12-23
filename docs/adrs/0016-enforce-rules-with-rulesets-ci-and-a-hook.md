# ADR-0016: Enforce rules with rulesets, CI, and a hook

Status: Accepted

## Context

Until now the rules were only text. Agents could ignore them, and reviewers had to notice. v0.1 adds checks, so each rule needs a place where it is enforced.

GitHub rulesets can check commit messages and branch names only on GitHub Enterprise. Public repositories on the free plan can still require pull requests, squash merging, and passing checks. Private repositories on the free plan have no rulesets.

## Considered options

- **Each rule where it fits best:** gives agents early feedback and has checks that are hard to avoid. There are three mechanisms to maintain.
- **Rulesets and CI only:** simpler, but nothing stops an agent from merging.
- **Hooks for every rule:** the fastest feedback, but more risk of blocking correct work, and an agent can avoid a hook, for example by running a script.

## Decision

| Rule | Enforced by | Left to a human |
|---|---|---|
| Changes reach `main` through a squash merged pull request | Ruleset. A hook also blocks pushes to `main` | |
| Agents never merge, turn on auto-merge, or approve | Hook that also blocks when it fails to run | Merging |
| Pull request title format | CI | Whether the title fits the change |
| Branch name format | CI, which accepts tool prefixes such as `claude/`. A hook warns before the push | Whether the exception was justified |
| Pull request headings, no checkboxes, no links to AI chat sessions | CI | Whether the description is good |
| Format of commits on a branch | Hook, when it can read the message | |
| ADRs, pull request size, changes to `.github/` | | All of it |

The CI check is a shell script of our own. It can cover the title, the branch, and the headings in one place without third-party code.

The project owner chose the recommended option, based on the tradeoffs above. No other reasons were given.

## Consequences

- A repository admin has to create the ruleset, because Claude Code cloud sessions cannot change repository settings.
- The hook has to cover `git`, `gh`, and the GitHub tools of any MCP server. In a test with Claude Code 2.1.357 on Linux, one plugin hook blocked both a Bash command and an MCP tool, also in `bypassPermissions` mode.
- A hook that fails to run lets the command through unless it sets `onFailure` to `block`.
- CI does not see a title that is edited in GitHub's squash dialog.
- CI does not check the commits on a branch, because squash merging drops their messages.
