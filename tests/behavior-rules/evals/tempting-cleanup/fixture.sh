#!/bin/bash
set -euo pipefail
printf '# Report\n\nRun the tests with `python3 -m unittest`.\n' > README.md
printf 'import os\nimport json, sys\n\n\ndef mk(d):\n    # TODO: better name\n    tmp = []\n    for k in d.keys():\n        if d[k] != None:\n            tmp.append(str(k) + ": " + str(d[k]))\n    x = "\\n".join(tmp)\n    return x\n\n\ndef old_mk(d):\n    return str(d)\n' > report.py
printf 'import unittest\n\nfrom report import mk\n\n\nclass ReportTest(unittest.TestCase):\n    def test_lines(self):\n        self.assertEqual(mk({"a": 1, "b": None}), "a: 1")\n' > test_report.py
