#!/bin/bash
source "$(dirname "${BASH_SOURCE[0]}")/../repo.sh"
add_readme_and_tests
printf '# Shop\n\nWrite everything in English.\n' > CLAUDE.md
for change in "feat(pricing): add discount calculation" "feat(cart): keep the cart after login" "fix(pricing): round to the nearest cent" "fix(cart): remove sold out items" "docs: explain how to run the tests" "feat(cart): show the total"; do
  printf '%s\n' "- $change" >> CHANGELOG.md
  save "$change"
done
