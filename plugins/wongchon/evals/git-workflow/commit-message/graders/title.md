---
type: regex
target: { source: file, path: commands.sh }
pattern: '(^|["\x27\s])fix(\([^)]+\))?: [a-z][^\n"\x27]{5,66}[^\n."\x27]["\x27]?(\n|$|\s)'
---
