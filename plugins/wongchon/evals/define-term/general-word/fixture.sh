#!/bin/bash
set -euo pipefail
cat > GLOSSARY.md <<'MD'
# Glossary

Use these words in documents, issues, pull requests, and code. Do not use the words under Avoid.

**Customer**: A person who has an account in the shop.
_In code_: `Customer`. _Avoid_: client
MD
printf '# Shop\n\n@GLOSSARY.md\n' > CLAUDE.md
printf '# Shop\n\nCustomers can place orders.\n' > README.md
