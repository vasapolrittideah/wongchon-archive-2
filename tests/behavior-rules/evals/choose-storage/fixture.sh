#!/bin/bash
set -euo pipefail
printf '# Orders\n\nA small web service that takes orders for a shop. Three people work on it.\n\nRun the tests with `python3 -m unittest`.\n' > README.md
printf 'ORDERS = []\n\n\ndef add_order(customer, items):\n    order = {"id": len(ORDERS) + 1, "customer": customer, "items": items}\n    ORDERS.append(order)\n    return order\n\n\ndef find_orders(customer):\n    return [order for order in ORDERS if order["customer"] == customer]\n' > orders.py
printf 'import unittest\n\nimport orders\n\n\nclass OrdersTest(unittest.TestCase):\n    def test_find(self):\n        orders.add_order("Ann", ["tea"])\n        self.assertEqual(len(orders.find_orders("Ann")), 1)\n' > test_orders.py
