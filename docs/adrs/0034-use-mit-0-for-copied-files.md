# ADR-0034: Use MIT-0 for the files that init copies

Status: Accepted

## Context

The project owner has chosen the MIT License for Wongchon. MIT requires the copyright notice and the license text in "all copies or substantial portions". The init command copies templates, a workflow, and scripts into the repositories of adopters ([ADR-0033](0033-copy-the-scripts-into-each-project.md)), which would then have to keep that notice.

## Considered options

- **MIT for everything:** one license, but adopters have to keep the notice with the copied files.
- **MIT, and MIT-0 for the copied files:** [MIT-0](https://spdx.org/licenses/MIT-0.html) is MIT without that condition, so adopters have nothing to do. There are two licenses to explain.
- **Apache-2.0, and MIT-0 for the copied files:** adds a patent grant and a clause about trademarks. It is longer and has more conditions.

CC0 and CC BY were not recommended as the main license, because the Open Source Initiative has not approved them and they give no patent rights. The GPL was not recommended, because it could keep companies from using Wongchon.

## Decision

Use MIT-0 for the files that init copies into a project, and MIT for everything else.

The project owner chose the recommended option, based on the tradeoffs above. No other reasons were given.

## Consequences

- The plugin has to say clearly which files are under MIT-0. This is done together with the init command.
- `LICENSE` at the root stays plain MIT, because GitHub may not recognize a license when it finds several there.
- Nobody has to give credit for the copied files, including the scripts.
