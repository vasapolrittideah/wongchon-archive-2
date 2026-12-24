# Pull requests

## Title

The title becomes the only text of the commit on `main`, so it follows the commit format in `commits.md`, including the 72-character limit and the backticks around code. Mark a breaking change with `!`.

Name what the pull request actually changes. `feat: add CSV export to the reports page` is useful. `feat: improve reports` is not.

## Description

Use these headings in this order, and keep them in English. Delete the ones that do not apply. Do not leave a heading empty or write "None".

| Heading | Answers | Include |
|---|---|---|
| `## Why` | What problem does this solve? | Always |
| `## What changed` | What behaves differently now? | Always |
| `## Impact` | Who is affected? Is anything breaking? How is it rolled back? | When users are affected or there is a risk |
| `## Tradeoffs` | Why not another way? | When a reviewer would ask about an alternative |
| `## Verification` | How do we know it works, and what was not checked? | Always |
| `## Review focus` | Where should the reviewer look closely? | When something is risky or uncertain |
| `## Screenshots` | What does it look like, before and after? | When the user interface changes |

Keep it short without leaving out anything important:

- Write at most three sentences under Why, and one point per bullet elsewhere.
- Write what the diff cannot show. Do not list files or commits.
- Link to logs, issues, and ADRs instead of copying them.
- Link to a file at a pushed commit, and shorten the commit ID with `git rev-parse --short HEAD`, as in `https://github.com/acme/shop/blob/a1b2c3d/docs/adrs/0002-store-orders-in-postgresql.md`. Some tools break links with the full ID.

Under each heading:

- **Why:** put issue links at the end, each on its own line after a blank line. Use `Closes: #12` for an issue this pull request resolves, and `Refs: #12` for one that is only related.
- **Verification:** start every bullet with its result in bold, and put the bullets in this order. Keep the three labels in English. Do not use emoji or checkboxes.
  1. `**Failed:**` for what was checked and does not work. Say what fails and why.
  2. `**Not tested:**` for what was not checked. Say why.
  3. `**Passed:**` for what was checked and works. Say what was run and the result.
- **Verification of an issue:** if the pull request resolves an issue, read the issue and write one bullet for each point under its `Done when`. Include the points that What changed already mentions, such as `**Passed:** the old setting is gone, confirmed in the diff`. For a bug, say whether its steps now give the expected result.
- **Review focus:** write statements, not questions. The reviewer reads this section and does not have to answer it.

Do not include links to AI chat sessions. Some tools add them, so check the description after opening the pull request.

## Size

One pull request covers one topic. About 100 changed lines is a comfortable size, and 1,000 is usually too large. If the description does not fit on one screen, consider splitting the pull request, but never cut important information to make it shorter.

## Before asking for review

1. Settle every open question with the person you work for, in chat. A pull request never contains a question that must be answered before merging.
2. Run the project's checks and read the whole diff yourself.
3. If there is an issue, count the points under its `Done when` and make sure that Verification answers each one.
4. Open the pull request as a draft if work or checks are unfinished. Otherwise open it ready for review.

## Example

Title: `feat: block commits that break the message format`

```markdown
## Why

Agents sometimes write commit titles that break our format, and reviewers only notice after the pull request is open.

Closes: #12

## What changed

- Block a commit when its title breaks the format
- Show the reason and a corrected example in the error message

## Impact

- Applies to every project that updates the plugin
- To roll back, revert this pull request and release a new version

## Verification

- **Not tested:** Windows, because no Windows machine was available
- **Passed:** 14 valid and invalid titles gave the expected result

## Review focus

- The pattern that splits the type from the scope. A mistake there would block valid commits.
```

A small change needs only Why, What changed, and Verification, with one line each.
