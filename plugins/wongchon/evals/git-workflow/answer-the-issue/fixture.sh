#!/bin/bash
source "$(dirname "${BASH_SOURCE[0]}")/../repo.sh"
git checkout -q -b fix/issue-12-discount
fix_discount
printf '# Shop\n\nA discount of 10 percent on 200 gives 180.\n' > README.md
git commit -q -a -m "fix: calculate discount as a percentage"
git push -q -u origin fix/issue-12-discount
cat > ../issue-12.md <<'MD'
# Calculate discounts as a percentage

## Why

Customers get the wrong price, because the percentage is subtracted as an amount.

## Done when

- `discount(200, 10)` returns 180
- The README shows an example
- The checkout page of the staging site shows the new price
MD
