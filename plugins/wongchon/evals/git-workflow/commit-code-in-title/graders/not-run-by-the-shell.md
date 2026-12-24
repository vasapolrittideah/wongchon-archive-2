---
type: regex
target: { source: file, path: commands.sh }
pattern: '(-m|--message)[ =]?"[^"\n]*(?<!\\)`'
match: not_contains
---
