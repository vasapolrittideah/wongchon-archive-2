# Wongchon

Wongchon (Thai: วงจร, "a repeating cycle") is a Claude Code plugin that gives every project the same AI-native software development process.

You define what your project needs. AI agents do the work, following professional standards for things like commits, pull requests, and reviews. Humans review the results and make the decisions.

## Status

Early development. The plugin can be installed, but it does not contain any skills yet. See the [roadmap](ROADMAP.md) for what comes next.

## Requirements

- [Claude Code](https://code.claude.com/docs)
- A project hosted on GitHub

## Install

```bash
claude plugin marketplace add vasapolrittideah/wongchon
claude plugin install wongchon@wongchon
```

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

| Path | Contents |
|---|---|
| `plugins/wongchon/` | The plugin. Only this folder is shipped to adopters |
| `plugins/wongchon/conventions/` | The standards |
| `docs/adrs/` | Decisions about Wongchon and the reasons for them |
| `.claude/CLAUDE.md` | Rules for AI agents that work on this repository |

## Background

Wongchon builds on two articles from Anthropic:

- [The AI-native SDLC playbook](https://claude.com/resources/articles/the-ai-native-sdlc-playbook)
- [The path to an AI-native SDLC: where and how to start](https://claude.com/resources/articles/the-path-to-an-ai-native-sdlc-where-and-how-to-start)
