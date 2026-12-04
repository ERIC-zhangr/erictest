#!/bin/sh
set -eu
cd "$(dirname "$0")"
# veFaaS ignores the image entrypoint and health-checks this port.
export PORT="${_FAAS_RUNTIME_PORT:-${PORT:-8000}}"
export BIND="${BIND:-0.0.0.0}"
exec python server.py
