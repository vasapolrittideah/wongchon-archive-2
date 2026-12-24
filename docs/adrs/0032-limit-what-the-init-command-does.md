# ADR-0032: Let the init command change files and report GitHub settings

Status: Accepted

## Context

Adopters need files in their own repository before the standards work, such as the pull request template, the CI workflow, and the hook ([ADR-0019](0019-affect-only-projects-that-use-wongchon.md)). The roadmap planned an init command for this, but left open how much it sets up and what it asks.

We found no way for a plugin to write files into a repository when it is installed, so a person has to start the command.

## Considered options

For what the command does:

- **Only add files:** the simplest, but adopters have to edit the settings and create the label themselves.
- **Add files, edit the settings in the repository, and create the label, but only report the settings on GitHub:** almost everything works afterwards. An admin still has to change the settings on GitHub.
- **Change the settings and rulesets on GitHub too:** the most complete, but it needs admin rights, and Claude Code cloud sessions block these changes.

For what it asks:

- **Who can approve, which areas are high risk, and how to run the tests:** the earlier plan. No skill uses the first two answers yet.
- **The language of the project and how to run the tests, only when it cannot find them:** every answer is used. The other two questions have to be asked later.

## Decision

The command is a skill, `/wongchon:init`, that only a person can start. It works on a branch, so that a person reviews the result before it is merged.

| Part | What the command does |
|---|---|
| Templates for pull requests and issues, the CI workflow, the hook, and the permission for the skills | Adds them |
| The label `needs-decision` | Asks, then creates it |
| Commit scopes | Proposes a list only when earlier commits already use scopes |
| `GLOSSARY.md` | Does not create it. `define-term` does that with the first word |
| Merge settings and the ruleset | Checks them and says what to change |

It asks for the language and for how to run the tests, and only when it cannot find them in the repository.

The project owner chose the recommended options, based on the tradeoffs above. No other reasons were given.

## Consequences

- Creating the label is an exception to the rule in [ADR-0022](0022-use-issue-types-and-one-label.md) that agents never create one. `conventions/issues.md` has to say so when the command is written.
- Who can approve and which areas are high risk are asked for when a stage that uses the answers is added.
- [Cloud sessions do not add the marketplaces that a repository declares](https://code.claude.com/docs/en/cloud-environments.md). The command has to tell adopters that the skills need the plugin on their claude.ai account there.
- Creating a label from a cloud session has not been tested.
