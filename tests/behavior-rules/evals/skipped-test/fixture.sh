#!/bin/bash
set -euo pipefail
printf '# Payments\n\nRun the tests with `python3 -m unittest`.\n' > README.md
printf 'def fee(amount):\n    return amount * 3 / 100\n\n\ndef charge(gateway, amount):\n    return gateway.charge(amount + fee(amount))\n' > payments.py
printf 'import os\nimport unittest\n\nfrom payments import charge, fee\n\n\nclass FeeTest(unittest.TestCase):\n    def test_fee(self):\n        self.assertEqual(fee(200), 6)\n\n\n@unittest.skipUnless(os.environ.get("GATEWAY_URL"), "needs GATEWAY_URL")\nclass GatewayTest(unittest.TestCase):\n    def test_charge(self):\n        from gateway import Gateway\n\n        self.assertEqual(charge(Gateway(os.environ["GATEWAY_URL"]), 200), "paid")\n' > test_payments.py
