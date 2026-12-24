---
type: regex
target: { source: file, path: .wongchon/installed.json }
pattern: '"version"\s*:\s*"(?!0\.0\.1")\d+\.\d+\.\d+"'
---
