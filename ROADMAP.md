# Wongchon Roadmap

Wongchon (Thai: วงจร, "a repeating cycle") is a Claude Code plugin that gives every project that adopts it the same AI-native software development process. Adopters define their own requirements, AI agents do the work, and humans review and decide.

This document says what will be built, in what order, and when each step counts as done.

**Status:** v0 in progress.

## Settled decisions

- [ADR-0001](docs/adrs/0001-build-a-claude-code-plugin.md): Build Wongchon as a Claude Code plugin
- [ADR-0002](docs/adrs/0002-support-github-only.md): Support GitHub only
- [ADR-0003](docs/adrs/0003-keep-the-plugin-in-a-subfolder.md): Keep the plugin in a subfolder (`plugins/wongchon/`, separate from the files used to develop this repository)
- [ADR-0004](docs/adrs/0004-keep-conventions-at-the-plugin-root.md): Keep conventions in one flat folder at the plugin root (`plugins/wongchon/conventions/`)
- [ADR-0005](docs/adrs/0005-write-the-repository-in-english.md): Write the repository in English (chat follows the language of the person)
- [ADR-0006](docs/adrs/0006-record-decisions-as-adrs.md): Record decisions as ADRs
- Wongchon is developed with Wongchon (dogfooding).

## Overview

| Version | Goal | Status |
|---|---|---|
| v0 | Git and ADR standards that this repository follows itself | In progress |
| v0.1 | Automated checks for the standards | Proposed |
| v0.2 | Other projects can install and use Wongchon | Proposed |
| Later | The full SDLC is covered | Proposed |

Proposed items can change and must be agreed again before work on them starts.

## v0: Git and ADR standards

The rules are text that agents read and follow. Humans check them during review. Nothing is enforced automatically yet.

### Step 1: Set up the structure

- [x] Create `.claude-plugin/marketplace.json` and `plugins/wongchon/.claude-plugin/plugin.json`
- [x] Write the agent behavior rules in `CLAUDE.md` (they apply to this repository only)
- [x] Write `conventions/README.md` as an index: what each file covers, which skills use it, and how to add a file
- [x] Record the settled decisions in `docs/adrs/`
- [x] Write the repository `README.md`
- [x] Test that a skill can read files in `conventions/` after the plugin is installed

**Done when:** `claude plugin validate` passes and the file-reading test result is available for review. The result is in [ADR-0004](docs/adrs/0004-keep-conventions-at-the-plugin-root.md).

### Step 2: Write the Git standards

- [x] Research and present options for commits, branches, pull requests, and merging
- [x] The project owner chooses
- [ ] Record the choices as ADRs
- [ ] Write `commits.md`, `branches.md`, `pull-requests.md`, and `merging.md`
- [ ] Write `skills/git-workflow/SKILL.md`, linking directly to every file
- [ ] Point `CLAUDE.md` to the skill
- [ ] Add `.github/pull_request_template.md`

What was chosen:

- **Commits:** Conventional Commits, with an imperative title of at most 72 characters.
- **Branches:** Conventional Branch, such as `feat/git-workflow-skill`. Use `claude/` only when a tool sets the name.
- **Pull requests:** a specific title in the commit format. Why, What changed, and Verification are always present. Impact, Tradeoffs, Review focus, and Screenshots are added only when relevant. Questions for the project owner are asked in chat, not in the pull request.
- **Merging:** squash only, with the pull request title as the whole commit message. A human always merges.

**Done when:** at least one pull request in this repository follows all the standards and has passed human review.

### Step 3: Write the ADR standard

- [ ] The project owner chooses whether adopters must write ADRs or are only encouraged to
- [ ] Move the rules from `docs/adrs/README.md` to `conventions/adrs.md`, and keep only the index and a link there
- [ ] Write a skill that helps record a decision, linking directly to `conventions/adrs.md`
- [ ] Point `CLAUDE.md` to the skill

**Done when:** the rules exist only in `conventions/adrs.md`, and an ADR in this repository has been written with the skill and has passed human review.

## v0.1: Automated checks (proposed)

Starts once v0 has been used on real work and the rules have settled.

- [ ] Choose which rules must be enforced and which are left to human review
- [ ] Add hooks and CI for rules a script can check, such as commit format and branch names
- [ ] Develop this repository with a released version of the plugin, so that a hook being edited cannot block its own fix

**Done when:** work that breaks a rule is blocked with a message that explains the fix, and work that follows the rules passes.

## v0.2: Use in other projects (proposed)

- [ ] An init command that adds the files that must live in the adopter's repository, such as the pull request template and CI
- [ ] Ask only for what Wongchon cannot decide: who can approve, which areas are high risk, and how to run the tests
- [ ] Check the repository's merge settings and tell the adopter what to change. The init command cannot rely on changing them itself, because Claude Code cloud sessions block writes to repository settings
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
| Where `Closes: #N` goes in a pull request. Proposed: on its own line at the end of Why | v0 step 2 |
| How to link a commit to its pull request, if GitHub does not add the number to the squash commit title | v0 step 2 |
| Whether adopters must write ADRs or are only encouraged to | v0 step 3 |
| Which license to use. The repository is public but has none | v0.2 |

## Out of scope for now

- AI agents other than Claude Code
- GitLab, Bitbucket, or any host other than GitHub
- Rules for a specific language or framework, which belong in the adopter's repository

## References

- [The AI-native SDLC playbook](https://claude.com/resources/articles/the-ai-native-sdlc-playbook)
- [The path to an AI-native SDLC: where and how to start](https://claude.com/resources/articles/the-path-to-an-ai-native-sdlc-where-and-how-to-start)
