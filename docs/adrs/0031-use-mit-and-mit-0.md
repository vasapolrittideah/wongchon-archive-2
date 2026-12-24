# ADR-0031: Use MIT, and MIT-0 for the files that init copies

Status: Accepted

## Context

The repository is public but had no license, so others had no clear permission to use, change, or share Wongchon. The roadmap required a choice before v0.2, when other projects start to install it.

MIT requires the copyright notice and the license text in "all copies or substantial portions". The init command planned for v0.2 will copy templates, a workflow, and scripts into the repositories of adopters, which would then have to keep that notice.

## Considered options

- **MIT for everything:** one license, but adopters have to keep the notice with the copied files.
- **MIT, and MIT-0 for the copied files:** [MIT-0](https://spdx.org/licenses/MIT-0.html) is MIT without that condition, so adopters have nothing to do. There are two licenses to explain.
- **Apache-2.0, and MIT-0 for the copied files:** adds a patent grant and a clause about trademarks. It is longer and has more conditions.

CC0 and CC BY were not recommended as the main license, because the Open Source Initiative has not approved them and they give no patent rights. The GPL was not recommended, because it could keep companies from using Wongchon.

## Decision

Use MIT-0 for the files that init copies into a project, and MIT for everything else.

The project owner chose the recommended option, based on the tradeoffs above. No other reasons were given.

## Consequences

- All scripts in `plugins/wongchon/scripts/` will be copied, so that folder has its own `LICENSE` with MIT-0.
- The templates and the workflow that init will copy are not in the plugin yet. They have to be under MIT-0 when they are added, and the plugin and `README.md` have to say so.
- `LICENSE` at the root and `plugins/wongchon/LICENSE` stay plain MIT, because GitHub may not recognize a license when it finds several. `README.md` says which files have which license.
- The MIT text is in both places because Claude Code [does not copy files outside the plugin's folder](https://code.claude.com/docs/en/plugins/loading#in-place-and-copied-plugins) on install. Update them together.
- `plugin.json` names only MIT, the main license.
- Nobody has to give credit for the copied files, including the scripts.
