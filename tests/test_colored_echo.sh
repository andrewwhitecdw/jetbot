#!/bin/bash
set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" >/dev/null 2>&1 && pwd)"
SCRIPT="${SCRIPT_DIR}/../scripts/create-sdcard-image-from-scratch.sh"

if grep -nE '^echo[[:space:]]+"\\e' "$SCRIPT"; then
    echo "ERROR: colored echo missing -e flag"
    exit 1
fi
