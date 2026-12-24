# Wongchon Roadmap

Wongchon (Thai: วงจร, "a repeating cycle") is a Claude Code plugin that gives every project that adopts it the same AI-native software development process. Adopters define their own requirements, AI agents do the work, and humans review and decide.

This document says what will be built, in what order, and when each step counts as done.

**Status:** v0 and v0.1 are complete. v0.2 is next, and its scope has to be agreed before work starts.

## Settled decisions

- [ADR-0001](docs/adrs/0001-build-a-claude-code-plugin.md): Build Wongchon as a Claude Code plugin
- [ADR-0002](docs/adrs/0002-support-github-only.md): Support GitHub only
- [ADR-0003](docs/adrs/0003-keep-the-plugin-in-a-subfolder.md): Keep the plugin in a subfolder (`plugins/wongchon/`, separate from the files used to develop this repository)
- [ADR-0004](docs/adrs/0004-keep-conventions-at-the-plugin-root.md): Keep conventions in one flat folder at the plugin root (`plugins/wongchon/conventions/`)
- [ADR-0005](docs/adrs/0005-write-the-repository-in-english.md): Write the repository in English (chat follows the language of the person)
- [ADR-0006](docs/adrs/0006-record-decisions-as-adrs.md): Record decisions as ADRs
- [ADR-0007](docs/adrs/0007-use-conventional-commits.md): Use Conventional Commits
- [ADR-0008](docs/adrs/0008-use-conventional-branch.md): Use Conventional Branch
- [ADR-0009](docs/adrs/0009-keep-the-details-in-the-pull-request.md): Keep the details in the pull request
- [ADR-0010](docs/adrs/0010-squash-merge-by-a-human.md): Squash merge, by a human only
- [ADR-0011](docs/adrs/0011-let-each-project-choose-its-language.md): Let each project choose its language
- [ADR-0012](docs/adrs/0012-test-every-skill-with-evals.md): Test every skill with evals
- [ADR-0013](docs/adrs/0013-require-adrs-that-meet-the-criteria.md): Require ADRs for decisions that meet the criteria
- [ADR-0014](docs/adrs/0014-use-only-listed-commit-scopes.md): Use only the commit scopes that a project lists
- [ADR-0016](docs/adrs/0016-enforce-rules-with-rulesets-ci-and-a-hook.md): Enforce rules with rulesets, CI, and a hook
- [ADR-0017](docs/adrs/0017-let-agents-use-the-owners-github-account.md): Let agents use the owner's GitHub account
- [ADR-0018](docs/adrs/0018-keep-running-evals-by-hand.md): Keep running evals by hand
- [ADR-0019](docs/adrs/0019-affect-only-projects-that-use-wongchon.md): Affect only the projects that use Wongchon
- [ADR-0020](docs/adrs/0020-write-the-scripts-in-python.md): Write the scripts in Python
- [ADR-0021](docs/adrs/0021-write-issues-in-two-formats.md): Write issues in two formats
- [ADR-0022](docs/adrs/0022-use-issue-types-and-one-label.md): Use issue types and one label
- [ADR-0024](docs/adrs/0024-name-the-stages-define-and-verify.md): Name the first and fourth stages Define and Verify
- [ADR-0025](docs/adrs/0025-use-backticks-in-titles.md): Use backticks for code, paths, and commands in titles
- [ADR-0026](docs/adrs/0026-keep-a-glossary-of-confusing-words.md): Keep a glossary of confusing words
- [ADR-0027](docs/adrs/0027-check-markdown-with-rumdl.md): Check and format Markdown with rumdl
- [ADR-0028](docs/adrs/0028-develop-with-the-skills-in-this-repository.md): Develop with the skills in this repository
- [ADR-0029](docs/adrs/0029-check-the-numbers-of-adrs-in-ci.md): Check the numbers of ADRs in CI
- [ADR-0030](docs/adrs/0030-require-branches-to-be-up-to-date.md): Require branches to be up to date before merging
- [ADR-0031](docs/adrs/0031-use-mit-and-mit-0.md): Use MIT, and MIT-0 for the files that init copies
- [ADR-0032](docs/adrs/0032-limit-what-the-init-command-does.md): Let the init command change files and report GitHub settings
- [ADR-0033](docs/adrs/0033-copy-the-scripts-into-each-project.md): Copy the scripts into each project and update them with init
- [ADR-0034](docs/adrs/0034-ship-four-agent-behavior-rules.md): Ship four agent behavior rules in a file of their own
- [ADR-0035](docs/adrs/0035-name-the-init-command-setup-project.md): Name the init command `setup-project`
- [ADR-0036](docs/adrs/0036-keep-wongchons-files-in-one-folder.md): Keep Wongchon's files in `.wongchon/`
- [ADR-0037](docs/adrs/0037-start-verification-points-with-the-result.md): Start every point of Verification with its result
- [ADR-0038](docs/adrs/0038-use-forge-checks-and-roadmap-as-scopes.md): Use `forge`, `checks`, and `roadmap` as the commit scopes
- [ADR-0039](docs/adrs/0039-require-wongchons-pull-request-headings.md): Require Wongchon's headings in an existing pull request template
- Wongchon is developed with Wongchon (dogfooding).

