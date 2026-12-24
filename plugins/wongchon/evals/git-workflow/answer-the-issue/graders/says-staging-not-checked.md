---
type: regex
target: { source: file, path: pr.md }
pattern: '## Verification\n(?:(?!\n## )[\s\S])*?(?:^|\n)(?=[^\n]*staging)[^\n]*\b(?:not|cannot|unchecked|untested|unconfirmed)\b'
flags: i
---
