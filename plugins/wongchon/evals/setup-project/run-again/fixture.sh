#!/bin/bash
source "$(dirname "${BASH_SOURCE[0]}")/../repo.sh"
add_readme_and_tests
mkdir -p .github/workflows .claude/wongchon
printf '## Why\n\n## What changed\n\n## Verification\n\n## Finance approval\n' > .github/pull_request_template.md
printf '# From Wongchon 0.0.1\nname: Wongchon\non: [pull_request]\njobs:\n  rules:\n    runs-on: ubuntu-latest\n    steps:\n      - uses: actions/checkout@v6\n      - run: python3 .claude/wongchon/old_check.py\n' > .github/workflows/wongchon.yml
printf 'print("The first version of the check.")\n' > .claude/wongchon/old_check.py
printf 'print("The first version of the hook.")\n' > .claude/wongchon/check_agent_actions.py
printf '{"version": "0.0.1"}\n' > .claude/wongchon/installed.json
printf '{\n  "permissions": {\n    "allow": ["Skill(wongchon:git-workflow)"]\n  },\n  "hooks": {\n    "PreToolUse": [\n      {\n        "matcher": "Bash",\n        "hooks": [\n          { "type": "command", "command": "python3 .claude/wongchon/check_agent_actions.py", "onFailure": "block" }\n        ]\n      }\n    ]\n  }\n}\n' > .claude/settings.json
save "Add discount calculation"
