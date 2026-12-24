---
name: define-term
description: Keeps the project's glossary, GLOSSARY.md. Use whenever a person says what a word means in the project, chooses one word over another, or renames a concept, such as "we call them guests, not visitors", even if they only ask for the follow-up work. Also use when people mix up words or use several words for the same thing.
allowed-tools: Read(/${CLAUDE_PLUGIN_ROOT}/conventions/**)
---

# Define a term

Read `${CLAUDE_PLUGIN_ROOT}/conventions/glossary.md` first, then follow it. Do not work from memory.

1. **Look.** Read `GLOSSARY.md` if it exists, and search the documents and the code for the word and its other names.
2. **Check.** Decide whether the word belongs in the glossary. If it does not, continue with the work and do not mention the glossary.
3. **Agree.** If a person has not said what the word means, propose the word, its meaning, and the words to avoid, and ask. Do not change the file yet.
4. **Write.** Add or replace the entry. If `GLOSSARY.md` does not exist, create it and load it in the project's `CLAUDE.md`.
5. **Continue.** Do the rest of the work the person asked for, with the words in the glossary.
6. **Report.** Say which words you added or changed. If the old word is still used elsewhere, say where.
