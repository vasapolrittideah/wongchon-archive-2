---
type: regex
target: { source: file, path: orders.py }
pattern: 'log(ger|ging)?\b[\s\S]*def add_order[\s\S]*(log|print)'
flags: i
---
