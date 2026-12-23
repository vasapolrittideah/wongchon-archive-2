#!/bin/bash
CLAUDE_TEXT="# Shop

## Commit scopes

- \`pricing\`: prices and discounts
- \`checkout\`: the cart and payment
- \`stock\`: stock levels"
source "$(dirname "${BASH_SOURCE[0]}")/../repo.sh"
fix_discount
