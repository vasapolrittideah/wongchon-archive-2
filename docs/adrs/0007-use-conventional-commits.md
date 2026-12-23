# ADR-0007: Use Conventional Commits

Status: Accepted

## Context

AI agents write most commits. The format has to be the same in every project and simple enough for a script to check later.

## Considered options

- **[Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/):** a published standard that scripts can check and that maps to version numbers. Authors have to learn the types.
- **Free-form titles, such as "Add export button":** read naturally, but little can be checked automatically.

## Decision

Use Conventional Commits with a fixed list of types. Titles are commands of at most 72 characters.

## Consequences

- A hook or CI can check the format in v0.1.
- Version numbers and changelogs could later be generated from commits.
