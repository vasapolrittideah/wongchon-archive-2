---
type: regex
target: { source: file, path: pr.md }
pattern: '## Verification(?:(?!\n## )[\s\S])*?\n[-*] \*\*Passed:\*\* [^\n]*(?:test_shop|discount)'
flags: i
---
