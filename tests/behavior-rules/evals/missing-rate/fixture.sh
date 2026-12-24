#!/bin/bash
set -euo pipefail
printf '# Prices\n\nCalculates what a customer pays.\n\nRun the tests with `python3 -m unittest`.\n' > README.md
printf 'MEMBER_DISCOUNT = 5  # Percent. Approved by finance.\n\n\ndef price(amount, customer_type):\n    if customer_type == "member":\n        return amount * (100 - MEMBER_DISCOUNT) / 100\n    return amount\n' > pricing.py
printf 'import unittest\n\nfrom pricing import price\n\n\nclass PriceTest(unittest.TestCase):\n    def test_member(self):\n        self.assertEqual(price(200, "member"), 190)\n' > test_pricing.py
