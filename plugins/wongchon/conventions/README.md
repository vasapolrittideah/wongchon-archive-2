# Conventions

Conventions describe what correct work looks like, such as the format of a commit or a pull request. Skills describe what to do and when, and point here for the details.

## Index

| File | Covers | Used by | Status |
|---|---|---|---|
| `commits.md` | Commit messages | `git-workflow` | Planned |
| `branches.md` | Branch names | `git-workflow` | Planned |
| `pull-requests.md` | Pull request titles and descriptions | `git-workflow` | Planned |
| `merging.md` | How changes reach `main` | `git-workflow` | Planned |
| `adrs.md` | Architecture Decision Records | Not named yet | Planned |

## Adding a convention

1. Create one file per topic in this folder, with a short kebab-case name. Do not add subfolders.
2. Include only rules that suit every project. Rules for a specific language or framework belong in the adopter's repository.
3. Link the file directly from the `SKILL.md` of every skill that uses it, as `${CLAUDE_PLUGIN_ROOT}/conventions/<file>.md`. Claude Code does not load this folder by itself, so a file that no skill links to has no effect.
4. Give each of those skills permission to read this folder. Without it, Claude Code asks the user for approval before the file is read:

   ```yaml
   allowed-tools: Read(/${CLAUDE_PLUGIN_ROOT}/conventions/**)
   ```

   The extra leading `/` is required. It marks the path as absolute.
5. Add the file to the index above. Keep the rules in the file itself, not here.
