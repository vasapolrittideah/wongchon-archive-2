# ADR-0011: Let each project choose its language

Status: Accepted

## Context

This repository is written in English ([ADR-0005](0005-write-the-repository-in-english.md)). Projects that adopt Wongchon may belong to teams that work entirely in another language.

## Considered options

- **Each project chooses one language:** fits every team, but projects differ from each other.
- **English everywhere:** every project looks the same, but some teams would find it hard to use.

## Decision

Each project chooses its own language and uses it for everything in the repository.

## Consequences

- Agents must find out the project's language before writing. They look in `CLAUDE.md`, then in existing commits and documents, and ask if it is still unclear.
- The fixed parts, such as commit types and pull request headings, stay in English.
