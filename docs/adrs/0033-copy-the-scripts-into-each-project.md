# ADR-0033: Copy the scripts into each project and update them with init

Status: Accepted

## Context

The hook and the CI checks run scripts from the plugin. In an adopter's repository, the hook is set in `.claude/settings.json`. The path of an installed plugin [changes with every version](https://code.claude.com/docs/en/plugins/loading.md), and cloud sessions may not have the plugin at all, so the hook needs its script in the repository.

Copies get out of date, which is why [ADR-0001](0001-build-a-claude-code-plugin.md) did not choose a template repository. The init command therefore also needs a rule for running it again.

## Considered options

For the scripts that CI runs:

- **Copy them next to the script of the hook:** the hook and CI always use the same version of the rules. Someone has to run init again to update them.
- **Call an action in Wongchon's repository:** nothing to copy, and Dependabot can update it. It needs a release process first, and CI could follow other rules than the hook.

For files that already exist:

- **Never change them:** safe, but nothing can be updated.
- **Decide by who owns the file:** easy to explain, and needs only the installed version. Changes that an adopter makes to Wongchon's files are lost, but show up in the diff.
- **Record a hash of every file:** shows exactly which files were changed. More complex than this few files need.

## Decision

Copy the scripts for the hook and for CI into one place in the adopter's repository. Running init again updates them.

| Owner | Files | When the file exists |
|---|---|---|
| Wongchon | The scripts and Wongchon's own workflow | Replace it |
| The project | The templates, `CLAUDE.md`, and `.claude/settings.json` | Show the difference and ask |

Init records which version of Wongchon it installed.

The project owner chose the recommended options, based on the tradeoffs above. No other reasons were given.

## Consequences

- An update of the plugin changes the skills at once, but the scripts only after init runs again. Until then, the two can follow different rules.
- Wongchon's workflow is a file of its own, so that replacing it never touches the workflows of the project.
- Where the scripts and the version are kept is decided when the command is written.
