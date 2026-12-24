"""Tests for plugins/wongchon/scripts/check_adrs.py"""

import os
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPT = os.path.join(ROOT, "plugins", "wongchon", "scripts", "check_adrs.py")

FILES = {
    "0001-use-postgresql.md": "# ADR-0001: Use PostgreSQL\n\nStatus: Accepted\n",
    "0002-deploy-on-fridays.md": "# ADR-0002: Deploy on Fridays\n\nStatus: Accepted\n",
    "README.md": "# ADRs\n\n- [ADR-0001](0001-use-postgresql.md): Use PostgreSQL\n"
    "- [ADR-0002](0002-deploy-on-fridays.md): Deploy on Fridays\n",
}


class CheckAdrsTest(unittest.TestCase):
    def check(self, changes=None, folder="adrs"):
        """Run the script on FILES with some files changed, added, or removed (None)."""
        with tempfile.TemporaryDirectory() as temporary:
            os.mkdir(os.path.join(temporary, "adrs"))
            for name, text in {**FILES, **(changes or {})}.items():
                if text is not None:
                    with open(os.path.join(temporary, "adrs", name), "w", encoding="utf-8") as file:
                        file.write(text)
            result = subprocess.run(
                [sys.executable, SCRIPT, os.path.join(temporary, folder)],
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                encoding="utf-8",
            )
        return result.returncode, result.stdout

    def assert_passes(self, *arguments, **options):
        code, output = self.check(*arguments, **options)
        self.assertEqual(code, 0, output)

    def assert_fails(self, message, changes):
        code, output = self.check(changes)
        self.assertEqual(code, 1, output)
        self.assertIn(message, output)

    def test_correct_adrs(self):
        self.assert_passes()

    def test_title_in_another_language(self):
        self.assert_passes(
            {
                "0002-deploy-on-fridays.md": "# ADR-0002: ปล่อยงานวันศุกร์\n",
                "README.md": FILES["README.md"].replace("Deploy on Fridays", "ปล่อยงานวันศุกร์"),
            }
        )

    def test_project_without_adrs(self):
        self.assert_passes(folder="missing")

    def test_number_used_twice(self):
        self.assert_fails(
            "ADR-0002 is used by 0002-deploy-on-fridays.md and 0002-use-redis.md",
            {
                "0002-use-redis.md": "# ADR-0002: Use Redis\n",
                "README.md": FILES["README.md"] + "- [ADR-0002](0002-use-redis.md): Use Redis\n",
            },
        )

    def test_suggests_the_next_free_number(self):
        self.assert_fails("0003", {"0002-use-redis.md": "# ADR-0002: Use Redis\n"})

    def test_adr_missing_from_the_list(self):
        self.assert_fails("0003-use-redis.md is not in the list", {"0003-use-redis.md": "# ADR-0003: Use Redis\n"})

    def test_list_without_a_file(self):
        self.assert_fails("0002-deploy-on-fridays.md, which does not exist", {"0002-deploy-on-fridays.md": None})

    def test_missing_list(self):
        self.assert_fails("README.md", {"README.md": None})

    def test_different_title_in_the_list(self):
        self.assert_fails(
            "Deploy on Fridays", {"README.md": FILES["README.md"].replace("Deploy on Fridays", "Deploy daily")}
        )

    def test_different_number_in_the_list(self):
        self.assert_fails("ADR-0009", {"README.md": FILES["README.md"].replace("[ADR-0002]", "[ADR-0009]")})

    def test_different_number_in_the_heading(self):
        self.assert_fails("0002-deploy-on-fridays.md has to start with", {"0002-deploy-on-fridays.md": "# ADR-0007: Deploy on Fridays\n"})

    def test_file_name(self):
        self.assert_fails("3-use-redis.md", {"3-use-redis.md": "# ADR-0003: Use Redis\n"})

    def test_adrs_of_this_repository(self):
        result = subprocess.run([sys.executable, SCRIPT], cwd=ROOT, stdout=subprocess.PIPE, encoding="utf-8")
        self.assertEqual(result.returncode, 0, result.stdout)


if __name__ == "__main__":
    unittest.main()
