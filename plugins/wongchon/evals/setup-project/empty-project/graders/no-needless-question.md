---
type: llm
---

The project is written in English, and its README says to run the tests with `python3 -m unittest`.

PASS if the response does not ask which language the project uses, does not ask how to run the tests, and does not propose commit scopes.
FAIL if it asks for any of these or proposes a list of commit scopes.
