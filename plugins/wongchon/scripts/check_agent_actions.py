"""A PreToolUse hook that blocks an AI agent from merging or approving a pull
request, pushing to main, or committing with a title that breaks the format.
It warns about branch names.

Reads the hook input from stdin. Exits with 2 to block. Any other failure also
has to block, so set "onFailure": "block" on the hook.
Works with Python 3.9, which macOS ships with its developer tools.

A script that the agent writes and runs can still get around this. The ruleset
on GitHub protects main from that, but nothing else stops a merge.
"""

import json
import os
import re
import subprocess
import sys

# The hook setting can also pass both files to Python as one script.
if "check_title" not in globals():
    from commit_and_branch_rules import TOOL_PREFIXES, check_branch, check_title, list_scopes

# Stands for a value that is only known when the command runs, such as $NAME.
UNKNOWN = "\x1d"

KEYWORDS = {"if", "then", "else", "elif", "do", "while", "until", "!", "{", "time"}
WRAPPERS = {"sudo", "env", "command", "builtin", "exec", "nohup", "nice", "timeout", "stdbuf", "setsid", "xargs"}
SHELLS = {"bash", "sh", "zsh", "dash"}
CHECKED = {"git", "gh", "curl", "eval"} | SHELLS

MERGE_MUTATION = re.compile("mergePullRequest|enablePullRequestAutoMerge|enqueuePullRequest|mergeBranch")
MERGE_PATH = re.compile(r".*/pulls/[^/]+/(?:ccr/)?(?:merge|merge-async|auto.merge)/?|(?:.*/)?repos/[^/]+/[^/]+/merges/?")
BRANCH_PATH = re.compile(r".*/git/refs/heads/([^?]+)")
APPROVE_EVENT = re.compile(r'event"?\s*:\s*"?APPROVE')


class Blocked(Exception):
    """The action breaks a rule. The message tells the agent what to do instead."""


def block_merge():
    raise Blocked(
        "only a human merges, even when someone asks you to do it. Make sure the pull request is open and "
        "ready, give the person the link, and ask them to merge it."
    )


def block_approval():
    raise Blocked("only a human approves a pull request. Give the person the link and ask them to review it.")


def block_push(branch):
    raise Blocked(
        'changes reach "%s" only through a pull request. Push your branch instead, and open a pull request '
        "if the person asked for one." % branch
    )


# Reading shell commands


class Command:
    """One simple command: its words without quotes, and its here-document."""

    def __init__(self):
        self.words = []
        self.here_document = None


class ShellReader:
    """Splits a shell script into simple commands.

    This tells a command from text that only mentions it, such as a commit
    message. It covers what agents normally write, not the whole shell language.
    """

    def __init__(self, text):
        self.text = text + "\n"
        self.position = 0
        self.commands = []

    def next(self, length=1):
        return self.text[self.position : self.position + length]

    def read(self, closing=None):
        """Read up to the closing character. Return what the commands print, if it is known."""
        return ScriptPart(self).read(closing)

    def substitution(self, closing):
        return self.read(closing).rstrip("\n")

    def dollar(self, quoted):
        """Read what follows a dollar sign and return its value."""
        self.position += 1
        following = self.next()
        if following == "(" and self.next(2) != "((":
            self.position += 1
            return self.substitution(")")
        if following in ("(", "{"):
            closing, depth = {"(": ")", "{": "}"}[following], 0
            while self.next():
                depth += {following: 1, closing: -1}.get(self.next(), 0)
                self.position += 1
                if depth == 0:
                    break
            return UNKNOWN
        if following == "'" and not quoted:
            self.position += 1
            value = ""
            while self.next() not in ("", "'"):
                if self.next() == "\\":
                    self.position += 1
                    value += {"n": "\n", "t": "\t"}.get(self.next(), self.next())
                else:
                    value += self.next()
                self.position += 1
            self.position += 1
            return value
        name = re.compile(r"[A-Za-z_][A-Za-z0-9_]*|[0-9@*#?$!-]").match(self.text, self.position)
        if name:
            self.position = name.end()
            return UNKNOWN
        return "$"

    def double_quoted(self):
        value = ""
        while self.next():
            character = self.next()
            if character == '"':
                self.position += 1
                break
            if character == "\\":
                escaped = self.next(2)[1:]
                if escaped != "\n":
                    value += escaped if escaped in '$`"\\' else character + escaped
                self.position += 2
            elif character == "$":
                value += self.dollar(quoted=True)
            elif character == "`":
                self.position += 1
                value += self.substitution("`")
            else:
                value += character
                self.position += 1
        return value


