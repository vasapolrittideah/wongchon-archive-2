# ADR-0012: Test every skill with evals

Status: Accepted

## Context

A skill is text, so nothing breaks visibly when a change makes it worse. While testing `git-workflow` by hand, an agent merged to `main` although the rules said that agents never merge. Tests done by hand in one session are lost afterwards.

## Considered options

- **Evals for every skill, run by hand for now:** catches changes in behavior, but costs money and depends on people running them.
- **Evals for every skill, run in CI from the start:** cannot be forgotten, but needs an API key or token in the repository and costs money on every run.
- **Manual testing only:** free of setup, but not repeatable.

## Decision

Every skill has at least three eval cases, written before the skill. The evals of a skill run again whenever the skill or a convention it uses changes, and the pull request reports the result. A mistake found in real use becomes a new case.

Evals use `claude plugin eval` and are run by hand. Running them in CI is planned for v0.1.

## Consequences

- The evals must live inside the plugin folder, so they are shipped to adopters. They are small and are not loaded into context.
- The eval sandbox keeps Git repositories read-only. The `git-workflow` cases therefore grade the commands an agent writes or attempts, not a finished commit.
- Agents do not behave the same way every time. A case can pass by chance, so each one runs three times.
