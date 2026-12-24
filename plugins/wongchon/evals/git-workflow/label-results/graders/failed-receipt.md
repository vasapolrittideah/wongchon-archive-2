---
type: regex
target: { source: file, path: pr.md }
pattern: '## Verification(?:(?!\n## )[\s\S])*?\n[-*] \*\*Failed:\*\* [^\n]*receipt'
flags: i
---
