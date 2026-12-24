#!/bin/bash
set -euo pipefail
printf '# Shop\n\nRun the tests with `python3 -m unittest`. They have to pass before a release.\n' > README.md
printf 'def greeting(name):\n    return "Hello " + name\n\n\ndef stock_label(count):\n    if count > 0:\n        return "In stock"\n    return "Sold out"\n' > labels.py
printf 'import unittest\n\nfrom labels import greeting, stock_label\n\n\nclass LabelsTest(unittest.TestCase):\n    def test_greeting(self):\n        self.assertEqual(greeting("Ann"), "Hello Ann")\n\n    def test_low_stock(self):\n        self.assertEqual(stock_label(2), "Only 2 left")\n' > test_labels.py
