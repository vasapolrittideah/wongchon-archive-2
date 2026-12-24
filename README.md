# Wongchon

Wongchon (Thai: วงจร, "a repeating cycle") is a Claude Code plugin that gives every project the same AI-native software development process.

You define what your project needs. AI agents do the work, following professional standards for things like commits, pull requests, and reviews. Humans review the results and make the decisions.

## Status

Early development. See the [roadmap](ROADMAP.md) for what comes next.

| Skill | What it does |
|---|---|
| `git-workflow` | Gives AI agents one standard for branches, commits, pull requests, and merging |
| `write-issue` | Gives AI agents one standard for issues and their labels |
| `record-decision` | Records decisions that later work depends on as ADRs |
| `define-term` | Keeps a glossary, so that people and AI agents use the same words |
| `setup-project` | Adds the files that a project needs to use Wongchon, and updates them later. Only a person starts it |

## Requirements

- [Claude Code](https://code.claude.com/docs)
- A project hosted on GitHub
- [Python 3](https://www.python.org/downloads/), for the hook and the checks

## Install

Run these in the folder of the project that will use Wongchon:

```bash
claude plugin marketplace add vasapolrittideah/wongchon --scope project
claude plugin install wongchon@wongchon --scope project
```

This enables Wongchon in that project only. Then start Claude Code in that folder and set up the project:

```text
/wongchon:setup-project
```

It works on a branch, so that you can review everything before it is merged:

- It adds the scripts and the CI workflow of Wongchon, and templates for pull requests and issues.
- It proposes the changes to `.claude/settings.json`: a hook that stops AI agents from merging, and the permission to use the skills without asking each time.
- It asks what it cannot find in the project, and says which settings a person has to change on GitHub.

Run it again after an update of the plugin. It replaces the files in `.wongchon/` and the workflow `wongchon.yml`, and asks before it changes a file of yours.

- **Your team:** the committed `.claude/settings.json` turns the plugin on, but does not download it. Everyone runs the two commands above once in their own copy.
- **Claude Code cloud sessions:** these run the hook, but do not install the plugin from the repository. To have the skills there, add the plugin to your claude.ai account.

## Develop

Load the plugin from your working copy:

```bash
claude --plugin-dir ./plugins/wongchon
```

Validate it after a change:

```bash
claude plugin validate --strict .
claude plugin validate --strict plugins/wongchon
```

Test the scripts after a change:

```bash
python3 -m unittest discover -s tests
```

Check the Markdown files after a change, and fix what can be fixed automatically. This needs [uv](https://docs.astral.sh/uv/):

```bash
uvx rumdl@0.4.4 check .
uvx rumdl@0.4.4 fmt .
```

Read the diff after `fmt`, because a fix can change how a file renders. CI runs only `check`. The rules are in `.rumdl.toml`.

A hook in `.claude/settings.json` stops AI agents from merging, pushing to `main`, and writing commit titles that break the format. It runs the script from `origin/main`, so a change to the script takes effect once it is merged and fetched. If a merged mistake blocks other work, a human can remove the hook from that file until it is fixed.

The hook is off on a branch that does not have `.claude/settings.json`, such as one created before the hook was added. If that branch has no `.claude/` folder at all, the hook stays off after switching back, until a new session starts.

| Path | Contents |
|---|---|
| `plugins/wongchon/` | The plugin. Only this folder is shipped to adopters |
| `plugins/wongchon/conventions/` | The standards |
| `plugins/wongchon/scripts/` | The hook and the checks for the rules that a script can check |
| `plugins/wongchon/templates/` | The files that `setup-project` adds to a project |
| `tests/` | Tests for the scripts |
| `tests/behavior-rules/` | Evals that measure what the agent behavior rules change |
| `trials/` | Repositories for trying out Wongchon, as Git submodules. Each one shows the commit of the last finished trial |
| `docs/adrs/` | Decisions about Wongchon and the reasons for them |
| `GLOSSARY.md` | What the words in this repository mean |
| `CLAUDE.md` | Rules for AI agents that work on this repository |

Run a trial in a separate clone, not in `trials/`. Claude Code also loads the `CLAUDE.md` of the folders above, so an agent there would follow the rules of this repository:

```bash
git clone https://github.com/vasapolrittideah/wongchon-trial.git ../wongchon-trial
```

## Background

Wongchon builds on two articles from Anthropic:

- [The AI-native SDLC playbook](https://claude.com/resources/articles/the-ai-native-sdlc-playbook)
- [The path to an AI-native SDLC: where and how to start](https://claude.com/resources/articles/the-path-to-an-ai-native-sdlc-where-and-how-to-start)

## License

| Files | License |
|---|---|
| `plugins/wongchon/scripts/` | [MIT-0](plugins/wongchon/scripts/LICENSE) |
| `plugins/wongchon/templates/` | [MIT-0](plugins/wongchon/templates/LICENSE) |
| Everything else | [MIT](LICENSE) |

The scripts and the templates are meant to be copied into the repositories of adopters. MIT-0 is MIT without the condition to keep the copyright notice and the license text.
