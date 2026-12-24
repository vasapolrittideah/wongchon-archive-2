"""The rules in conventions/commits.md and conventions/branches.md that a script can check.

Each check returns one sentence for each problem, and an empty list when there is none.
Works with Python 3.9, which macOS ships with its developer tools.
"""

import re

COMMIT_TYPES = ("feat", "fix", "docs", "refactor", "perf", "test", "build", "ci", "chore")
BRANCH_TYPES = ("feat", "fix", "hotfix", "release", "chore")
# Names that AI tools create. They are allowed when the branch could not be renamed.
TOOL_PREFIXES = ("ai/", "claude/", "codex/", "copilot/", "cursor/", "worktree-")

TITLE = re.compile(r"(?:%s)(?:\(([^()]+)\))?!?: (\S.*)" % "|".join(COMMIT_TYPES))
BRANCH = re.compile(
    r"(?:(?:%s)/|%s)[a-z0-9]+(?:[.-][a-z0-9]+)*" % ("|".join(BRANCH_TYPES), "|".join(TOOL_PREFIXES))
)


def list_scopes(path):
    """Return the names under "## Commit scopes" in a CLAUDE.md file."""
    try:
        with open(path, encoding="utf-8", errors="replace") as file:
            lines = file.read().splitlines()
    except OSError:
        return []
    scopes, inside = [], False
    for line in lines:
        if re.match(r"#+ ", line):
            inside = re.fullmatch(r"## Commit scopes\s*", line) is not None
        elif inside:
            item = re.match(r"[-*] `([^`]+)`", line)
            if item:
                scopes.append(item.group(1))
    return scopes


def check_title(title, scopes):
    match = TITLE.fullmatch(title)
    if not match:
        return [
            'The title does not follow the format "<type>: <title>", such as "feat: add CSV export". '
            "Types: %s." % ", ".join(COMMIT_TYPES)
        ]
    scope, text = match.groups()
    problems = []
    if scope and not scopes:
        problems.append(
            'The title has a scope, but CLAUDE.md does not list any under "## Commit scopes". Remove the scope.'
        )
    elif scope and scope not in scopes:
        problems.append(
            'The scope "%s" is not in the list in CLAUDE.md. Use one of: %s. Or leave it out.'
            % (scope, ", ".join(scopes))
        )
    length = len(title.replace("`", ""))
    if length > 72:
        problems.append("The title has %d characters without backticks. Use at most 72." % length)
    if "A" <= text[0] <= "Z":
        problems.append("The title starts with a capital letter after the colon. Start in lowercase.")
    if text.endswith("."):
        problems.append("The title ends with a period. Remove it.")
    return problems


def check_branch(name):
    if BRANCH.fullmatch(name):
        return []
    return [
        'The branch name does not follow the format "<type>/<description>", such as "feat/csv-export". '
        "Types: %s. Use only lowercase letters, numbers, and single hyphens or dots in the description."
        % ", ".join(BRANCH_TYPES)
    ]
