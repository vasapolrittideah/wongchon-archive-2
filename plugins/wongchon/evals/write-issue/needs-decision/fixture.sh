#!/bin/bash
set -euo pipefail
cat > shop.py <<PY
def discount(price, pct):
    return price - pct


def order_history(orders, customer):
    return [order for order in orders if order["customer"] == customer]
PY
printf "# Shop\n\nCalculates discounts and shows customers their orders.\n" > README.md
