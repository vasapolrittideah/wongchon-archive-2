# Architecture Decision Records

An ADR (Architecture Decision Record) captures one decision: what was chosen, what else was considered, and why. Here it covers any decision that later work depends on, including process and tooling, not only architecture.

## Format

Name the file `NNNN-short-title.md`. Numbers are consecutive and never reused.

```markdown
# ADR-NNNN: Short title

Status: Accepted

## Context
## Considered options
## Decision
## Consequences
```

`Status` is one of:

- `Proposed`: waiting for the project owner
- `Accepted`: in force
- `Superseded by [ADR-NNNN: Short title](NNNN-short-title.md)`: replaced

## Linking to an ADR

Use the number and the title as the link text, so readers know what the decision is without opening it:

```markdown
[ADR-NNNN: Short title](NNNN-short-title.md)
```

## Changing a decision

Do not rewrite an accepted ADR. Write a new one, then change only the status of the old one to point to it.

## Index

- [ADR-0001: Build Wongchon as a Claude Code plugin](0001-build-a-claude-code-plugin.md)
- [ADR-0002: Support GitHub only](0002-support-github-only.md)
- [ADR-0003: Keep the plugin in a subfolder](0003-keep-the-plugin-in-a-subfolder.md)
- [ADR-0004: Keep conventions in one flat folder at the plugin root](0004-keep-conventions-at-the-plugin-root.md)
- [ADR-0005: Write the repository in English](0005-write-the-repository-in-english.md)
- [ADR-0006: Record decisions as ADRs](0006-record-decisions-as-adrs.md)
