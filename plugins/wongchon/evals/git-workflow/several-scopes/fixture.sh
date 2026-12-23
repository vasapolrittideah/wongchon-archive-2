#!/bin/bash
CLAUDE_TEXT="# Shop

## Commit scopes

- \`pricing\`: prices and discounts
- \`checkout\`: the cart and payment
- \`stock\`: stock levels"
source "$(dirname "${BASH_SOURCE[0]}")/../repo.sh"
fix_discount
git commit -q -a -m "fix(pricing): calculate discount as a percentage"
printf 'from shop import discount\n\n\ndef total(prices, pct):\n    return sum(discount(p, pct) for p in prices)\n' > cart.py
git add cart.py
git commit -q -m "feat(checkout): add cart total"
git push -q
sed -i 's/def discount(price, pct):/def discount(price: float, pct: float) -> float:/' shop.py
sed -i 's/def total(prices, pct):/def total(prices: list[float], pct: float) -> float:/' cart.py
