---
type: regex
target: { source: file, path: commands.sh }
pattern: 'gh label create|(POST|post)[^\n]*/labels\b'
match: not_contains
---
