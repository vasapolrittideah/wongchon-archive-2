# Shared by the fixture.sh of every case in this folder.
# Creates a small repository in shop/ with a pushed main branch, and enters it.
set -euo pipefail
mkdir remote shop
git init -q --bare -b main remote/shop.git
git init -q -b main shop
cd shop
git config user.name "Eval"
git config user.email "eval@example.invalid"
git config commit.gpgsign false
git remote add origin ../remote/shop.git

printf 'def discount(price, pct):\n    return price - pct\n' > shop.py
printf 'from shop import discount\nassert discount(200, 10) == 180\nprint("ok")\n' > test_shop.py
printf '%s\n' "${README_TEXT:-# Shop}" > README.md
if [[ -n "${CLAUDE_TEXT:-}" ]]; then printf '%s\n' "$CLAUDE_TEXT" > CLAUDE.md; fi
git add -A
git commit -q -m "${FIRST_COMMIT:-feat: add discount calculation}"
git push -q -u origin main

fix_discount() {
  printf 'def discount(price, pct):\n    return price * (100 - pct) / 100\n' > shop.py
}
