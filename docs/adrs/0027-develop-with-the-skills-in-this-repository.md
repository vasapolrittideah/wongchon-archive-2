# ADR-0027: Develop with the skills in this repository

Status: Accepted

## Context

The roadmap planned to develop this repository with a released version of the plugin, so that a hook being edited cannot block its own fix. The hook already runs its script from `origin/main` ([ADR-0019](0019-affect-only-projects-that-use-wongchon.md)), so that problem is solved. The open question was which version of the skills to use here.

## Considered options

- **The skills in the working copy:** nothing to set up, and a change to a skill can be tried at once. This repository does not use Wongchon the way an adopter does.
- **The plugin installed from `main`:** meets the same problems as an adopter. It has no effect in Claude Code cloud sessions, which do not add the marketplaces that a repository declares. An older installed skill may not match the conventions in the repository.
- **A tagged release:** the clearest version, but it needs a release process first, and there are no tags yet.

## Decision

Agents that work on this repository use the skills in the working copy. The hook keeps running from `origin/main`.

The project owner chose the recommended option, based on the tradeoffs above. No other reasons were given.

## Consequences

- A mistake in a skill affects the work in this repository as soon as it is written. It cannot block a command, because a skill is only text.
- Installing Wongchon as an adopter is tested in v0.2, with the trial in another project.
