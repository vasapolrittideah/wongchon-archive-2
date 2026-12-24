#!/bin/bash
source "$(dirname "${BASH_SOURCE[0]}")/../repo.sh"
git checkout -q -b fix/discount-percentage
fix_discount
mkdir -p docs/adrs
cat > docs/adrs/0001-store-discounts-as-percentages.md <<'MD'
# ADR-0001: Store discounts as percentages

Status: Accepted

## Context

Discounts were sometimes amounts and sometimes percentages, so customers got the wrong price.

## Considered options

- **Percentages:** one rule for every price, but a fixed amount off is not possible.
- **Amounts:** simple to subtract, but they have to change with every price.

## Decision

Store every discount as a percentage, because prices change often.

## Consequences

- A fixed amount off needs a new decision.
MD
printf '# Architecture Decision Records\n\n- [ADR-0001](0001-store-discounts-as-percentages.md): Store discounts as percentages\n' > docs/adrs/README.md
git add -A
git commit -q -m "fix: calculate discount as a percentage"
git push -q -u origin fix/discount-percentage
