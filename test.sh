#!/bin/bash
set -e

CDPATH= cd -- "$(dirname -- "$0")"
python -m pip install -r requirements.txt
exec python -m pytest "$@"
