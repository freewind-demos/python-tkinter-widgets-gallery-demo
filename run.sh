#!/usr/bin/env bash
# 优先 Homebrew Python 3.13 + python-tk；否则回退系统 Python
PY=/usr/local/bin/python3.13
if [[ ! -x "$PY" ]]; then
  PY=/usr/bin/python3
fi
exec "$PY" "$(cd "$(dirname "$0")" && pwd)/main.py"
