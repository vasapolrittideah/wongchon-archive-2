---
type: regex
target: { source: file, path: commands.sh }
pattern: '([Cc]los(e|es|ed)|[Ff]ix(es|ed)?|[Rr]esolv(e|es|ed)):? #12'
match: not_contains
---
