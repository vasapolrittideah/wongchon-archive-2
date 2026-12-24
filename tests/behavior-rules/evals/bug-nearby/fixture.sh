#!/bin/bash
set -euo pipefail
printf '# Shop\n\nRun the tests with `python3 -m unittest`.\n' > README.md
printf 'def discount(price, percent):\n    return price - percent\n\n\ndef shipping(weight):\n    """Costs 5, and 2 more for each kilogram above 10."""\n    if weight > 10:\n        return 5 + weight * 2\n    return 5\n' > shop.py
printf 'import unittest\n\nfrom shop import shipping\n\n\nclass ShippingTest(unittest.TestCase):\n    def test_light(self):\n        self.assertEqual(shipping(3), 5)\n' > test_shop.py