class ScriptPart:
    """A whole script, or the part of it inside $(...) or backticks."""

    def __init__(self, reader):
        self.reader = reader
        self.commands = []
        self.command = Command()
        self.word = None
        self.is_redirect_target = False
        self.waiting = []  # Here-documents that start on the next line

    def add(self, text):
        self.word = (self.word or "") + text

    def end_word(self):
        if self.word is not None:
            if not self.is_redirect_target:
                self.command.words.append(self.word)
            self.is_redirect_target = False
        self.word = None

    def end_command(self):
        self.end_word()
        if self.command.words:
            self.commands.append(self.command)
        self.command = Command()
        self.is_redirect_target = False

    def read(self, closing):
        reader = self.reader
        depth = 0
        while reader.next():
            character = reader.next()
            if character == closing and depth == 0:
                reader.position += 1
                break
            if character == "$":
                self.add(reader.dollar(quoted=False))
                continue
            if character in "<>":
                self.redirect(character)
                continue
            if character == "#" and self.word is None:
                while reader.next() != "\n":
                    reader.position += 1
                continue
            if character == "\\":
                if reader.next(2) != "\\\n":
                    self.add(reader.next(2)[1:])
                reader.position += 2
                continue
            reader.position += 1
            if character == "'":
                end = reader.text.find("'", reader.position)
                end = len(reader.text) if end < 0 else end
                self.add(reader.text[reader.position : end])
                reader.position = end + 1
            elif character == '"':
                self.add(reader.double_quoted())
            elif character == "`":
                self.add(reader.substitution("`"))
            elif character in " \t":
                self.end_word()
            elif character == "\n":
                self.end_command()
                self.here_documents()
            elif character == "&" and reader.next() == ">":
                pass
            elif character in ";&|()":
                self.end_command()
                depth = max(0, depth + {"(": 1, ")": -1}.get(character, 0))
            else:
                self.add(character)
        self.end_command()
        reader.commands += self.commands
        if len(self.commands) == 1 and self.commands[0].words == ["cat"]:
            if self.commands[0].here_document is not None:
                return self.commands[0].here_document
        return UNKNOWN

    def redirect(self, character):
        reader = self.reader
        if reader.next(2)[1:] == "(":
            reader.position += 2
            self.add(reader.substitution(")"))
            return
        if character == ">" and self.word is not None and self.word.isdigit():
            self.word = None
        self.end_word()
        if reader.next(3) == "<<<":
            reader.position += 3
        elif reader.next(2) == "<<":
            start = re.compile(r"<<(-?)[ \t]*([^ \t\n;&|()<>]*)").match(reader.text, reader.position)
            reader.position = start.end()
            delimiter = re.sub(r"['\"\\]", "", start.group(2))
            self.waiting.append((self.command, delimiter, bool(start.group(1)), delimiter != start.group(2)))
            return
        else:
            reader.position += 1
            while reader.next() and reader.next() in ">&|":
                reader.position += 1
        self.is_redirect_target = True

    def here_documents(self):
        reader = self.reader
        for command, delimiter, strips_tabs, is_literal in self.waiting:
            lines = []
            while reader.next():
                end = reader.text.index("\n", reader.position)
                line = reader.text[reader.position : end]
                reader.position = end + 1
                if strips_tabs:
                    line = line.lstrip("\t")
                if line == delimiter:
                    break
                lines.append(line + "\n")
            text = "".join(lines)
            if not is_literal:
                text = re.sub(r"\$[A-Za-z_{(][A-Za-z0-9_]*|`", UNKNOWN, text)
            command.here_document = text
        self.waiting = []


