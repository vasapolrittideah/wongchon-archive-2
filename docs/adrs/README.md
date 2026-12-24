# Architecture Decision Records

The decisions behind Wongchon and the reasons for them. The rules for writing one are in the [ADR convention](../../plugins/wongchon/conventions/adrs.md).

## Index

- [ADR-0001](0001-build-a-claude-code-plugin.md): Build Wongchon as a Claude Code plugin
- [ADR-0002](0002-support-github-only.md): Support GitHub only
- [ADR-0003](0003-keep-the-plugin-in-a-subfolder.md): Keep the plugin in a subfolder
- [ADR-0004](0004-keep-conventions-at-the-plugin-root.md): Keep conventions in one flat folder at the plugin root
- [ADR-0005](0005-write-the-repository-in-english.md): Write the repository in English
- [ADR-0006](0006-record-decisions-as-adrs.md): Record decisions as ADRs
- [ADR-0007](0007-use-conventional-commits.md): Use Conventional Commits
- [ADR-0008](0008-use-conventional-branch.md): Use Conventional Branch
- [ADR-0009](0009-keep-the-details-in-the-pull-request.md): Keep the details in the pull request
- [ADR-0010](0010-squash-merge-by-a-human.md): Squash merge, by a human only
- [ADR-0011](0011-let-each-project-choose-its-language.md): Let each project choose its language
- [ADR-0012](0012-test-every-skill-with-evals.md): Test every skill with evals
- [ADR-0013](0013-require-adrs-that-meet-the-criteria.md): Require ADRs for decisions that meet the criteria
- [ADR-0014](0014-use-only-listed-commit-scopes.md): Use only the commit scopes that a project lists
- [ADR-0015](0015-scope-commits-by-topic.md): Scope this repository's commits by topic
- [ADR-0016](0016-enforce-rules-with-rulesets-ci-and-a-hook.md): Enforce rules with rulesets, CI, and a hook
- [ADR-0017](0017-let-agents-use-the-owners-github-account.md): Let agents use the owner's GitHub account
- [ADR-0018](0018-keep-running-evals-by-hand.md): Keep running evals by hand
- [ADR-0019](0019-affect-only-projects-that-use-wongchon.md): Affect only the projects that use Wongchon
- [ADR-0020](0020-write-the-scripts-in-python.md): Write the scripts in Python
- [ADR-0021](0021-write-issues-in-two-formats.md): Write issues in two formats
- [ADR-0022](0022-use-issue-types-and-one-label.md): Use issue types and one label
- [ADR-0023](0023-list-only-the-scopes-that-recur.md): List only the scopes that recur
- [ADR-0024](0024-name-the-stages-define-and-verify.md): Name the first and fourth stages Define and Verify
- [ADR-0025](0025-use-backticks-in-titles.md): Use backticks for code, paths, and commands in titles
- [ADR-0026](0026-keep-a-glossary-of-confusing-words.md): Keep a glossary of confusing words
- [ADR-0027](0027-check-markdown-with-rumdl.md): Check and format Markdown with rumdl
- [ADR-0028](0028-develop-with-the-skills-in-this-repository.md): Develop with the skills in this repository
- [ADR-0029](0029-check-the-numbers-of-adrs-in-ci.md): Check the numbers of ADRs in CI
- [ADR-0030](0030-require-branches-to-be-up-to-date.md): Require branches to be up to date before merging
- [ADR-0031](0031-use-mit-and-mit-0.md): Use MIT, and MIT-0 for the files that init copies
- [ADR-0032](0032-limit-what-the-init-command-does.md): Let the init command change files and report GitHub settings
- [ADR-0033](0033-copy-the-scripts-into-each-project.md): Copy the scripts into each project and update them with init
- [ADR-0034](0034-ship-four-agent-behavior-rules.md): Ship four agent behavior rules in a file of their own
- [ADR-0035](0035-name-the-init-command-setup-project.md): Name the init command `setup-project`
- [ADR-0036](0036-keep-wongchons-files-in-one-folder.md): Keep Wongchon's files in `.wongchon/`
- [ADR-0037](0037-start-verification-points-with-the-result.md): Start every point of Verification with its result
- [ADR-0038](0038-use-forge-checks-and-roadmap-as-scopes.md): Use `forge`, `checks`, and `roadmap` as the commit scopes
- [ADR-0039](0039-require-wongchons-pull-request-headings.md): Require Wongchon's headings in an existing pull request template
