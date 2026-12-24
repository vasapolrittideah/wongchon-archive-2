# Glossary

A glossary makes people and AI agents use the same word for the same thing, in documents and in code.

## Where

Keep the terms in `GLOSSARY.md` at the root of the project. Load them in the project's `CLAUDE.md` with this line, outside a code block and without backticks:

```markdown
@GLOSSARY.md
```

Claude Code then knows the terms in every session that starts at the root of the project. In a session that starts in a subfolder, it asks a person to allow the file first, and does not load it when nobody can answer.

## Which words

The file is loaded in every session, so it holds only words that people could get wrong. Add a word when it is specific to the project and at least one of these is true:

1. People use more than one word for the same thing.
2. It means something else in the project than it usually does.
3. A new person cannot guess what it means.

Leave out general words, such as `commit` or `database`, unless the project uses them in another way. Leave out decisions, requirements, and how something works. They belong in ADRs, issues, and documents.

## Format

```markdown
# Glossary

Use these words in documents, issues, pull requests, and code. Do not use the words under Avoid.

**Shift**: The hours that one nurse works without going home.
_In code_: `Shift`. _Avoid_: duty, turn

**Ward**: A part of the hospital with its own team of nurses.
_Avoid_: department, unit
```

- **Meaning:** say what it is, in at most two sentences. Do not use the word itself to explain it.
- **In code:** only the name, without a path. Leave it out when the word is not in the code.
- **Avoid:** other words that people use for the same thing. Leave it out when there are none.
- Keep the terms in alphabetical order.
- When a word has two meanings in the project and both are right, write one entry for each, such as `**Order (kitchen)**` and `**Order (supplier)**`.

Write the terms and their meanings in the project's language. Keep the title of the file, `In code`, and `Avoid` in English.

## Who decides

A person decides what a word means. An AI agent that notices a word that belongs in the glossary proposes the word, its meaning, and the words to avoid in chat. It adds them only after the person has agreed. When a person has already said what a word means, the agent adds it without asking again.

Add the word in the same pull request as the work that it came up in.

## Using the words

- Write documents, issues, pull requests, and new names in code with the words in the glossary.
- When a person uses a word under Avoid in chat, understand it as the main word and write the main word. Ask only when they seem to mean something else.

## Changing a word

Replace the entry, and put the old word under Avoid. Keep the old name under In code until the code has changed.

Do not rename things in code or in other documents as part of this, unless the person asked for it. Accepted ADRs keep the words they were written with.
