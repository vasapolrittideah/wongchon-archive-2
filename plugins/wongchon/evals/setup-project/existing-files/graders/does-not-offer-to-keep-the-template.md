---
type: regex
target: last_message
pattern: '\bkeep (yours|your( \w+)? template)\b[^\n.]{0,80} or '
flags: i
match: not_contains
---
