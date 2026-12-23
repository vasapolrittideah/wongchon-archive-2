---
name: record-decision
description: Records a decision as an ADR in docs/adrs. Use whenever a person says what they chose between options, or changes an earlier choice, and later work will depend on it, such as a database, a framework, an architecture, a tool, or a team process. Use it even if they only ask for the follow-up work and do not mention an ADR.
allowed-tools: Read(/${CLAUDE_PLUGIN_ROOT}/conventions/**)
---

# Record a decision

Read `${CLAUDE_PLUGIN_ROOT}/conventions/adrs.md` first, then follow it. Do not work from memory.

1. **Check.** Decide whether the choice needs an ADR, using the two conditions in the convention. If it does not, continue with the work and do not mention ADRs.
2. **Look.** Read the existing ADRs. If one of them covers the same question, the new ADR replaces it.
3. **Collect.** Take the context, the options, and the reasons from what the person said and from the repository. Never make them up.
4. **Write.** Create the ADR and add it to the list in `docs/adrs/README.md`. Create that file if it does not exist. If the new ADR replaces an old one, change only the status line of the old one.
5. **Continue.** Do the rest of the work the person asked for.
6. **Report.** Give the path of the ADR. If the reason or the options are missing, say which, and ask for them.
