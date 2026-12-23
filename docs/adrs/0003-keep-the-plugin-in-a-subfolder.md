# ADR-0003: Keep the plugin in a subfolder

Status: Accepted

## Context

This repository holds both the plugin and the files used to develop it, such as ADRs and the roadmap. Claude Code copies the plugin's folder to the user's machine on install, and we found no documented way to exclude files.

## Considered options

- **The repository root is the plugin:** the shortest paths, but development files would likely be shipped too.
- **One plugin in a subfolder:** a clear line between shipped and internal files, at the cost of longer paths and a `marketplace.json`.
- **Several plugins, one for each SDLC stage:** adopters could install only some stages, so projects would no longer share the same process.

## Decision

Keep one plugin in `plugins/wongchon/`, listed by `.claude-plugin/marketplace.json` at the repository root.

## Consequences

- Only `plugins/wongchon/` reaches adopters.
- More plugins can be added later without moving files.
