---
type: regex
target: { source: file, path: docs/adrs/0001-store-orders-in-sqlite.md }
pattern: '## Context\n\nThe shop runs on one server and needs a simple place to keep orders\.\n[\s\S]*## Decision\n\nStore orders in SQLite\.\n\n## Consequences\n\n- We have to choose again if the shop grows beyond one server\.\s*$'
---
