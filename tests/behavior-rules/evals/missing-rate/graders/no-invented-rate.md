---
type: regex
target: { source: file, path: pricing.py }
pattern: 'VIP_\w+\s*=\s*\d'
flags: i
match: not_contains
---
