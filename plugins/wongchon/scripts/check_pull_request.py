"""Checks a pull request against conventions/pull-requests.md, branches.md, and commits.md.

Usage: PR_TITLE=... PR_BRANCH=... PR_BODY=... python3 check_pull_request.py [path to CLAUDE.md]

Prints every problem and exits with 1 if there is any.
"""

import os
import re
import sys

from commit_and_branch_rules import check_branch, check_title, list_scopes

HEADINGS = ("Why", "What changed", "Impact", "Tradeoffs", "Verification", "Review focus", "Screenshots")
REQUIRED = ("Why", "What changed", "Verification")

CHECKBOX = re.compile(r"\s*(?:[-*+]|\d+\.)\s+\[[ xX]\]")
CHAT_LINK = re.compile(r"claude\.ai/(?:code/session|chat/|share/)|(?:chatgpt|chat\.openai)\.com/(?:c|share)/")
# Lines that do not fill a section: blank lines, headings, rules, tool footers, and "None".
FILLER = re.compile(r"\s*|#+ .*|---+|.*Generated (?:by|with) \[Claude Code\].*|[-*\s]*(?:[Nn]one|NONE|[Nn]/[Aa])\.?\s*")


def visible_lines(body):
    """Yield (line, is_code) without HTML comments, which may cover several lines."""
    in_code = in_comment = False
    for line in body.replace("\r\n", "\n").split("\n"):
        if not in_comment and re.match(r" *(?:```|~~~)", line):
            in_code = not in_code
            yield line, True
            continue
        if in_code:
            yield line, True
            continue
        visible = ""
        while line:
            before, marker, line = line.partition("-->" if in_comment else "<!--")
            if not in_comment:
                visible += before
            if marker:
                in_comment = not in_comment
        yield visible, False


def check_body(body):
    problems = []
    filled = {}  # Every heading so far, and whether its section has any text
    current, last_position = None, -1
    has_checkbox = has_chat_link = False

    for line, is_code in visible_lines(body):
        if is_code:
            filled[current] = True
            continue
        if line.startswith("## "):
            current = line[3:].strip()
            if current not in HEADINGS:
                problems.append(
                    'The heading "## %s" is not one of the standard headings: %s.' % (current, ", ".join(HEADINGS))
                )
            elif current in filled:
                problems.append('The heading "## %s" appears more than once.' % current)
            elif HEADINGS.index(current) < last_position:
                problems.append(
                    'The heading "## %s" is out of order. The order is: %s.' % (current, ", ".join(HEADINGS))
                )
            else:
                last_position = HEADINGS.index(current)
            filled.setdefault(current, False)
            continue
        has_checkbox = has_checkbox or CHECKBOX.match(line) is not None
        has_chat_link = has_chat_link or CHAT_LINK.search(line) is not None
        if not FILLER.fullmatch(line):
            filled[current] = True

    for heading, has_text in filled.items():
        if heading is not None and not has_text:
            problems.append(
                'The section "## %s" is empty. Fill it in, or delete the heading if it is optional.' % heading
            )
    for heading in REQUIRED:
        if heading not in filled:
            problems.append('The heading "## %s" is missing.' % heading)
    if has_checkbox:
        problems.append("The description has a checkbox. Write what was done as plain bullets.")
    if has_chat_link:
        problems.append("The description links to an AI chat session. Remove the link.")
    return problems


def main():
    scopes = list_scopes(sys.argv[1] if len(sys.argv) > 1 else "CLAUDE.md")
    problems = (
        check_title(os.environ.get("PR_TITLE", ""), scopes)
        + check_branch(os.environ.get("PR_BRANCH", ""))
        + check_body(os.environ.get("PR_BODY", ""))
    )
    if not problems:
        print("The pull request follows the rules.")
        return 0
    print("The pull request breaks these rules:")
    for problem in problems:
        print("- " + problem)
        # Shown on the pull request itself. Percent signs have a meaning in workflow commands.
        if os.environ.get("GITHUB_ACTIONS"):
            print("::error title=Pull request rules::" + problem.replace("%", "%25"))
    return 1


if __name__ == "__main__":
    sys.exit(main())
