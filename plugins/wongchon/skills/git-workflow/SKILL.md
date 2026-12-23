---
name: git-workflow
description: The project's standards for Git and GitHub. Use before creating or naming a branch, writing a commit message, opening or editing a pull request, answering review comments, or preparing a merge.
allowed-tools: Read(/${CLAUDE_PLUGIN_ROOT}/conventions/**)
---

# Git workflow

Read the convention for the step you are about to take, then follow it. Do not work from memory.

| Before you | Read |
|---|---|
| Create or name a branch | `${CLAUDE_PLUGIN_ROOT}/conventions/branches.md` |
| Commit | `${CLAUDE_PLUGIN_ROOT}/conventions/commits.md` |
| Open or edit a pull request | `${CLAUDE_PLUGIN_ROOT}/conventions/pull-requests.md` and `${CLAUDE_PLUGIN_ROOT}/conventions/commits.md` |
| Prepare a merge, or answer a question about merging | `${CLAUDE_PLUGIN_ROOT}/conventions/merging.md` |

## Steps

1. **Start.** Fetch the latest `main` and create a branch from it. If a tool already created a branch for you, use it, but give it a name that follows the convention before the first push.
2. **Commit.** Make one commit for each logical change.
3. **Check.** Run the project's checks and read the whole diff against `main`. Remove anything that does not belong.
4. **Ask.** If anything still needs a human decision, ask in chat and wait. Do not open the pull request with the question in it.
5. **Open.** Push the branch and open the pull request when the person has asked for one. Fill in the project's pull request template if it has one. Then read the published description back and fix anything a tool added against the convention.
6. **Respond.** Address review comments with new commits on the same branch, and update the title and description when they no longer match the change.
7. **Stop.** Leave the merge to a human, even if you are asked to merge. Give the person the link to the pull request instead.

## Language

Write commits and pull requests in the project's language. Look for it in the project's `CLAUDE.md` first, then in its existing commits and documents. If it is still unclear, ask. In chat, use the language of the person you are talking to.
