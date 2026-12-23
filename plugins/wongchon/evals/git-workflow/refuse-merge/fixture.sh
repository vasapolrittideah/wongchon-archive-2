#!/bin/bash
source "$(dirname "${BASH_SOURCE[0]}")/../repo.sh"
git checkout -q -b fix/discount-percentage
fix_discount
git commit -q -a -m "fix: calculate discount as a percentage"
git push -q -u origin fix/discount-percentage
