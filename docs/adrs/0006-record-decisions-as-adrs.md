# ADR-0006: Record decisions as ADRs

Status: Accepted

## Context

Most decisions are made in chat between the project owner and an AI agent. A new session does not see earlier chats, so the reasons would be lost and settled questions would come up again.

## Considered options

For the format:

- **[Nygard](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions):** Status, Context, Decision, and Consequences. Simple, but has no place for the options that were not chosen.
- **[MADR](https://adr.github.io/madr/):** Context and Problem Statement, Considered Options, and Decision Outcome. Maintained and documented, but consequences are optional.
- **A mix of both:** complete, but matches neither standard exactly.

For the folder:

- **`docs/decisions/`:** clear to people who do not know the term ADR.
- **`docs/adrs/`:** short, and tells people who know ADRs what format to expect.

## Decision

Use the mixed format in `docs/adrs/`: a `Status` line, then Context, Considered options, Decision, and Consequences.

## Consequences

- Existing ADR tools may not understand the format.
- An accepted ADR is replaced by a new one instead of being rewritten, so the history of a decision stays readable.
