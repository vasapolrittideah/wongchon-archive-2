# ADR-0025: Use backticks for code, paths, and commands in titles

Status: Accepted

## Context

Titles of issues, pull requests, and commits often name code, such as `GLOSSARY.md`. The conventions did not say how to write it. Titles are limited to 72 characters ([ADR-0007](0007-use-conventional-commits.md), [ADR-0021](0021-write-issues-in-two-formats.md)).

## Considered options

Not recorded. The project owner stated the rule directly.

## Decision

Put code, file names, paths, commands, and similar text in backticks in the titles of issues, pull requests, and commits. Backticks do not count toward the 72 characters.

This is for text that has to be typed exactly as it is, such as `find_users()` or `git push`. Names of products and ordinary words, such as GitHub or hook, stay as they are.

## Consequences

- In a shell, text in backticks inside double quotes runs as a command, so the conventions tell agents to use single quotes.
- The hook and the check in CI count a title without its backticks. They cannot tell when backticks are missing.
- `git log` and other tools that do not render Markdown show the backticks, and such a title can be slightly wider than 72 characters there.
- Titles written before this decision stay as they are.
