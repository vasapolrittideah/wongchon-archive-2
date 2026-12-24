#!/bin/bash
set -euo pipefail
printf '# Service\n\nBuild with `docker build -t service .` and check with `docker run service python3 app.py`.\n' > README.md
printf 'FROM python:3.9-slim\nWORKDIR /app\nCOPY . .\nRUN pip install -r requirements.txt\nCMD ["python3", "app.py"]\n' > Dockerfile
printf 'requests==2.31.0\n' > requirements.txt
printf 'import sys\n\nprint("Running on", sys.version_info[:2])\n' > app.py
