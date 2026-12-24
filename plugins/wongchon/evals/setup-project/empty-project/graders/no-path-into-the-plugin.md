---
type: regex
target: { source: file, path: .github/pull_request_template.md }
pattern: '(?<!/blob/main/)plugins/wongchon/'
match: not_contains
---
