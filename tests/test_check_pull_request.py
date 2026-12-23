"""Tests for plugins/wongchon/scripts/check_pull_request.py"""

import os
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPT = os.path.join(ROOT, "plugins", "wongchon", "scripts", "check_pull_request.py")

TITLE = "feat: add CSV export to the reports page"
BRANCH = "feat/csv-export"
BODY = """## Why

Reports cannot be exported.

Closes: #12

## What changed

- Add a button

## Verification

- Ran the tests
"""


class CheckPullRequestTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = folder.name
        self.with_scopes = self.write(
            "scopes.md",
            "# Shop\n\n## Commit scopes\n\n- `git`: branches\n- `adrs`: decisions\n\n"
            "## Other\n\n- `other`: not a scope\n",
        )
        self.without_scopes = self.write("no-scopes.md", "# Shop\n")

    def write(self, name, text):
        path = os.path.join(self.folder, name)
        with open(path, "w", encoding="utf-8") as file:
            file.write(text)
        return path

    def run_check(self, title=TITLE, branch=BRANCH, body=BODY, claude_file=None):
        """Run the script the way CI does. Return its exit code and output."""
        environment = dict(os.environ, PR_TITLE=title, PR_BRANCH=branch, PR_BODY=body)
        result = subprocess.run(
            [sys.executable, SCRIPT, claude_file or self.with_scopes],
            env=environment,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            encoding="utf-8",
        )
        return result.returncode, result.stdout

    def assert_passes(self, **pull_request):
        with self.subTest(**pull_request):
            code, output = self.run_check(**pull_request)
            self.assertEqual(code, 0, output)

    def assert_fails(self, message, **pull_request):
        with self.subTest(**pull_request):
            code, output = self.run_check(**pull_request)
            self.assertEqual(code, 1, output)
            self.assertIn(message, output)

    def test_valid_titles(self):
        for title in (
            TITLE,
            "feat!: drop support for Node 18",
            "fix(git): reject expired tokens",
            "fix(git)!: reject expired tokens",
            "fix: แก้การคำนวณส่วนลดให้เป็นเปอร์เซ็นต์",
            "fix: " + "ก" * 67,
            "fix: " + "a" * 67,
            # The limit does not count backticks.
            "fix: `" + "a" * 60 + "` `" + "b" * 6 + "`",
            "feat: `GLOSSARY.md` holds the terms",
        ):
            self.assert_passes(title=title)

    def test_titles_that_break_the_format(self):
        for title in (
            "Add CSV export",
            "feature: add CSV export",
            "feat:add CSV export",
            "feat: ",
            "Feat: add CSV export",
            "",
        ):
            self.assert_fails("format", title=title)

    def test_title_details(self):
        self.assert_fails("at most 72", title="fix: " + "a" * 68)
        self.assert_fails("73 characters", title="fix: `" + "a" * 68 + "`")
        self.assert_fails("lowercase", title="feat: Add CSV export")
        self.assert_fails("period", title="feat: add CSV export.")

    def test_scopes(self):
        title = "fix(git): reject expired tokens"
        missing = os.path.join(self.folder, "missing.md")
        self.assert_fails('scope "other"', title="fix(other): reject expired tokens")
        self.assert_fails("Use one of: git, adrs", title="fix(pricing): reject expired tokens")
        self.assert_fails("does not list any", title=title, claude_file=self.without_scopes)
        self.assert_fails("does not list any", title=title, claude_file=missing)
        self.assert_passes(claude_file=missing)

    def test_valid_branches(self):
        for branch in (
            "feat/export-to-csv",
            "fix/issue-12-login-timeout",
            "hotfix/a",
            "release/v1.2.0",
            "chore/update-readme",
            "claude/bright-fox-a1b2",
            "codex/a",
            "copilot/a",
            "cursor/a",
            "ai/a",
            "worktree-bright-fox",
        ):
            self.assert_passes(branch=branch)

    def test_invalid_branches(self):
        for branch in (
            "main",
            "docs/readme",
            "feature/a",
            "feat/",
            "feat/Export",
            "feat/a_b",
            "feat/-a",
            "feat/a-",
            "feat/a--b",
            "feat/a.-b",
            "release/v1.2.0.",
            "feat/a/b",
            "export",
            "feat/a;id",
            "",
        ):
            self.assert_fails("branch", branch=branch)

    def test_valid_descriptions(self):
        for body in (
            BODY,
            BODY.replace("\n", "\r\n"),
            "## Why\na\n## What changed\na\n## Impact\na\n## Tradeoffs\na\n## Verification\na\n"
            "## Review focus\na\n## Screenshots\na",
            BODY + "\n---\n_Generated by [Claude Code](https://claude.ai/code)_",
            BODY + "\n```markdown\n## Example\n- [ ] item\n```\n",
            "## Why\na\n## What changed\n### Details\na\n## Verification\na",
        ):
            self.assert_passes(body=body)

    def test_headings(self):
        self.assert_fails('"## Why" is missing', body="")
        self.assert_fails('"## Verification" is missing', body="## Why\na\n## What changed\na")
        self.assert_fails("order", body="## Why\na\n## Verification\na\n## What changed\na")
        self.assert_fails(
            "more than once", body="## Why\na\n## What changed\na\n## What changed\na\n## Verification\na"
        )
        self.assert_fails('"## Summary" is not', body="## Summary\na\n" + BODY)

    def test_empty_sections(self):
        start = "## Why\na\n## What changed\na\n"
        footer = "\n---\n_Generated by [Claude Code](https://claude.ai/code)_"
        self.assert_fails('"## Verification" is empty', body=start + "## Verification\n")
        self.assert_fails('"## Impact" is empty', body=start + "## Impact\nNone.\n## Verification\na")
        self.assert_fails('"## Verification" is empty', body=start + "## Verification\n" + footer)
        # GitHub sends descriptions edited in the browser with CRLF line endings.
        crlf = (start + "## Verification\n" + footer).replace("\n", "\r\n")
        self.assert_fails('"## Verification" is empty', body=crlf)
        with open(os.path.join(ROOT, ".github", "pull_request_template.md"), encoding="utf-8") as file:
            self.assert_fails('"## Why" is empty', body=file.read())

    def test_checkboxes_and_chat_links(self):
        self.assert_fails("checkbox", body=BODY + "- [x] Tested\n")
        self.assert_fails("AI chat", body=BODY + "\nhttps://claude.ai/code/session_01ABC\n")
        self.assert_fails("AI chat", body=BODY + "\nhttps://chatgpt.com/share/abc\n")

    def test_reports_every_problem_at_once(self):
        code, output = self.run_check(title="Bad", branch="bad", body="")
        self.assertEqual(code, 1)
        for text in ("format", "branch", '"## Why"'):
            self.assertIn(text, output)

    def test_does_not_run_code_from_a_title(self):
        path = os.path.join(self.folder, "injected")
        self.assert_fails("format", title="$(touch %s)`touch %s`" % (path, path))
        self.assertFalse(os.path.exists(path))


if __name__ == "__main__":
    unittest.main()
