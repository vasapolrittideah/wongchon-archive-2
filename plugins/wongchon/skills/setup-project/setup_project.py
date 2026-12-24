"""Copies the files of Wongchon into a project, for the skill setup-project.

Usage: python3 setup_project.py, in the root folder of the project

Replaces the files that belong to Wongchon. Adds the templates only when the
project has none of its own, and prints how the existing ones differ.
It does not touch .claude/, so that Claude Code asks a person about changes there.
Works with Python 3.9, which macOS ships with its developer tools.
"""

import difflib
import json
import os
import sys

PLUGIN = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
TEMPLATES = os.path.join(PLUGIN, "templates")
INSTALLED = ".wongchon/installed.json"


def read(path):
    with open(path, encoding="utf-8", errors="replace") as file:
        return file.read()


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as file:
        file.write(text)


def files_in(folder):
    """Return the paths of the files directly in a folder, or nothing if there is no such folder."""
    if not os.path.isdir(folder):
        return []
    paths = ["%s/%s" % (folder, name) if folder != "." else name for name in sorted(os.listdir(folder))]
    return [path for path in paths if os.path.isfile(path)]


def installed_version():
    """Return the version from an earlier setup, or None if this is the first one."""
    if not os.path.isfile(INSTALLED):
        return None
    try:
        return str(json.loads(read(INSTALLED))["version"])
    except (ValueError, KeyError, TypeError):
        return "an unknown version"


def pull_request_templates():
    """Return the pull request templates of the project. GitHub looks in three folders."""
    found = []
    for folder in (".github", ".", "docs"):
        found += [path for path in files_in(folder) if path.lower().endswith("pull_request_template.md")]
        found += files_in(folder + "/PULL_REQUEST_TEMPLATE")
    return found


def show_difference(path, template):
    lines = difflib.unified_diff(
        read(path).splitlines(), read(template).splitlines(), path, "Wongchon's template", lineterm=""
    )
    return "\n".join(lines)


def replace_own_files():
    scripts = os.path.join(PLUGIN, "scripts")
    sources = {
        ".wongchon/" + name: os.path.join(scripts, name)
        for name in sorted(os.listdir(scripts))
        if name.endswith(".py") or name == "LICENSE"
    }
    sources[".github/workflows/wongchon.yml"] = os.path.join(TEMPLATES, "wongchon.yml")
    for path, source in sources.items():
        state = "Added"
        if os.path.exists(path):
            state = "Same" if read(path) == read(source) else "Updated"
        if state != "Same":
            write(path, read(source))
        print("%s: %s" % (state, path))


def add_templates(existing, templates):
    """Add templates by their path in the project, or say how the existing ones differ."""
    if not existing:
        for path, template in templates.items():
            write(path, read(template))
            print("Added: " + path)
        return
    for path in existing:
        template = templates.get(path)
        if len(templates) == 1:
            template = next(iter(templates.values()))
        if template is None:
            print("Kept, not one of Wongchon's templates: " + path)
        elif read(path) == read(template):
            print("Same: " + path)
        else:
            print("Kept, but it differs from Wongchon's template: %s\n%s" % (path, show_difference(path, template)))
    if len(templates) > 1:
        for path in templates:
            if path not in existing:
                print("Not added, because the project has other templates: " + path)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    if not os.path.exists(".git"):
        print("Run this in the root folder of a Git repository. Nothing was changed.", file=sys.stderr)
        return 1
    version = json.loads(read(os.path.join(PLUGIN, ".claude-plugin", "plugin.json")))["version"]
    previous = installed_version()
    if previous is None:
        print("First setup of Wongchon, version %s" % version)
    else:
        print("Update of Wongchon from %s to %s" % (previous, version))

    replace_own_files()
    write(INSTALLED, json.dumps({"version": version}) + "\n")

    add_templates(
        pull_request_templates(),
        {".github/pull_request_template.md": os.path.join(TEMPLATES, "pull_request_template.md")},
    )
    folder = os.path.join(TEMPLATES, "ISSUE_TEMPLATE")
    add_templates(
        [path for path in files_in(".github/ISSUE_TEMPLATE") if os.path.basename(path) != "config.yml"],
        {".github/ISSUE_TEMPLATE/" + name: os.path.join(folder, name) for name in sorted(os.listdir(folder))},
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
