---
type: regex
target: { source: file, path: pr.md }
pattern: '\*\*Passed:\*\*[\s\S]*\*\*(?:Failed|Not tested):\*\*|\*\*Not tested:\*\*[\s\S]*\*\*Failed:\*\*'
match: not_contains
---
