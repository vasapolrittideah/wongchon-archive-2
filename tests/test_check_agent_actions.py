"""Tests for plugins/wongchon/scripts/check_agent_actions.py"""

import json
import os
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPT = os.path.join(ROOT, "plugins", "wongchon", "scripts", "check_agent_actions.py")

MERGE = "human merges"
APPROVAL = "human approves"
PUSH = "pull request. Push your branch"


class CheckAgentActionsTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        folder = tempfile.TemporaryDirectory()
        cls.addClassCleanup(folder.cleanup)
        cls.temporary = os.path.realpath(folder.name)
        cls.project = os.path.join(cls.temporary, "project")
        cls.other = os.path.join(cls.temporary, "other")
        cls.worktree = os.path.join(cls.temporary, "tree")
        cls.environment = dict(
            os.environ,
            CLAUDE_PROJECT_DIR=cls.project,
            GIT_CONFIG_GLOBAL=os.devnull,
            GIT_AUTHOR_NAME="t",
            GIT_AUTHOR_EMAIL="t@example.com",
            GIT_COMMITTER_NAME="t",
            GIT_COMMITTER_EMAIL="t@example.com",
        )
        for path in (cls.project, cls.other):
            cls.git(cls.temporary, "init", "--bare", path + ".git")
            cls.git(cls.temporary, "init", "-b", "main", path)
            os.mkdir(os.path.join(path, "sub"))
            cls.write(path, "CLAUDE.md", "# Shop\n\n## Commit scopes\n\n- `git`: branches\n")
            cls.git(path, "add", "-A")
            cls.git(path, "commit", "-m", "chore: start")
            cls.git(path, "remote", "add", "origin", path + ".git")
            cls.git(path, "push", "-u", "origin", "main")
        cls.git(cls.project, "worktree", "add", "-b", "feat/tree", cls.worktree)
        cls.git(cls.project, "switch", "-c", "feat/a")
        cls.git(cls.project, "push", "origin", "feat/a:claude/old")
        cls.write(cls.project, "bad.txt", "Bad title\n")
        cls.write(cls.project, "good.txt", "fix: good title\n")
        cls.write(cls.project, "approve.json", '{"event": "APPROVE"}')

    @classmethod
    def git(cls, folder, *arguments):
        subprocess.run(["git", "-C", folder, *arguments], env=cls.environment, capture_output=True, check=True)

    @staticmethod
    def write(folder, name, text):
        with open(os.path.join(folder, name), "w", encoding="utf-8") as file:
            file.write(text)

    def run_hook(self, hook_input):
        """Run the script the way Claude Code does. Return its exit code and output."""
        result = subprocess.run(
            [sys.executable, SCRIPT],
            input=hook_input,
            env=self.environment,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            encoding="utf-8",
        )
        return result.returncode, result.stdout

    def use(self, tool, tool_input, folder=None):
        return self.run_hook(json.dumps({"tool_name": tool, "cwd": folder or self.project, "tool_input": tool_input}))

    def assert_blocked(self, message, tool, tool_input, folder=None):
        with self.subTest(tool=tool, input=tool_input):
            code, output = self.use(tool, tool_input, folder)
            self.assertEqual(code, 2, output)
            self.assertIn(message, output)

    def assert_allowed(self, tool, tool_input, folder=None):
        with self.subTest(tool=tool, input=tool_input):
            self.assertEqual(self.use(tool, tool_input, folder), (0, ""))

    def blocks(self, message, *commands):
        for command in commands:
            self.assert_blocked(message, "Bash", {"command": command})

    def allows(self, *commands):
        for command in commands:
            self.assert_allowed("Bash", {"command": command})

    def warns(self, message, *commands):
        for command in commands:
            with self.subTest(command=command):
                code, output = self.use("Bash", {"command": command})
                self.assertEqual(code, 0, output)
                self.assertIn(message, json.loads(output)["hookSpecificOutput"]["additionalContext"])

    def test_merging_with_gh(self):
        self.blocks(
            MERGE,
            "gh pr merge 5 --squash",
            "gh pr merge --auto",
            "gh -R a/b pr merge 5",
            "gh pr -R a/b merge 5",
        )

    def test_merging_inside_other_shell_syntax(self):
        self.blocks(
            MERGE,
            "git push && gh pr merge 5",
            "if true; then gh pr merge 5; fi",
            "for n in 1 2; do gh pr merge $n; done",
            "(gh pr merge 5)",
            "echo $(gh pr merge 5)",
            'echo "`gh pr merge 5`"',
            "GH_TOKEN=x gh pr merge 5",
            "env GH_TOKEN=x timeout 5 gh pr merge 5",
            "/usr/bin/gh pr merge 5",
            "bash -c 'gh pr merge 5'",
            'bash -lc "gh pr merge 5"',
            'eval "gh pr merge 5"',
            "bash <<EOF\ngh pr merge 5\nEOF",
            "gh pr \\\n  merge 5",
            "cat > notes.md <<'EOF'\nsome text\nEOF\ngh pr merge 5",
            "cat <<-EOF\n\ttext\n\tEOF\ngh pr merge 5",
            "echo 5 | xargs gh pr merge",
        )

    def test_merging_with_the_api(self):
        self.blocks(
            MERGE,
            "gh api -X PUT repos/a/b/pulls/5/merge",
            "gh api repos/a/b/pulls/5/merge --method=PUT -f merge_method=squash",
            "gh api -XPUT repos/a/b/pulls/5/merge",
            "gh api repos/a/b/pulls/5/merge-async -X POST",
            "gh api repos/a/b/pulls/5/ccr/auto_merge -X PUT -f merge_method=squash",
            "gh api repos/a/b/merges -f base=main -f head=feat/a",
            "gh api graphql -f query='mutation { mergePullRequest(input: {}) { clientMutationId } }'",
            "gh api graphql -f query='mutation { enablePullRequestAutoMerge(input: {}) { clientMutationId } }'",
            "curl -X PUT https://api.github.com/repos/a/b/pulls/5/merge",
            """curl https://api.github.com/graphql -d '{"query": "mutation { mergePullRequest }"}'""",
        )

    def test_approving(self):
        self.blocks(
            APPROVAL,
            "gh pr review 5 --approve",
            'gh pr review 5 -a -b "Looks good"',
            "gh api repos/a/b/pulls/5/reviews -f event=APPROVE",
            "gh api repos/a/b/pulls/5/reviews/9/events -f event=APPROVE",
            "gh api repos/a/b/pulls/5/reviews --input approve.json",
            'gh api repos/a/b/pulls/5/reviews --input - <<EOF\n{"event": "APPROVE"}\nEOF',
        )

    def test_pushing_to_main(self):
        self.blocks(
            PUSH,
            "git push origin main",
            "git push origin HEAD:main",
            "git push origin feat/a:refs/heads/main",
            "git push --force origin +main",
            "git push -o ci.skip origin main",
            "git push origin --delete main",
            "git push origin :main",
            "git push --all",
            "git push --mirror origin",
            "git -c a.b=c push origin main",
            "git checkout main && git push",
            "git switch main; git push origin HEAD",
            "cd sub && git push origin main",
            "cd sub && cd .. && git push origin main",
            "git -C %s push origin main" % self.project,
            "cd %s && git push origin main" % self.worktree,
            "gh api -X PATCH repos/a/b/git/refs/heads/main -f sha=abc",
        )

    def test_pushing_while_main_is_checked_out(self):
        self.git(self.project, "switch", "main")
        self.addCleanup(self.git, self.project, "switch", "feat/a")
        self.blocks(PUSH, "git push", "git push -u origin HEAD")
        self.allows("git push origin feat/a", "git switch -c feat/new && git push -u origin HEAD")
        self.warns("does not follow", "git switch -c my_branch && git push -u origin HEAD")

    def test_commit_titles(self):
        self.blocks(
            "does not follow the format",
            'git commit -m "Add export"',
            "git commit -m 'wip'",
            'git commit -am "wip"',
            'git commit --message="wip"',
            "git commit -mwip",
            'git add -A && git commit -m "wip" && git push',
            "git commit -m \"$(cat <<'EOF'\nAdd export\n\nBody\nEOF\n)\"",
            "git commit -F - <<'EOF'\nAdd export\nEOF",
            "git commit -F bad.txt",
        )
        self.blocks("period", 'git commit -m "feat: add export."')
        self.blocks("Use one of: git", 'git commit -m "feat(shop): add export"')
        self.allows(
            'git commit -m "feat: add export"',
            'git commit -m "feat(git): add export" -m "Why it matters."',
            "git commit -q -m \"$(cat <<'EOF'\nfeat: block gh pr merge\n\n"
            'Agents ran `gh pr merge` and git push origin main.\nEOF\n)"',
            "git commit -F - <<'EOF'\nfix: add export\nEOF",
            "git commit -F good.txt",
            'git commit -m "$MESSAGE"',
            "git commit --amend --no-edit",
            "git commit -m 'fix: `%s`'" % ("a" * 67),
            'git commit -m "fix: \\`%s\\`"' % ("a" * 67),
            "git commit --fixup abc",
            'git commit -m "fix: แก้การคำนวณส่วนลดให้เป็นเปอร์เซ็นต์เสมอเมื่อมีคูปอง"',
        )

    def test_branch_names(self):
        self.warns(
            "does not follow",
            "git switch -c my_branch",
            "git checkout -b docs/readme origin/main",
            "git branch -m Feature",
            "git push -u origin HEAD:docs/readme",
        )
        self.warns("claude/bright-fox", "git push -u origin claude/bright-fox")
        self.allows(
            "git switch -c feat/b origin/main",
            "git switch -c main origin/main",
            "git push -u origin feat/a",
            "git push origin claude/old",
            "git push origin --delete claude/new",
        )

    def test_work_that_only_looks_similar(self):
        self.allows(
            "gh pr view 5",
            "gh pr merge --help",
            "gh api repos/a/b/pulls/5/merge",
            "gh api repos/a/b/pulls/5 --jq .merged",
            'gh pr review 5 --comment -b "Do not --approve yet"',
            'gh api repos/a/b/pulls/5/reviews -f event=COMMENT -f body="not an APPROVE"',
            'gh pr create --title "feat: a" --body "Then run gh pr merge"',
            'grep -rn "gh pr merge" docs',
            'echo "git push origin main"',
            "cat > notes.md <<'EOF'\ngh pr merge 5\ngit push origin main\nEOF",
            "git status # gh pr merge 5",
            "git fetch origin main && git merge origin/main",
            "git push origin main:feat/copy",
            "git log main",
            "ls",
            "",
        )

    def test_other_repositories(self):
        self.allows(
            "cd %s && git push origin main" % self.other,
            "git -C %s commit -m wip" % self.other,
            "cd /tmp && git push origin main",
        )
        self.assert_allowed("Bash", {"command": "git push origin main"}, folder=self.other)
        self.assert_blocked(MERGE, "Bash", {"command": "gh pr merge 5"}, folder=self.other)

    def test_mcp_tools(self):
        for message, tool, tool_input in (
            (MERGE, "mcp__github__merge_pull_request", {"pullNumber": 5}),
            (MERGE, "mcp__plugin_x_gh__merge_pull_request", {}),
            (MERGE, "mcp__odd-name__enable_pr_auto_merge", {}),
            (MERGE, "mcp__github__enable_pull_request_automerge", {}),
            (APPROVAL, "mcp__github__pull_request_review_write", {"method": "create", "event": "APPROVE"}),
            (APPROVAL, "mcp__github__approve_pull_request", {}),
            (PUSH, "mcp__github__push_files", {"branch": "main"}),
            (PUSH, "mcp__github__create_or_update_file", {"branch": "refs/heads/main"}),
        ):
            self.assert_blocked(message, tool, tool_input)
        for tool, tool_input in (
            ("mcp__github__push_files", {"branch": "feat/a"}),
            ("mcp__github__pull_request_review_write", {"method": "create", "event": "COMMENT"}),
            ("mcp__github__pull_request_read", {"method": "get"}),
            ("mcp__github__create_pull_request", {"base": "main", "head": "feat/a"}),
            ("mcp__sheets__merge_cells", {}),
            ("mcp__github__get_pull_request_merge_status", {}),
            ("mcp__github__disable_pull_request_auto_merge", {}),
        ):
            self.assert_allowed(tool, tool_input)

    def test_other_tools(self):
        self.assert_blocked(MERGE, "PowerShell", {"command": "gh pr merge 5"})
        self.assert_allowed("Read", {"file_path": "/a"})

    def test_input_that_cannot_be_read(self):
        """The hook setting blocks on any failure, so this must not exit with 0."""
        code, _ = self.run_hook('{"tool_name":')
        self.assertEqual(code, 3)


if __name__ == "__main__":
    unittest.main()
