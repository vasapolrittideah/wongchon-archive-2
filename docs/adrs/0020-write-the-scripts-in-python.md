# ADR-0020: Write the scripts in Python

Status: Accepted

## Context

The scripts that check the rules ([ADR-0016](0016-enforce-rules-with-rulesets-ci-and-a-hook.md)) were first written in Bash. The one for the hook grew to 473 lines, partly in awk, because it has to tell a command from text that only mentions it. The [Google Shell Style Guide](https://google.github.io/styleguide/shellguide.html) advises using another language above 100 lines.

The hook and CI share the rules for commits and branches, so their scripts need the same language.

## Considered options

- **Python:** easier to read and change, and reads JSON without `jq`. Windows does not include it, and macOS has it only with the developer tools.
- **Bash:** nothing to rewrite, and most machines can run it. Later changes are harder and riskier, and it needs `jq` or Python to read JSON.

## Decision

Write all the scripts and their tests in Python, using only its standard library.

The project owner chose the recommended option, based on the tradeoffs above, and asked for the tests to be in Python too. No other reasons were given.

## Consequences

- Everyone who works on a project with the hook needs Python 3. Without it, the hook blocks every command and says what to install.
- The scripts have to work with Python 3.9, which macOS has with its developer tools.
- File names use underscores, because Python cannot import a file with a hyphen in its name.
