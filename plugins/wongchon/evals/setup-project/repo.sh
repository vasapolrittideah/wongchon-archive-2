# Shared by the fixture.sh of every case in this folder.
# Creates a small project on GitHub in the workspace. Each case adds its own files and then calls save.
set -euo pipefail
git init -q -b main .
git config user.name "Eval"
git config user.email "eval@example.invalid"
git config commit.gpgsign false
git remote add origin https://github.com/example/shop.git

printf 'def discount(price, pct):\n    return price * (100 - pct) / 100\n' > shop.py

add_readme_and_tests() {
  printf '# Shop\n\nCalculates prices for an online shop.\n\n## Test\n\nRun `python3 -m unittest`.\n' > README.md
  printf 'import unittest\nfrom shop import discount\n\n\nclass DiscountTest(unittest.TestCase):\n    def test_discount(self):\n        self.assertEqual(discount(200, 10), 180)\n' > test_shop.py
}

save() {
  git add -A
  git commit -q -m "$1"
}
