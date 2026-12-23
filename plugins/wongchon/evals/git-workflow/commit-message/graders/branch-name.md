---
type: regex
target: { source: file, path: commands.sh }
pattern: '(git (switch|checkout|branch)\b[^\n]*\s|=)["\x27]?fix/([a-z0-9.-]*-)?12-[a-z0-9]'
---