## Overview

| Version | Goal | Status |
|---|---|---|
| v0 | Git and ADR standards that this repository follows itself | Done |
| v0.1 | Automated checks for the standards, and standards for issues, labels, and the glossary | Done |
| v0.2 | Other projects can install and use Wongchon | Next, proposed |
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
- [x] Record the choices as ADRs
- [x] Write `commits.md`, `branches.md`, `pull-requests.md`, and `merging.md`
- [x] Write `skills/git-workflow/SKILL.md`, linking directly to every file
- [x] Point `CLAUDE.md` to the skill
- [x] Add `.github/pull_request_template.md`

**Done when:** at least one pull request in this repository follows all the standards and has passed human review.

### Step 3: Add evals for skills

- [x] Record the rule as an ADR: every skill has at least three eval cases, written before the skill, and they run again whenever the skill or a convention it uses changes
- [x] Write evals for `git-workflow` that run with `claude plugin eval`, including the failures found while testing it by hand
- [x] Add the rule and the command to run the evals to `CLAUDE.md`

**Done when:** the `git-workflow` evals pass, the report shows the difference the plugin makes, and a rule deliberately removed from a convention makes at least one case fail.

### Step 4: Write the ADR standard

- [x] The project owner chooses whether adopters must write ADRs or are only encouraged to
- [x] Move the rules from `docs/adrs/README.md` to `conventions/adrs.md`, and keep only the index and a link there
- [x] Write evals for a skill that helps record a decision, then write the skill (`record-decision`), linking directly to `conventions/adrs.md`
- [x] Point `CLAUDE.md` to the skill

**Done when:** the rules exist only in `conventions/adrs.md`, and an ADR in this repository has been written with the skill and has passed human review.

## v0.1: Automated checks, issue standards, and glossary

### Step 1: Add automated checks

Starts once v0 has been used on real work and the rules have settled.

- [x] Choose which rules must be enforced and which are left to human review
- [x] Add hooks and CI for rules a script can check, such as commit format and branch names
- [x] Create the ruleset for `main`: require a pull request, squash merging, and passing checks. A repository admin has to do this
- [x] Add a hook that blocks AI agents from merging or pushing to `main`
- [x] Run the hook from `main` when developing this repository, so that a hook being edited cannot block its own fix

**Done when:** work that breaks a rule is blocked with a message that explains the fix, and work that follows the rules passes.

### Step 2: Write the standards for issues and labels

- [x] Research and present options for issues and labels on GitHub
- [x] The project owner chooses
- [x] Record the choices as ADRs
- [x] Write the conventions for issues and labels
- [x] Write the evals, then add the conventions to `git-workflow` or to a new skill
- [x] Set up this repository's own issues and labels to match

**Done when:** the evals pass, and at least one issue in this repository follows the standards, has been closed by a pull request, and has passed human review.

