# ADR-0019: Affect only the projects that use Wongchon

Status: Accepted

## Context

A person who uses Wongchon in one project also works in others. By default, Claude Code installs a plugin for every project of that person, and a hook inside a plugin runs wherever the plugin is enabled. The merge hook from [ADR-0016](0016-enforce-rules-with-rulesets-ci-and-a-hook.md) would then block work in projects that never adopted the rules.

The hook also has to work in Claude Code cloud sessions, which do not add the marketplaces that a repository declares.

## Considered options

For turning on the hook:

- **In the `.claude/settings.json` of each project:** affects only that project, and is documented to work in cloud sessions with one repository. An edit to that file takes effect at once, and it does not work in sessions with several repositories or in Claude Projects threads.
- **As a plugin on the person's claude.ai account:** uses the released version, but affects every project of that person.
- **From the setup script of a cloud environment:** affects only that environment, but the documentation does not confirm that hooks installed this way run.

## Decision

Wongchon affects only the projects that use it. The project owner does not want it to affect other people's projects.

- The plugin contains the hook script but does not turn it on. Each project turns it on in its `.claude/settings.json`.
- The plugin is installed with `--scope project`.

## Consequences

- A project that adopts Wongchon needs the hook setting in its own repository. Adding it is a task for the init command in v0.2.
- In sessions with several repositories and in Claude Projects threads, only the text of the rules stops an agent from merging.
- The setting can run the script from `origin/main`. In a test with Claude Code 2.1.357, a broken working copy of the script then did not block other work.
