---
name: setup-project
description: Sets up Wongchon in a project, or updates the files of an earlier setup. Only a person starts it, with /wongchon:setup-project.
disable-model-invocation: true
allowed-tools: Read(/${CLAUDE_PLUGIN_ROOT}/**) Bash(python3 "${CLAUDE_SKILL_DIR}/setup_project.py")
---

# Set up a project

What the person added to the command: $ARGUMENTS

Do steps 1 to 5 without stopping to ask. Then ask everything at once in step 6.

1. **Look.** Read `README.md`, `CLAUDE.md`, `.claude/settings.json`, and the titles of the last 50 commits. Note the language that the project writes in, how to run its tests, and the scopes in its commit titles.

2. **Branch.** Unless you are already on a branch for this, create one from the latest `main`, named `chore/set-up-wongchon`, or `chore/update-wongchon` if `.wongchon/` exists. If the default branch is not `main`, tell the person that Wongchon's rules expect `main`.

3. **Copy.** Run this command exactly as it is, alone, in the root folder of the project. Do not copy the files yourself.

   ```bash
   python3 "${CLAUDE_SKILL_DIR}/setup_project.py"
   ```

   It replaces the files that belong to Wongchon, adds missing templates, and prints how existing ones differ. Do not change those. If Python 3 is missing, stop and ask the person to install it.

4. **Settings.** Compare `.claude/settings.json` with `${CLAUDE_PLUGIN_ROOT}/templates/settings.json`, which has the permission for the skills and the hook that stops agents from merging. If the project has no such file, create it with the same content. If it exists, do not change it yet.

5. **Check and commit.** Run `python3 .wongchon/check_adrs.py`, and tell the person if the project's own ADRs break the rules, because CI will then fail. Read `${CLAUDE_PLUGIN_ROOT}/conventions/commits.md`, and commit only the files of this setup.

6. **Report and ask.** Say whether this was the first setup or an update, and from which version. List what was added, updated, and kept. Then cover these points, each in a few lines:

   | Point | When | What to write |
   |---|---|---|
   | Pull request template | Its `##` headings differ from Wongchon's | What differs, and that the check in CI accepts only Wongchon's `##` headings, so theirs cannot stay as it is. Ask whether to combine the two, with their own parts as `###` headings, or to use Wongchon's |
   | Issue templates | The project has others | What differs, and ask whether to keep theirs, use Wongchon's, or combine them |
   | `.claude/settings.json` | It lacks something | What you would add to it, and ask whether to do it |
   | Label | Always, unless you can see that it exists | Ask whether to create the label `needs-decision` |
   | Commit scopes | Commits use scopes, and `CLAUDE.md` does not list them | A list with the scopes they use, and ask whether to add it to `CLAUDE.md` |
   | Tests | You did not find how to run them | Ask how. Do not suggest a command as if it were known |
   | Language | No document or commit title shows it | Ask which language to use for documents, commits, and pull requests |
   | Settings on GitHub | Always | What a person has to change, as described below. Do not change them yourself |
   | Next step | Always | Offer to push the branch and open a pull request |

   Leave out a point that does not apply, without saying so.

## Settings on GitHub

Read `${CLAUDE_PLUGIN_ROOT}/conventions/merging.md`. It has the command that reads the merge settings and the values they should have. Read the rulesets with `gh api repos/<owner>/<repo>/rulesets`.

`main` needs a ruleset that requires a pull request, squash merging, and the check `Pull request rules`. Private repositories on GitHub's free plan cannot have one.

List only what has to change. If you cannot read the settings, say so, and list all of them with the values they should have.

## After the answers

- Change only what the person agreed to, and commit it on the same branch.
- Change `.claude/settings.json` with the Edit or Write tool, not with a command, so that the person sees the difference before it is saved.
- Write the language, the command for the tests, and the commit scopes in `CLAUDE.md`. For the scopes, use the format in `${CLAUDE_PLUGIN_ROOT}/conventions/commits.md`.
- Create the label with `gh api repos/<owner>/<repo>/labels -f name=needs-decision -f color=D93F0B -f description="Waits for a person to decide"`. If that is blocked, give the person the name to create it on GitHub.
- When you open the pull request, follow the `git-workflow` skill, and tell the person two things in chat:
  - Everyone who works on the project has to install the plugin once in their own copy, with these two commands:

    ```bash
    claude plugin marketplace add vasapolrittideah/wongchon --scope project
    claude plugin install wongchon@wongchon --scope project
    ```

  - Claude Code cloud sessions run the hook, but have the skills only when the plugin is added to the person's claude.ai account.
