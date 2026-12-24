# ADR-0036: Keep Wongchon's files in `.wongchon/`

Status: Accepted

## Context

`setup-project` copies scripts into the adopter's repository and records the installed version. [ADR-0033](0033-copy-the-scripts-into-each-project.md) left open where. The hook runs one of these scripts to check what an agent does, so an agent should not be able to change the check without a person noticing.

## Considered options

- **`.claude/wongchon/`:** next to the settings that use it. Claude Code [protects `.claude/`](https://code.claude.com/docs/en/permission-modes.md), so an agent cannot easily change the scripts, but a person has to approve more steps during the setup.
- **`.wongchon/`:** easy to see what belongs to Wongchon, and fewer steps to approve. It adds a folder to the root, and Claude Code does not protect it.

## Decision

Keep the scripts, their license, and the installed version in `.wongchon/`.

The hook runs its script from `origin/main`, as it does in this repository ([ADR-0019](0019-affect-only-projects-that-use-wongchon.md)). A change to the script then has no effect until a person has merged it.

The project owner chose the folder. The reason is not recorded.

## Consequences

- Some files have to stay where GitHub and Claude Code look for them: the templates and the workflow in `.github/`, and the settings and the rules in `.claude/`.
- Until the setup is merged, `origin/main` has no script. The hook then has to use the one in the working copy.
- The CI checks run the scripts from the pull request itself, so a reviewer has to look at changes in `.wongchon/`.
