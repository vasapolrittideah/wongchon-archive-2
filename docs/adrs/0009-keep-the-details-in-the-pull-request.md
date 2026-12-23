# ADR-0009: Keep the details in the pull request

Status: Accepted

## Context

Changes are squash merged ([ADR-0010](0010-squash-merge-by-a-human.md)), so the pull request title and description can become the commit message. That makes the description format and the commit message one decision.

## Considered options

- **Description becomes the commit body:** the reasons stay in Git, and this is common in large projects such as LLVM and Go. Headings, tables, and images do not work well in a commit message, so the description is limited.
- **Detailed description, title-only commit:** the description can use any formatting, and `main` stays easy to scan. Readers must open GitHub to find the reasons.
- **Detailed description, with a separate summary pasted in when merging:** gives both, but adds a manual step that is easy to forget.
- **List of commits as the body:** no extra work, but keeps noise such as "fix typo".

## Decision

Write a detailed but concise description, and use only the title for the commit.

- Why, What changed, and Verification are always present. Impact, Tradeoffs, Review focus, and Screenshots appear only when they apply.
- Issue links go at the end of Why, each on its own line.
- Questions for the person the agent works for are asked in chat, never in the pull request.

## Consequences

- The reasons for a change are on GitHub only. Every commit on `main` needs its pull request number, which GitHub adds to the title.
- The title is the only text on `main`, so it must be specific.
- A breaking change must be marked with `!` in the title.
