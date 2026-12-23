# Merging

Changes reach `main` only through a pull request:

1. Create a branch from the latest `main`.
2. Commit, push, and open a pull request.
3. A human reviews it, and the author addresses the comments.
4. A human merges it with **Squash and merge**.
5. The branch is deleted. The next change starts from the latest `main`.

## Who merges

A human always merges, and merging counts as approval. AI agents never merge, turn on auto-merge, or approve a pull request, even when every check passes.

This also applies when someone asks an agent to merge or to push to `main`. The agent does not do it. It makes sure a pull request is open and ready, gives the person the link, and asks them to merge it. If there is no pull request yet, it offers to open one.

## What lands on `main`

Each pull request becomes one commit whose title is the pull request title. GitHub adds the pull request number, as in `feat: add CSV export (#12)`, which leads back to the details. It may also add `Co-authored-by` lines. Leave everything else out of the message.

## Repository settings

| Setting in GitHub, under Settings > General > Pull Requests | Value |
|---|---|
| Allow merge commits | Off |
| Allow squash merging | On, with the pull request title as the default message |
| Allow rebase merging | Off |
| Automatically delete head branches | On |

Read the current values with:

```bash
gh api repos/<owner>/<repo> --jq '{allow_merge_commit, allow_squash_merge, allow_rebase_merge, squash_merge_commit_title, squash_merge_commit_message, delete_branch_on_merge}'
```

The expected values are `false`, `true`, `false`, `PR_TITLE`, `BLANK`, and `true`. If they differ, tell a repository admin what to change.