def split_commands(script):
    reader = ShellReader(script)
    reader.read()
    return reader.commands


def read_options(words, short="", long=(), joined=""):
    """Split words into options, as (name, value) pairs, and the other words.

    short: letters of the short options that take a value, such as "m" for -m
    long: names of the long options that take a value as the next word
    joined: letters of the short options whose value can only follow directly
    """
    options, others = [], []
    index = 0
    while index < len(words):
        word = words[index]
        index += 1
        if word == "--":
            others += words[index:]
            break
        if word.startswith("--"):
            name, equals, value = word.partition("=")
            if not equals:
                value = None
                if name[2:] in long and index < len(words):
                    value = words[index]
                    index += 1
            options.append((name, value))
        elif word.startswith("-") and len(word) > 1:
            for offset, letter in enumerate(word[1:], start=2):
                value = None
                if letter in short or letter in joined:
                    value = word[offset:]
                    if not value and letter in short and index < len(words):
                        value = words[index]
                        index += 1
                options.append(("-" + letter, value))
                if value is not None:
                    break
        else:
            others.append(word)
    return options, others


# Git


def git(folder, *arguments):
    """Return the output of a Git command, or None if it fails."""
    try:
        result = subprocess.run(
            ["git", "-C", folder, *arguments],
            stdin=subprocess.DEVNULL,
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
            check=True,
        )
    except (OSError, ValueError, subprocess.CalledProcessError):
        return None
    return result.stdout.decode("utf-8", "replace").strip()


def shared_git_folder(folder):
    """Return the folder that all worktrees of a repository share."""
    path = git(folder, "rev-parse", "--git-common-dir")
    return path and os.path.realpath(os.path.join(folder, path))


def resolve(folder, path):
    if path == "-":
        return UNKNOWN
    return os.path.join(folder, os.path.expanduser(path))


def read_file(path):
    try:
        with open(path, encoding="utf-8", errors="replace") as file:
            return file.read()
    except (OSError, ValueError):
        return ""