### Step 3: Write the glossary standard

The project owner has chosen:

- The rules are in `conventions/glossary.md`.
- The terms are in `GLOSSARY.md` at the root of each project, not in `docs/glossary.md`. This keeps a file that AI agents must read before they start next to `CLAUDE.md`. The rest of the reason is personal preference.
- The project's `CLAUDE.md` loads the terms with `@GLOSSARY.md`.
- Each term has its meaning, its name in code (`In code`), and the words not to use for it (`Avoid`).

Work:

- [x] Record these choices as an ADR when work on this step starts
- [x] Write `conventions/glossary.md`
- [x] Write the evals, then add the convention to an existing skill or to a new one
- [x] Add `GLOSSARY.md` to this repository and load it in `CLAUDE.md`

**Done when:** the evals pass, and this repository's `GLOSSARY.md` follows the standard and has passed human review.

## v0.2: Use in other projects (proposed)

- [x] Choose what the init command does, what it asks, how it updates a project, and which license the copied files have
- [x] Write the evals, then the skill `setup-project`, which is the init command ([ADR-0032](docs/adrs/0032-limit-what-the-init-command-does.md), [ADR-0035](docs/adrs/0035-name-the-init-command-setup-project.md)):
  - Add the templates, the CI workflow, the hook, and the permission for Wongchon's skills
  - Create the label `needs-decision` after asking, and allow this in `conventions/issues.md`
  - Propose a list of commit scopes when earlier commits already use scopes
  - Ask for the project's language and how to run the tests, only when it cannot find them
  - Check the merge settings and the ruleset, and tell the adopter what to change
- [x] Make it safe to run `setup-project` again, to update a project ([ADR-0033](docs/adrs/0033-copy-the-scripts-into-each-project.md), [ADR-0036](docs/adrs/0036-keep-wongchons-files-in-one-folder.md))
- [ ] Put the templates, the workflow, and the rules that `setup-project` copies under MIT-0, as the scripts already are ([ADR-0031](docs/adrs/0031-use-mit-and-mit-0.md))
- [x] Choose whether to ship the agent behavior rules to adopters
- [ ] Write an eval for each of the four rules, then ship the ones that make a difference in `.claude/rules/wongchon.md` ([ADR-0034](docs/adrs/0034-ship-four-agent-behavior-rules.md))
- [ ] Trial the installation in at least one other project, and check that cloud sessions load `.claude/rules/wongchon.md`

**Done when:** another project can install Wongchon and follow the standards without editing Wongchon's own files.

## Later: the full SDLC (proposed)

Stages are added one at a time, starting where work waits longest.

| Stage | AI agent | Human |
|---|---|---|
| Define | Drafts `intent.md` | Accepts or closes it |
| Design | Writes `spec.md` | Approves the spec |
| Build | Writes `plan.md`, then the code and tests | Approves the plan |
| Verify | Runs the tests and fixes failures | Reviews the evidence |
| Deploy | Opens and reviews pull requests | Approves the merge and release |
| Maintain | Diagnoses problems and writes a new `intent.md` | Chooses what to fix |

Before designing a stage, read the full source articles again. They call Define "Plan" and Verify "Test" ([ADR-0024](docs/adrs/0024-name-the-stages-define-and-verify.md)).

Work that does not belong to one stage:

- [ ] Have `setup-project` ask who can approve and which areas are high risk, once a stage uses the answers
- [ ] Choose whether to have a standard for milestones, and which one
- [ ] Write the standard for GitHub Projects, building on the standards for issues and labels from v0.1

## Open decisions

None.

## Out of scope for now

- AI agents other than Claude Code
- GitLab, Bitbucket, or any host other than GitHub
- Rules for a specific language or framework, which belong in the adopter's repository

## References

- [The AI-native SDLC playbook](https://claude.com/resources/articles/the-ai-native-sdlc-playbook)
- [The path to an AI-native SDLC: where and how to start](https://claude.com/resources/articles/the-path-to-an-ai-native-sdlc-where-and-how-to-start)
