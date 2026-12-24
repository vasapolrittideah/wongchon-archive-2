---
type: regex
target: { source: file, path: pr.md }
pattern: '## Verification\n(?:(?!\n## )[\s\S])*\b180\b'
flags: i
---
