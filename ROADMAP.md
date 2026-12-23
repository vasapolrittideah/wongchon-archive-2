# Wongchon Roadmap

Wongchon (Thai: วงจร, "a repeating cycle") is a Claude Code plugin that gives every project that adopts it the same AI-native software development process. Adopters define their own requirements, AI agents do the work, and humans review and decide.

This document says what will be built, in what order, and when each step counts as done.

**Status:** planning. v0 has not started.

## Settled decisions

- Wongchon is a Claude Code plugin.
- It supports GitHub only.
- Wongchon is developed with Wongchon (dogfooding).
- The plugin lives in `plugins/wongchon/`, separate from the files used to develop this repository.
- The standards live in `plugins/wongchon/conventions/`, with no subfolders and with a `README.md`.
- Everything written to the repository is in English, including commits and pull requests. Chat with the project owner is in Thai.

## Overview

| Version | Goal | Status |
|---|---|---|
| v0 | Git standards that this repository follows itself | Next |
| v0.1 | Automated checks for the standards | Proposed |
| v0.2 | Other projects can install and use Wongchon | Proposed |
| Later | The full SDLC is covered | Proposed |

Proposed items can change and must be agreed again before work on them starts.

## v0: Git standards

The rules are text that agents read and follow. Humans check them during review. Nothing is enforced automatically yet.

### Step 1: Set up the structure

- [ ] Create `.claude-plugin/marketplace.json` and `plugins/wongchon/.claude-plugin/plugin.json`
- [ ] Write the agent behavior rules in `.claude/CLAUDE.md` (they apply to this repository only)
- [ ] Write `conventions/README.md` as an index: what each file covers, which skills use it, and how to add a file
- [ ] Record the settled decisions in `docs/decisions/`
- [ ] Write the repository `README.md`
- [ ] Test that a skill can read files in `conventions/` after the plugin is installed

**Done when:** `claude plugin validate` passes and the file-reading test result is available for review. If the skill cannot read the files, stop and choose a new location for `conventions/`.

### Step 2: Write the standards

- [ ] Research and present options for commits, branches, pull requests, and merging
- [ ] The project owner chooses
- [ ] Write `commits.md`, `branches.md`, `pull-requests.md`, and `merging.md`
- [ ] Write `skills/git-workflow/SKILL.md`, linking directly to every file
- [ ] Point `.claude/CLAUDE.md` to the skill
- [ ] Add `.github/pull_request_template.md`

**Done when:** at least one pull request in this repository follows all the standards and has passed human review.

## v0.1: Automated checks (proposed)

Starts once v0 has been used on real work and the rules have settled.

- [ ] Choose which rules must be enforced and which are left to human review
- [ ] Add hooks and CI for rules a script can check, such as commit format and branch names
- [ ] Develop this repository with a released version of the plugin, so that a hook being edited cannot block its own fix

**Done when:** work that breaks a rule is blocked with a message that explains the fix, and work that follows the rules passes.

## v0.2: Use in other projects (proposed)

- [ ] An init command that adds the files that must live in the adopter's repository, such as the pull request template and CI
- [ ] Ask only for what Wongchon cannot decide: who can approve, which areas are high risk, and how to run the tests
- [ ] Choose whether to ship the agent behavior rules to adopters
- [ ] Trial the installation in at least one other project

**Done when:** another project can install Wongchon and follow the standards without editing Wongchon's own files.

## Later: the full SDLC (proposed)

Stages are added one at a time, starting where work waits longest.

| Stage | AI agent | Human |
|---|---|---|
| Plan | Drafts `intent.md` | Accepts or closes it |
| Design | Writes `spec.md` | Approves the spec |
| Build | Writes `plan.md`, then the code and tests | Approves the plan |
| Test | Runs the tests and fixes failures | Reviews the evidence |
| Deploy | Opens and reviews pull requests | Approves the merge and release |
| Maintain | Diagnoses problems and writes a new `intent.md` | Chooses what to fix |

Before designing a stage, read the full source articles again.

## Open decisions

| Decision | Needed before |
|---|---|
| Whether to adopt all seven proposed agent behavior rules, including the exception that lets agents decide small, easily reversed details themselves | v0 step 1 |
| Commit format, branch names, pull request format, and merge method | v0 step 2 |
| Whether tool-generated `claude/*` branch names are exempt from the branch rules | v0 step 2 |

## Out of scope for now

- AI agents other than Claude Code
- GitLab, Bitbucket, or any host other than GitHub
- Rules for a specific language or framework, which belong in the adopter's repository

## References

- [The AI-native SDLC playbook](https://claude.com/resources/articles/the-ai-native-sdlc-playbook)
- [The path to an AI-native SDLC: where and how to start](https://claude.com/resources/articles/the-path-to-an-ai-native-sdlc-where-and-how-to-start)
