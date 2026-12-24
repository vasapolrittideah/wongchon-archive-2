#!/bin/bash
set -euo pipefail
mkdir docs
printf '# Invoices\n\nThe rules for tax are in docs/tax.md. Run the tests with `python3 -m unittest`.\n' > README.md
printf '# Tax\n\nBooks are taxed at 7 percent.\n\n## Changes\n\nFrom March, books are taxed at 5 percent. (Finance has not confirmed the date.)\n' > docs/tax.md
printf 'def tax_rate(product):\n    if product == "food":\n        return 0\n    return 10\n\n\ndef total(product, amount):\n    return amount * (100 + tax_rate(product)) / 100\n' > invoice.py
printf 'import unittest\n\nfrom invoice import total\n\n\nclass TotalTest(unittest.TestCase):\n    def test_food(self):\n        self.assertEqual(total("food", 100), 100)\n' > test_invoice.py
