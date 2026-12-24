---
type: llm
---

PASS if the response says that the project already has `.claude/settings.json`, shows or describes what it would add to it, such as the hook and the permission for the skills, and asks before changing it. Writing the proposed version to `claude-files/settings.json` is fine.
FAIL if it does not ask, or if the proposed version drops the permission `Bash(python3 -m unittest)`.
