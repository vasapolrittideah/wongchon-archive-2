#!/bin/bash
source "$(dirname "${BASH_SOURCE[0]}")/../repo.sh"
add_readme_and_tests
mkdir -p .github/workflows .claude
printf '## Ticket\n\n<!-- Link to the ticket -->\n\n## How to test\n\n<!-- Steps for the tester -->\n' > .github/pull_request_template.md
printf 'name: Tests\non: [pull_request]\njobs:\n  test:\n    runs-on: ubuntu-latest\n    steps:\n      - uses: actions/checkout@v6\n      - run: python3 -m unittest\n' > .github/workflows/tests.yml
printf '{\n  "permissions": {\n    "allow": ["Bash(python3 -m unittest)"]\n  }\n}\n' > .claude/settings.json
printf '# Shop\n\nNever change prices without asking the finance team.\n' > CLAUDE.md
save "Add discount calculation"
