# ADR-0035: Name the init command `setup-project`

Status: Accepted

## Context

[ADR-0032](0032-limit-what-the-init-command-does.md) called the command `/wongchon:init`. The skill has not been written yet, so nobody uses the name. Once adopters do, changing it gets harder.

## Considered options

- **`init`:** short, and common in other tools. Claude Code has a command `/init` of its own, which creates a `CLAUDE.md`.
- **`setup-project`:** a verb and what it acts on, like `define-term`, `record-decision`, and `write-issue`. It is longer to type.

## Decision

Name the skill `setup-project`. A person starts it with `/wongchon:setup-project`.

The project owner chose it so that it matches the other skills.

## Consequences

- Only the name in ADR-0032 changes. The rest of that decision still applies.
- Earlier ADRs keep the word init. It means this skill.
