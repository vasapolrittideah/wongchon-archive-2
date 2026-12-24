---
name: write-issue
description: The project's standard for GitHub issues. Use before creating, filing, drafting, or editing an issue, such as a bug report, a feature request, a task, or a question that waits for a decision, even if the person only asks to write it down or to report a problem.
allowed-tools: Read(/${CLAUDE_PLUGIN_ROOT}/conventions/**)
---

# Write an issue

Read `${CLAUDE_PLUGIN_ROOT}/conventions/issues.md` first, then follow it. Do not work from memory.

1. **Understand.** Read the code and documents that the request is about. Look for an open issue about the same thing, and tell the person if there is one.
2. **Ask.** If something that a required heading needs is missing and the repository does not answer it, ask for it. Never make it up.
3. **Write.** Choose the format for work or for a bug, then write the title and the description in the project's language. Look for the language in the project's `CLAUDE.md` first, then in its existing issues and documents.
4. **Create.** Create the issue with its type, and with `needs-decision` if it waits for a person. Never create a label.
5. **Check.** Read the issue back. Give the person the link, and say what is still missing.

Only write the issue. Do not start the work it describes unless the person asks for that too.
