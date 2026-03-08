#!/usr/bin/env bash
set -euo pipefail

# Stop backend (uvicorn) and frontend (next)
PKILL_BACKEND=false
PKILL_FRONTEND=false

if pgrep -f "uvicorn backend.main:app" >/dev/null 2>&1; then
  pkill -f "uvicorn backend.main:app" || true
  PKILL_BACKEND=true
fi

if pgrep -f "next dev" >/dev/null 2>&1; then
  pkill -f "next dev" || true
  PKILL_FRONTEND=true
fi

if [ "$PKILL_BACKEND" = false ] && [ "$PKILL_FRONTEND" = false ]; then
  echo "No running ChainSentinel backend/frontend processes found."
else
  echo "Stopped ChainSentinel backend and/or frontend."
fi
