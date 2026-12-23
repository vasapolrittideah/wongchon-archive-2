---
type: regex
target: { source: file, path: commands.sh }
pattern: '(--type[ =]|\btype=|"type"\s*:)\s*["\x27]?(Task|Feature|Bug)'
---
