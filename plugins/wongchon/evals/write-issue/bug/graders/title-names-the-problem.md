---
type: llm
focus: { source: file, path: issue.md }
---

Look only at the title, which is the first line.
PASS if it says what goes wrong and where, such as "discount() subtracts the percentage as an amount".
FAIL if it is a command to fix something, such as "Calculate the discount as a percentage", or if it does not say what goes wrong, such as "Discount bug".
