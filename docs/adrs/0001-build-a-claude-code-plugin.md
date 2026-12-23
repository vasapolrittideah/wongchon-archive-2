# ADR-0001: Build Wongchon as a Claude Code plugin

Status: Accepted

## Context

Wongchon defines how software is developed with AI agents, and many projects should follow the same process. The standards need a form that projects can adopt and keep up to date.

## Considered options

- **Claude Code plugin:** projects install it and receive updates. It ties Wongchon to Claude Code.
- **Template repository:** easy to start from, but each copy drifts from the standard over time.

## Decision

Build a Claude Code plugin. An init command will later add the files that must live in the adopter's repository, such as the pull request template.

## Consequences

- One update reaches every project that installs the plugin.
- Other AI agents are not supported.
- A `CLAUDE.md` inside a plugin is not loaded for adopters, so standards must be delivered through skills and hooks.
