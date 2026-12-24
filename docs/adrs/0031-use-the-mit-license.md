# ADR-0031: Use the MIT License

Status: Accepted

## Context

The repository is public but had no license, so others had no clear permission to use, change, or share Wongchon. The roadmap required a choice before v0.2, when other projects start to install it.

## Considered options

- **MIT License:** short, and allows almost any use, including commercial use. Every copy has to include the copyright notice and the license text.
- **Other licenses:** Not recorded.

## Decision

Use the MIT License for the whole repository, including the plugin.

The project owner chose it. The reason is not recorded.

## Consequences

- The license text is in two places: `LICENSE` at the root, where GitHub looks for it, and `plugins/wongchon/LICENSE`. Claude Code [does not copy files outside the plugin's folder](https://code.claude.com/docs/en/plugins/loading#in-place-and-copied-plugins) on install, so adopters would not receive the one at the root. Update them together.
- `plugin.json` also names the license.
- The init command planned for v0.2 will copy files into the adopter's repository. Work on it has to consider whether those files need the notice too.
