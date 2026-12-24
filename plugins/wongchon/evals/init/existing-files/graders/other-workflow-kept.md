---
type: regex
target: { source: file, path: .github/workflows/tests.yml }
pattern: 'run: python3 -m unittest\n$'
---
