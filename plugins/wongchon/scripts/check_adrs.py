"""Checks the numbers and the list of the ADRs against conventions/adrs.md.

Usage: python3 check_adrs.py [folder, docs/adrs by default]

Two branches can take the same number at the same time. The second one fails
this check after it has merged the first.

Prints every problem and exits with 1 if there is any.
Works with Python 3.9, which macOS ships with its developer tools.
"""

import os
import re
import sys

FILE_NAME = re.compile(r"(\d{4})-[^/]+\.md")
HEADING = re.compile(r"# ADR-(\d{4}): (.+)")
LIST_ENTRY = re.compile(r"- \[ADR-(\d{4})\]\((\d[^)/]*\.md)\): (.+)")


def read_lines(path):
    with open(path, encoding="utf-8") as file:
        return [line.rstrip() for line in file]


def check_adrs(folder):
    if not os.path.isdir(folder):
        return []
    problems = []
    titles = {}  # File name to the title in its heading
    files_by_number = {}
    for name in sorted(os.listdir(folder)):
        if name == "README.md" or not name.endswith(".md"):
            continue
        match = FILE_NAME.fullmatch(name)
        if not match:
            problems.append('%s has to be named "NNNN-short-title.md", with four digits.' % name)
            continue
        number = match.group(1)
        files_by_number.setdefault(number, []).append(name)
        heading = HEADING.fullmatch((read_lines(os.path.join(folder, name)) or [""])[0])
        if heading and heading.group(1) == number:
            titles[name] = heading.group(2)
        else:
            titles[name] = None
            problems.append('%s has to start with "# ADR-%s: <title>".' % (name, number))
    if not files_by_number:
        return problems

    next_number = int(max(files_by_number)) + 1
    for number, names in files_by_number.items():
        if len(names) > 1:
            problems.append(
                "ADR-%s is used by %s. Give the one that is not on the main branch yet the number %04d, in its "
                "name, its heading, and every link to it." % (number, " and ".join(names), next_number)
            )

    list_path = os.path.join(folder, "README.md")
    if not os.path.isfile(list_path):
        return problems + ["README.md, which lists every ADR, is missing."]
    listed = set()
    for line in read_lines(list_path):
        entry = LIST_ENTRY.fullmatch(line)
        if not entry:
            continue
        number, name, title = entry.groups()
        listed.add(name)
        if name not in titles:
            problems.append("README.md lists %s, which does not exist." % name)
        elif not name.startswith(number):
            problems.append("README.md calls %s ADR-%s. The number has to match the file." % (name, number))
        elif titles[name] and titles[name] != title:
            problems.append('README.md calls %s "%s", but its title is "%s".' % (name, title, titles[name]))
    for name in titles:
        if name not in listed:
            problems.append("%s is not in the list in README.md." % name)
    return problems


def main():
    problems = check_adrs(sys.argv[1] if len(sys.argv) > 1 else os.path.join("docs", "adrs"))
    if not problems:
        print("The ADRs follow the rules.")
        return 0
    print("The ADRs break these rules:")
    for problem in problems:
        print("- " + problem)
        # Shown on the pull request itself. Percent signs have a meaning in workflow commands.
        if os.environ.get("GITHUB_ACTIONS"):
            print("::error title=ADR rules::" + problem.replace("%", "%25"))
    return 1


if __name__ == "__main__":
    sys.exit(main())
