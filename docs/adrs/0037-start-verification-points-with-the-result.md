# ADR-0037: Start every point of Verification with its result

Status: Accepted

## Context

Verification lists what was checked and what was not ([ADR-0009](0009-keep-the-details-in-the-pull-request.md)). The result was somewhere inside each sentence, so a reviewer had to read every point to find out what failed or was not tested. Emoji and checkboxes, which would show it at a glance, are not allowed there.

## Considered options

- **A result in bold at the start of each point:** easy to scan, works for one line or many, and is still plain text. The same few words are repeated.
- **A table with the result, the check, and the evidence:** the easiest to scan when there are many points. Long text and commands are hard to read in it, and it is too much for a small pull request.
- **Groups under Failed, Not tested, and Passed:** no repeated words, but the points no longer follow the order of `Done when` in the issue.

## Decision

Every point starts with `**Failed:**`, `**Not tested:**`, or `**Passed:**`, in this order, so that what needs attention comes first.

The project owner chose the recommended option, based on the tradeoffs above. No other reasons were given.

## Consequences

- Sorting by result also changes the order of the points from `Done when`. Each point still has its own bullet, so none of them gets lost.
- The labels stay in English in every project, like the headings.
- The check in CI does not look for the labels. It can be added if agents break the rule in real use.
- Pull requests written before this decision stay as they are.
