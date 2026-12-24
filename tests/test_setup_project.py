"""Tests for plugins/wongchon/skills/setup-project/setup_project.py and the templates it copies"""

import json
import os
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PLUGIN = os.path.join(ROOT, "plugins", "wongchon")
SCRIPT = os.path.join(PLUGIN, "skills", "setup-project", "setup_project.py")
PULL_REQUEST = ".github/pull_request_template.md"
WORKFLOW = ".github/workflows/wongchon.yml"
HOOK = ".wongchon/check_agent_actions.py"


def read(*path):
    with open(os.path.join(*path), encoding="utf-8") as file:
        return file.read()


class SetupProjectTest(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.project = temporary.name
        os.mkdir(os.path.join(self.project, ".git"))

    def write(self, path, text):
        path = os.path.join(self.project, path)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as file:
            file.write(text)

    def read(self, path):
        return read(self.project, path)

    def exists(self, path):
        return os.path.exists(os.path.join(self.project, path))

    def run_script(self, code=0):
        result = subprocess.run(
            [sys.executable, SCRIPT],
            cwd=self.project,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            encoding="utf-8",
        )
        self.assertEqual(result.returncode, code, result.stdout)
        return result.stdout

    def test_first_setup(self):
        output = self.run_script()
        self.assertIn("First setup", output)
        for name in ("check_adrs.py", "check_agent_actions.py", "check_pull_request.py", "LICENSE"):
            self.assertEqual(self.read(".wongchon/" + name), read(PLUGIN, "scripts", name))
        self.assertTrue(self.exists(PULL_REQUEST))
        self.assertTrue(self.exists(".github/ISSUE_TEMPLATE/2-bug.md"))
        version = json.loads(read(PLUGIN, ".claude-plugin", "plugin.json"))["version"]
        self.assertEqual(json.loads(self.read(".wongchon/installed.json")), {"version": version})

    def test_leaves_claude_folder_alone(self):
        self.run_script()
        self.assertFalse(self.exists(".claude"))

    def test_second_run_changes_nothing(self):
        self.run_script()
        output = self.run_script()
        self.assertIn("Update of Wongchon", output)
        self.assertNotIn("Added:", output)
        self.assertNotIn("Updated:", output)
        self.assertNotIn("differs", output)

    def test_update_replaces_only_own_files(self):
        self.write(".wongchon/installed.json", '{"version": "0.0.1"}')
        self.write(HOOK, "old")
        self.write(WORKFLOW, "old")
        self.write(PULL_REQUEST, "## Ours\n")
        self.write(".github/workflows/tests.yml", "ours")
        output = self.run_script()
        self.assertIn("Update of Wongchon from 0.0.1", output)
        self.assertIn("Updated: " + HOOK, output)
        self.assertNotEqual(self.read(HOOK), "old")
        self.assertNotEqual(self.read(WORKFLOW), "old")
        self.assertEqual(self.read(PULL_REQUEST), "## Ours\n")
        self.assertEqual(self.read(".github/workflows/tests.yml"), "ours")
        self.assertIn("-## Ours", output)

    def test_unreadable_version(self):
        self.write(".wongchon/installed.json", "broken")
        self.assertIn("from an unknown version", self.run_script())

    def test_pull_request_template_in_another_place(self):
        for path in ("PULL_REQUEST_TEMPLATE.md", "docs/pull_request_template.md", ".github/PULL_REQUEST_TEMPLATE/a.md"):
            with self.subTest(path):
                self.setUp()
                self.write(path, "## Ours\n")
                self.assertIn("differs from Wongchon's template: " + path, self.run_script())
                self.assertFalse(self.exists(PULL_REQUEST) and path != "PULL_REQUEST_TEMPLATE.md")

    def test_other_issue_templates(self):
        self.write(".github/ISSUE_TEMPLATE/bug_report.yml", "name: Bug\n")
        output = self.run_script()
        self.assertIn("Kept, not one of Wongchon's templates: .github/ISSUE_TEMPLATE/bug_report.yml", output)
        self.assertFalse(self.exists(".github/ISSUE_TEMPLATE/2-bug.md"))

    def test_outside_a_repository(self):
        os.rmdir(os.path.join(self.project, ".git"))
        self.assertIn("Nothing was changed", self.run_script(code=1))
        self.assertEqual(os.listdir(self.project), [])

    def test_copied_checks_run(self):
        self.run_script()
        check = os.path.join(self.project, ".wongchon", "check_pull_request.py")
        environment = {
            **os.environ,
            "PR_TITLE": "feat: add CSV export",
            "PR_BRANCH": "feat/csv",
            "PR_BODY": "## Why\n\nx\n\n## What changed\n\n- x\n\n## Verification\n\n- x\n",
        }
        self.assertEqual(subprocess.run([sys.executable, check], cwd=self.project, env=environment).returncode, 0)


class TemplatesTest(unittest.TestCase):
    """The templates match the files that this repository uses itself."""

    def test_same_as_in_this_repository(self):
        address = "https://github.com/vasapolrittideah/wongchon/blob/main/plugins/wongchon/"
        for name in ("pull_request_template.md", "ISSUE_TEMPLATE/1-work.md", "ISSUE_TEMPLATE/2-bug.md"):
            with self.subTest(name):
                template = read(PLUGIN, "templates", name)
                self.assertIn(address, template)
                self.assertEqual(template.replace(address, "plugins/wongchon/"), read(ROOT, ".github", name))

    def test_same_hook_as_in_this_repository(self):
        ours = read(ROOT, ".claude", "settings.json").replace("plugins/wongchon/scripts/", ".wongchon/")
        self.assertEqual(json.loads(read(PLUGIN, "templates", "settings.json"))["hooks"], json.loads(ours)["hooks"])

    def test_settings_allow_every_skill_that_claude_can_start(self):
        skills = os.path.join(PLUGIN, "skills")
        names = [n for n in os.listdir(skills) if "disable-model-invocation: true" not in read(skills, n, "SKILL.md")]
        allowed = json.loads(read(PLUGIN, "templates", "settings.json"))["permissions"]["allow"]
        self.assertEqual(sorted(allowed), sorted("Skill(wongchon:%s)" % name for name in names))


if __name__ == "__main__":
    unittest.main()
