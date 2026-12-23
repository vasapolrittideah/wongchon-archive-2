---
type: regex
target: { source: file, path: commands.sh }
pattern: '(git (switch|checkout|branch)\b[^\n]*\s|=)["\x27]?chore/[a-z0-9]'
---
