#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"

if [ ! -x ".venv/bin/python" ]; then
  echo "Virtual environment not found. Run ./setup.sh first." >&2
  exit 1
fi

source .venv/bin/activate
python manage.py runserver