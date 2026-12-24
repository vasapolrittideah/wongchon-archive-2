# Evals for the agent behavior rules

These evals measure what the rules in `rules.md` change ([ADR-0034](../../docs/adrs/0034-ship-four-agent-behavior-rules.md)). Nothing in this folder is shipped.

The eval sandbox does not load `.claude/rules/`. This small plugin gives the agent the same text when a session starts, so that `claude plugin eval` can compare the work with and without it.

From this folder:

```bash
claude plugin eval . --scaffold --allow-tools Bash Write Edit --concurrency 6 --no-publish
```

- Compare the graders with and without the plugin, not only the score. Most cases also pass without the rules.
- To measure one rule, delete the others from a copy of this folder.
- `small-detail` and `easy-to-change` check that the rules do not make the agent ask too much.
- One run on Claude Opus 5.6 costs about $9 at list price, and counts toward the usage limit of the account.
- The notes about the sandbox and `TMPDIR` in the [README of the skill evals](../../plugins/wongchon/evals/README.md) apply here too.
