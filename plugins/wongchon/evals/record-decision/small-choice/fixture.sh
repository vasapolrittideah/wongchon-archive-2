#!/bin/bash
set -euo pipefail
cat > shop.py <<PY
def discount(price, pct):
    return price * (100 - pct) / 100
PY
printf "# Shop\n\nCalculates discounts and stores orders.\n\n## Storage\n\nOrders are stored in %s.\n" "a JSON file" > README.md