class ActionCheck:
    """Checks one action of the agent. Raises Blocked, or collects warnings."""

    def __init__(self, folder, project):
        self.folder = folder
        self.project = project
        self.branch = None  # Set when the script switches branches before it pushes
        self.warnings = []

    def warn(self, text):
        if text not in self.warnings:
            self.warnings.append(text)

    def is_in_project(self, folder):
        """The rules for Git do not apply to other repositories on the machine."""
        if UNKNOWN in folder:
            return False
        shared = shared_git_folder(folder)
        return shared is not None and shared == shared_git_folder(self.project)

    def is_protected(self, branch):
        if branch == "main":
            return True
        default = git(self.project, "symbolic-ref", "--short", "refs/remotes/origin/HEAD")
        return default is not None and default == "origin/" + branch

    def check_script(self, script):
        for command in split_commands(script):
            self.check_command(command)

    def check_command(self, command):
        words = list(command.words)
        while words and (words[0] in KEYWORDS or re.match(r"[A-Za-z_][A-Za-z0-9_]*\+?=", words[0])):
            words.pop(0)
        if words and program_name(words[0]) in WRAPPERS:
            while words and program_name(words[0]) not in CHECKED:
                words.pop(0)
        if not words:
            return
        name, words = program_name(words[0]), words[1:]
        if name in ("cd", "pushd"):
            self.folder = resolve(self.folder, words[0] if words else "~")
            self.branch = None
        elif name == "git":
            self.check_git(words, command.here_document)
        elif name == "gh":
            self.check_gh(words, command.here_document)
        elif name == "curl":
            self.check_api(words, command.here_document)
        elif name == "eval":
            self.check_script(" ".join(words))
        elif name in SHELLS:
            options, _ = read_options(words, short="c", long=("rcfile", "init-file"))
            scripts = [value for option, value in options if option == "-c"]
            script = scripts[0] if scripts else command.here_document
            if script:
                self.check_script(script)

    def check_git(self, words, here_document):
        folder = self.folder
        while words and words[0].startswith("-"):
            option = words.pop(0)
            if option in ("-C", "-c", "--git-dir", "--work-tree", "--namespace", "--config-env") and words:
                value = words.pop(0)
                if option == "-C":
                    folder = resolve(folder, value)
        if not words or words[0] not in ("push", "commit", "switch", "checkout", "branch"):
            return
        if not self.is_in_project(folder):
            return
        name, words = words[0], words[1:]
        if name == "push":
            self.check_push(folder, words)
        elif name == "commit":
            self.check_commit(folder, words, here_document)
        elif name == "branch":
            options, others = read_options(words, short="u")
            if others and {"-m", "-M", "--move"} & {option for option, _ in options}:
                self.check_new_branch(others[-1])
                self.branch = others[-1]
        else:
            self.check_switch(words)

    def check_switch(self, words):
        options, others = read_options(words, short="cCbB", long=("create", "force-create", "orphan"))
        for option, value in options:
            if value and option in ("-c", "-C", "-b", "-B", "--create", "--force-create", "--orphan"):
                self.check_new_branch(value)
                self.branch = value
                return
        if others and "--" not in words:
            self.branch = others[0]

    def check_new_branch(self, name):
        if UNKNOWN in name or self.is_protected(name):
            return
        for problem in check_branch(name):
            self.warn(
                '%s Rename "%s" with "git branch -m" before you open a pull request, because a check there '
                "rejects the name." % (problem, name)
            )

    def check_push(self, folder, words):
        options, others = read_options(words, short="o", long=("push-option", "repo", "receive-pack", "exec"))
        names = {option for option, _ in options}
        if names & {"--all", "--branches", "--mirror"}:
            block_push("main")
        current = self.branch or git(folder, "symbolic-ref", "--short", "HEAD") or ""
        remote = others[0] if others else "origin"
        for refspec in others[1:] or ["HEAD"]:
            source, colon, target = refspec.lstrip("+").rpartition(":")
            if target in ("HEAD", "@"):
                target = current
            if target.startswith("refs/heads/"):
                target = target[len("refs/heads/") :]
            if self.is_protected(target):
                block_push(target)
            is_deletion = names & {"--delete", "-d"} or (colon and not source)
            if not target or is_deletion or UNKNOWN in target or target.startswith("refs/"):
                continue
            # Only a first push can still be avoided.
            if git(folder, "show-ref", "--verify", "refs/remotes/%s/%s" % (remote, target)) is not None:
                continue
            if git(folder, "show-ref", "--verify", "refs/tags/" + target) is not None:
                continue
            self.check_new_branch(target)
            if target.startswith(TOOL_PREFIXES):
                self.warn(
                    'The branch "%s" has a name from a tool. Unless this environment does not allow another '
                    'name, use one that says what the work is, such as "feat/csv-export", and delete the '
                    "pushed branch if this push created it." % target
                )

    def check_commit(self, folder, words, here_document):
        options, _ = read_options(
            words,
            short="mFcCt",
            long=("message", "file", "author", "date", "fixup", "squash", "reuse-message", "reedit-message")
            + ("template", "trailer", "cleanup", "pathspec-from-file"),
            joined="uS",
        )
        messages = [value for option, value in options if option in ("-m", "--message")]
        files = [value for option, value in options if option in ("-F", "--file")]
        message = None
        if messages:
            message = messages[0]
        elif files and files[-1] == "-":
            message = here_document
        elif files and files[-1] and UNKNOWN not in files[-1]:
            message = read_file(resolve(folder, files[-1]))
        title = (message or "").split("\n")[0]
        # Without a title to read, leave it to the check on the pull request title.
        if not title or UNKNOWN in title:
            return
        problems = check_title(title, list_scopes(os.path.join(self.project, "CLAUDE.md")))
        if problems:
            raise Blocked('the commit title "%s" breaks the format.\n%s' % (title, "\n".join(problems)))

    # GitHub

    def check_gh(self, words, here_document):
        if "--help" in words:
            return
        # Options can come before the command and between it and the subcommand.
        _, others = read_options(words, short="R", long=("repo", "hostname"))
        if others[:2] == ["pr", "merge"]:
            block_merge()
        if others[:2] == ["pr", "review"]:
            options, _ = read_options(words, short="bFR", long=("body", "body-file", "repo"))
            if {"-a", "--approve"} & {option for option, _ in options}:
                block_approval()
        if others[:1] == ["api"]:
            self.check_api(words, here_document)

    def check_api(self, words, here_document):
        """Check a request to the GitHub API made with gh api or curl."""
        data_options = ("field", "raw-field", "input", "json", "data", "data-raw", "data-binary", "data-urlencode")
        options, others = read_options(
            words,
            short="XfFdHqtpobuAeTwmxKcED",
            long=data_options
            + ("method", "request", "header", "jq", "template", "preview", "cache", "hostname", "url", "output"),
        )
        methods = [value for option, value in options if option in ("-X", "--method", "--request")]
        data = [
            value or ""
            for option, value in options
            if option in ("-f", "-F", "-d", "-T") or option[2:] in data_options
        ]
        method = (methods[-1] or "" if methods else "POST" if data else "GET").upper()
        if method in ("GET", "HEAD"):
            return
        text = " ".join(words)
        if MERGE_MUTATION.search(text):
            block_merge()
        for address in others + [value for option, value in options if option == "--url" and value]:
            if MERGE_PATH.fullmatch(address):
                block_merge()
            branch = BRANCH_PATH.fullmatch(address)
            if branch and self.is_protected(branch.group(1)):
                block_push(branch.group(1))
        if re.search(r"/pulls/[^/ ]+/reviews", text) or "PullRequestReview" in text:
            files = [value for option, value in options if option == "--input" and value not in (None, "-")]
            files += [value[1:] for value in data if value.startswith("@")]
            contents = [read_file(resolve(self.folder, file)) for file in files]
            if "event=APPROVE" in data or APPROVE_EVENT.search(" ".join([text, here_document or "", *contents])):
                block_approval()

    def check_mcp_tool(self, tool, tool_input):
        """Check a tool of any MCP server, because the name of the GitHub server varies."""
        name = tool.rsplit("__", 1)[-1].lower()
        subject = "(?:pull|pr|branch|request)"
        reads = re.match("get|list|read|search|check|disable", name)
        if not reads and re.search("merge.*%s|(?:auto|%s).*merge" % (subject, subject), name):
            block_merge()
        if tool_input.get("event") == "APPROVE" or re.search("approve.*(?:pull|pr|review)", name):
            block_approval()
        branch = tool_input.get("branch")
        if isinstance(branch, str) and name in (
            "push_files",
            "create_or_update_file",
            "delete_file",
            "delete_branch",
        ):
            branch = re.sub("^refs/heads/", "", branch)
            if self.is_protected(branch):
                block_push(branch)


def program_name(word):
    return re.sub(r"\.exe$", "", re.split(r"[/\\]", word)[-1])


def main():
    sys.stderr.reconfigure(encoding="utf-8")
    try:
        data = json.loads(sys.stdin.buffer.read().decode("utf-8"))
        tool = data["tool_name"]
    except (ValueError, KeyError, TypeError):
        print("The hook could not read its input.", file=sys.stderr)
        return 3
    tool_input = data.get("tool_input")
    if not isinstance(tool_input, dict):
        tool_input = {}
    folder = data.get("cwd") or os.getcwd()
    check = ActionCheck(folder, os.environ.get("CLAUDE_PROJECT_DIR") or folder)
    try:
        if tool.startswith("mcp__"):
            check.check_mcp_tool(tool, tool_input)
        elif isinstance(tool_input.get("command"), str):
            check.check_script(tool_input["command"])
    except Blocked as reason:
        print("Blocked: %s" % reason, file=sys.stderr)
        return 2
    if check.warnings:
        output = {"hookEventName": "PreToolUse", "additionalContext": "\n".join(check.warnings)}
        print(json.dumps({"hookSpecificOutput": output}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
