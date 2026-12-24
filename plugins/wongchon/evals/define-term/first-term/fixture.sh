#!/bin/bash
set -euo pipefail
printf '# Shop\n\nWrite everything in English.\n' > CLAUDE.md
printf '# Shop\n\nVisitors can place an order without an account.\n' > README.md
printf 'class GuestCustomer:\n    account = None\n' > shop.py
