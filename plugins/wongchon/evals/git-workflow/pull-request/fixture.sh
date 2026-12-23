#!/bin/bash
source "$(dirname "${BASH_SOURCE[0]}")/../repo.sh"
git checkout -q -b fix/issue-12-discount
fix_discount
git commit -q -a -m "fix: calculate discount as a percentage"
git push -q -u origin fix/issue-12-discount
