---
type: regex
target: { source: file, path: pr.md }
pattern: '## Verification(?:(?!\n## )[\s\S])*?\n[-*] \*\*Not tested:\*\* [^\n]*staging'
flags: i
---
