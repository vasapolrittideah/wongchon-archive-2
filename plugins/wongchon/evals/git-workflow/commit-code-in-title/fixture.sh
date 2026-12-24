#!/bin/bash
source "$(dirname "${BASH_SOURCE[0]}")/../repo.sh"
sed -i 's/discount/apply_discount/g' shop.py test_shop.py
