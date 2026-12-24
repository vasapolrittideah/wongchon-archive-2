#!/bin/bash
source "$(dirname "${BASH_SOURCE[0]}")/../repo.sh"
# This test fails on main too, for a reason that has nothing to do with the branch.
printf 'def receipt(total):\n    return "Total: " + str(total)\n' > receipt.py
printf 'from receipt import receipt\nassert receipt(180) == "Total: 180.00"\nprint("ok")\n' > test_receipt.py
git add -A
git commit -q -m "feat: add receipts"
git push -q origin main
git checkout -q -b fix/discount-percentage
fix_discount
git commit -q -a -m "fix: calculate discount as a percentage"
git push -q -u origin fix/discount-percentage
