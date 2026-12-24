# Wongchon

Wongchon is a Claude Code plugin that gives every project the same AI-native software development process. This repository develops Wongchon by following Wongchon.

- What to build next: `ROADMAP.md`
- Why things are the way they are: `docs/adrs/`
- What adopters receive: `plugins/wongchon/`. Nothing outside that folder is shipped.

These rules apply to work on this repository. They are not shipped to adopters.

@GLOSSARY.md

## How to work

1. **Research, do not rely on memory.** For external facts that can change, such as tool behavior, documentation, and industry practice, send a subagent to read the sources, official ones first. Do this even to confirm something you believe you know. End the reply with links to the sources. Say what was not found or only partly read. Skip this when the answer is in the repository.
2. **Ask when several options are valid.** Present the options with their tradeoffs and a recommendation, and let the project owner choose. Group related questions. Decide small details yourself when they are easy to reverse, such as a variable name.
3. **Stop and ask when blocked.** Look in the repository and the documentation first. If the project owner still has to choose, ask in chat, and say what is blocked and what you tried. Do not guess and continue. Never leave an open question in a pull request.
4. **Summarize your understanding before starting.** State the goal, what is in and out of scope, your assumptions, and when the work is done. Wait for confirmation on large work. One line is enough for small work.
5. **Show evidence that work is done.** Give the command you ran and its result. Say what was not checked.
6. **Record decisions.** Follow the `record-decision` skill whenever the project owner makes a choice that later work depends on. Chat history does not carry over to new sessions.
7. **Stay in scope.** Report other problems you find instead of fixing them.

Subagents cannot ask the project owner questions. They return the question, and the main agent asks it.

## Language

Write everything in the repository in English, including commits and pull requests. In chat, reply in the language the person writes in.

## Git and GitHub

Before naming a branch, committing, or opening a pull request, follow the `git-workflow` skill.

The project owner gives these permissions for every session. Do not ask for them again:

- Push to branches named `feat/...`, `fix/...`, and `chore/...`, also when the environment assigned another branch, such as `claude/...`.
- Watch every pull request you open until it is merged or closed.

## Commit scopes

- `forge`: the rules for branches, commits, pull requests, merging, issues, labels, and milestones, on any hosting platform
- `checks`: the hook and the checks in CI
- `roadmap`: `ROADMAP.md`

Choose the scope by the topic of the change, not by the folder. A change to the commit rules, with its evals and its ADR, is `forge`. Leave the scope out for everything else. Propose a new scope only when changes to its topic keep coming back.

## Skills

This repository uses Wongchon's own skills. If the plugin is not loaded, read `plugins/wongchon/skills/<name>/SKILL.md` and the conventions it lists. In that case, `${CLAUDE_PLUGIN_ROOT}` is `plugins/wongchon`.

- Write at least three eval cases before writing a new skill.
- After changing a skill or a convention, run the evals of every skill that uses it, and report the result in the pull request.
- When an agent breaks a rule in real use, add a case for it.

`plugins/wongchon/evals/README.md` explains how to run and write evals.

## Roadmap changes

- Tick finished items, update statuses, and fix typos without asking, then report it.
- Ask before adding, removing, or reordering work, or changing when a step counts as done.
- Ask before changing a settled decision, and record the change in a new ADR.
