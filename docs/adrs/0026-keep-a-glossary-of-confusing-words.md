# ADR-0026: Keep a glossary of confusing words

Status: Accepted

## Context

People and AI agents should use the same word for the same thing, in documents and in code. Wongchon had no standard for this. Claude Code can load a file into every session through `CLAUDE.md`, so each word in it takes up context every time.

The project owner had already chosen the place (`GLOSSARY.md` at the root, loaded with `@GLOSSARY.md`) and what each entry has: a meaning, the name in code, and the words to avoid. `docs/glossary.md` was not chosen, because the file belongs next to `CLAUDE.md`. The rest of that reason is personal preference.

## Considered options

For the format:

- **The word in bold, followed by its meaning:** a change touches one entry, and empty fields can be left out. No link leads to a single word.
- **A table:** the shortest, but long text is hard to read and edit.
- **A heading for each word:** can be linked, but 30 words take more than 200 lines.

For which words to add:

- **Only words that people could get wrong:** short, and every word has a reason. Someone has to judge each word.
- **Every word that is specific to the project:** complete, but grows and hides the important words.
- **No rule:** flexible, but agents would do it differently in every session.

For who decides:

- **An agent proposes, and adds a word after a person agrees:** the meanings stay correct. The agent asks a little more often.
- **An agent adds words, and a person checks them in the pull request:** faster, but an agent may make up a meaning.
- **Only people edit the file:** the most control, but the file gets out of date.

For the skill:

- **A new skill, `define-term`:** has one job. It is one more skill to load.
- **Part of `record-decision`:** no new skill, but one skill would do two jobs.
- **No skill:** Claude Code does not load a convention by itself, so the rules would have no effect.

## Decision

Use the first option of each question.

The project owner chose the recommended options, based on the tradeoffs above. No other reasons were given.

## Consequences

- The rule to use the words is the first line of `GLOSSARY.md`, because the skill is loaded only when a word is defined.
- In a test with Claude Code 2.1.357 in non-interactive mode, a session and a subagent that started at the root knew the terms. A session that started in a subfolder did not, because Claude Code treats the file as external there.
- We found no study that measures whether a glossary improves the work of AI agents.
