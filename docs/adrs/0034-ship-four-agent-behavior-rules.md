# ADR-0034: Ship four agent behavior rules in a file of their own

Status: Accepted

## Context

`CLAUDE.md` in this repository has seven rules for how agents work. Adopters do not receive them. The skills cover some of the same ground, but only while they are in use.

Claude Code [does not load a `CLAUDE.md` that is inside a plugin](https://code.claude.com/docs/en/plugins-reference). Its documentation also says that [longer instruction files are followed less well](https://code.claude.com/docs/en/memory).

## Considered options

For which rules to ship:

- **None:** adds nothing to the context, but the rules apply only when a skill is in use.
- **Only the rules that suit every project:** short, and also covers work without a skill. It is one more file to maintain.
- **All seven:** the same as this repository, but repeats the skills and decides too much for adopters.

For how to ship them:

- **A section in the project's `CLAUDE.md`:** easy to find and edit. The file belongs to the project, so every update has to ask.
- **A separate file, `.claude/rules/wongchon.md`:** loaded in every session, and can be replaced by an update. If the project's `CLAUDE.md` says the opposite, the result is unpredictable.
- **A hook in the plugin that runs when a session starts:** always matches the version of the skills, but does not work in cloud sessions without the plugin.

## Decision

Init adds `.claude/rules/wongchon.md`. The file belongs to Wongchon, so an update replaces it ([ADR-0033](0033-copy-the-scripts-into-each-project.md)).

| Rule | Shipped | Why |
|---|---|---|
| Research with a subagent | No | Costs more usage, and teams differ |
| Ask when several options are valid | Yes | A person decides |
| Stop and ask when blocked | Yes | We did not find it among the defaults of Claude Code |
| Summarize before starting | No | Plan mode covers part of it, and the Design and Build stages will have approvals |
| Show evidence that work is done | Yes | Matches the official advice |
| Record decisions | No | `record-decision` does this |
| Stay in scope | Yes | We did not find it among the defaults of Claude Code |

Each rule needs an eval that compares the work with and without it. A rule that makes no difference is not shipped.

The project owner chose the recommended options, based on the tradeoffs above. No other reasons were given.

## Consequences

- Fewer than four rules may be shipped, depending on the evals.
- We found no study of rules like these. [A study of context files](https://arxiv.org/abs/2602.11988) that describe a repository found no general improvement and a higher cost.
- The file is under MIT-0, like the other files that init copies ([ADR-0031](0031-use-mit-and-mit-0.md)).
- The file is only text. A rule that must never be broken still needs a hook or CI.
- The documentation does not say directly that cloud sessions load `.claude/rules/`. The trial in another project has to check it.
