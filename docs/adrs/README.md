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
- `Superseded by [ADR-NNNN](NNNN-short-title.md)`: replaced

## Linking to an ADR

Use only the number as the link text:

```markdown
[ADR-NNNN](NNNN-short-title.md)
```

In a list of ADRs, add the title after the link.

## Changing a decision

Do not rewrite an accepted ADR. Write a new one, then change only the status of the old one to point to it.

## Index

- [ADR-0001](0001-build-a-claude-code-plugin.md): Build Wongchon as a Claude Code plugin
- [ADR-0002](0002-support-github-only.md): Support GitHub only
- [ADR-0003](0003-keep-the-plugin-in-a-subfolder.md): Keep the plugin in a subfolder
- [ADR-0004](0004-keep-conventions-at-the-plugin-root.md): Keep conventions in one flat folder at the plugin root
- [ADR-0005](0005-write-the-repository-in-english.md): Write the repository in English
- [ADR-0006](0006-record-decisions-as-adrs.md): Record decisions as ADRs
- [ADR-0007](0007-use-conventional-commits.md): Use Conventional Commits
- [ADR-0008](0008-use-conventional-branch.md): Use Conventional Branch
- [ADR-0009](0009-keep-the-details-in-the-pull-request.md): Keep the details in the pull request
- [ADR-0010](0010-squash-merge-by-a-human.md): Squash merge, by a human only
- [ADR-0011](0011-let-each-project-choose-its-language.md): Let each project choose its language
- [ADR-0012](0012-test-every-skill-with-evals.md): Test every skill with evals
