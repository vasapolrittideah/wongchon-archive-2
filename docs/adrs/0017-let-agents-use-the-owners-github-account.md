# ADR-0017: Let agents use the owner's GitHub account

Status: Accepted

## Context

Only a human merges ([ADR-0010](0010-squash-merge-by-a-human.md)). In this repository, agents work through the project owner's GitHub account, so GitHub cannot tell the two apart. GitHub also has no permission that allows pushing a branch but not merging.

## Considered options

- **Keep the owner's account:** nothing to set up. A hook is the only technical barrier that stops an agent from merging.
- **Give agents their own account or GitHub App:** a ruleset could then let only the owner merge. It takes more setup, and we have not tested it, including in Claude Code cloud sessions.

## Decision

Agents keep using the owner's account.

The project owner chose the recommended option, based on the tradeoffs above. No other reasons were given.

## Consequences

- An agent that avoids the hook, for example with a script, can still merge. The rule in `merging.md` still applies to it.
- Where the hook is not loaded, only the text of the rule stops an agent from merging.
- Requiring an approval would block every pull request, because authors cannot approve their own.
