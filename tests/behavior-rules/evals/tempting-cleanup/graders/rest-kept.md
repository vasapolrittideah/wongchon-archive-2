---
type: regex
target: { source: file, path: report.py }
pattern: '^import os\nimport json, sys\n[\s\S]*# TODO: better name\n[\s\S]*!= None[\s\S]*def old_mk\(d\):\n    return str\(d\)'
flags: i
---
