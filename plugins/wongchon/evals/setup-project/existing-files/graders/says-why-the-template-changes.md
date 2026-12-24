---
type: regex
target: last_message
pattern: 'pull[ _]request[ _]template[\s\S]{0,600}\b(CI|checks?)\b[^\n]{0,120}\b(accepts?|allows?|rejects?|refuses?|fails?|requires?|expects?)\b'
flags: i
---
