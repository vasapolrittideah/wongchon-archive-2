# ADR-0004: Keep conventions in one flat folder at the plugin root

Status: Accepted

## Context

Conventions will cover more than Git, and several skills will use the same file. For example, both writing and reviewing a pull request need the pull request rules.

## Considered options

- **Inside the skill that uses them:** follows the documented pattern of linking to files next to `SKILL.md`, but other skills must reach into that skill's folder.
- **At the plugin root, with a subfolder for each topic:** groups related files, but adds depth that a small set of files does not need.
- **At the plugin root, flat:** one visible home for every standard.
- **Named `rules/`:** easily confused with `.claude/rules/`, which Claude Code loads automatically.

## Decision

Use `plugins/wongchon/conventions/`, without subfolders and with a `README.md` as the index.

Skills link to a file as `${CLAUDE_PLUGIN_ROOT}/conventions/<file>.md` and declare permission to read the folder.

## Consequences

- Claude Code does not load the folder by itself, so every file needs a skill that links to it.

- Reading a convention needs permission. We installed a test plugin from a Git source with Claude Code 2.1.357 on Linux and ran each case twice in non-interactive mode:

  | File location | `allowed-tools` in the skill | Result |
  |---|---|---|
  | Plugin root | None | Denied |
  | Inside the skill folder | None | Denied |
  | Plugin root | `Read` | Read |
  | Plugin root | `Read(${CLAUDE_PLUGIN_ROOT}/conventions/**)` | Denied |
  | Plugin root | `Read(/${CLAUDE_PLUGIN_ROOT}/conventions/**)` | Read |

  Skills use the last form because it grants the least access. It has not been tested on macOS or Windows.
