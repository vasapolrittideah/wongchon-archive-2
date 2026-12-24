# Evals

Evals check that a skill changes what an agent does. Each case gives an agent an everyday request and grades the result, with and without the plugin. There is one folder for each skill.

## Run

From `plugins/wongchon`:

```bash
claude plugin eval . --scaffold --allow-tools Bash Write Edit --concurrency 6 --no-publish
```

- Every case must score 1.0. The command exits with 1 if any case scores lower.
- Each case runs three times with the plugin and three times without it. Every run is a paid model call. A full run of the twenty-four cases costs about $12 at list price. Add `--tag <skill>` to run the cases of one skill.
- While working on a change, add `--model claude-haiku-5-5 --ablation none`. All twenty-four cases then cost about $0.55. Add `--case <name>` to run only one.
- Before opening the pull request, run the full command on the default model. Report the result and the model.
- On Linux, install `bubblewrap` and `socat` first.
- In a Claude Code cloud session, set `TMPDIR` to an existing folder outside `/tmp`, such as `TMPDIR=/home/user/evals-tmp`. Otherwise Bash cannot write any file in the workspace, and the `setup-project` cases fail.

Results depend on the model. In December 2026, Claude Haiku 4.5 did not use the `git-workflow` skill in any case, while Haiku 5.5, Sonnet 5.6, and Opus 5.6 did.

## Write a case

1. Start from something an agent got wrong or could get wrong. Write the case before the skill, and confirm that it fails without the plugin.
2. Write the request the way a user would. Do not mention the skill, unless only a person can start it. Then the request starts with its command, such as `/wongchon:setup-project`.
3. Prefer graders that check a pattern in a file or a tool call. Use an `llm` grader only for what a pattern cannot judge.
4. Accept every correct way to do something. For example, a branch can be created with `git switch -c` or `git checkout -b`, and its name can be in a variable.
5. Make the project in the fixture realistic. If the right next step is impossible there, the agent looks for another one and the case fails for the wrong reason.
6. Add a `skill-used` grader, which shows whether the agent picked up the skill. Leave it out when the agent should not need the skill, or when the request starts with its command.

A case that also passes without the plugin is still useful as a guard, but it does not show that the skill makes a difference.

## Limits of the eval sandbox

- Existing Git repositories are read-only when the workspace is under `/tmp`. Ask the agent to write its commands or text to a file, and grade the file.
- Nothing can be written to `.claude/`. The `setup-project` cases ask for these files in `claude-files/` instead.
- `CLAUDE.md` files in the workspace are not loaded.
- There is no network access, so GitHub is not available.

See [Test plugins with evals](https://code.claude.com/docs/en/plugin-evals.md) for every option.
