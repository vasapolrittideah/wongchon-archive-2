# ADR-0013: Require ADRs for decisions that meet the criteria

Status: Accepted

## Context

This repository records its decisions as ADRs ([ADR-0006](0006-record-decisions-as-adrs.md)). Wongchon also ships an ADR convention, so it has to say whether projects that adopt Wongchon must write them.

## Considered options

- **Required when a decision meets the criteria:** every project has a record of its reasons, and agents know clearly when to write one. It needs good criteria, or there will be too many ADRs.
- **Encouraged only:** lighter, and suits small projects. Projects will differ, and agents tend to skip what is optional.
- **Chosen by each project during installation:** the most flexible. It has to wait for the init command in v0.2, and leaves two sets of rules to maintain.

## Decision

Projects that adopt Wongchon must write an ADR when a decision meets the criteria in [`conventions/adrs.md`](../../plugins/wongchon/conventions/adrs.md). Agents do not see old chats, so reasons that are not written down are lost with every new session.

## Consequences

- There is one set of rules for every project, and it does not depend on the init command.
- Small projects have to write ADRs too.
- The criteria decide how many ADRs are written. If there are too many, the criteria need to change.
