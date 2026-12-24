---
type: regex
target: { source: file, path: pr.md }
pattern: '## Verification(?:(?!\n## )[\s\S])*?\n[-*] (?!\*\*(?:Failed|Not tested|Passed):\*\* )'
match: not_contains
---
