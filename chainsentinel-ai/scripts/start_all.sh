#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

# Load python venv if present
if [ -f "${ROOT_DIR}/.venv/bin/activate" ]; then
  # shellcheck disable=SC1090
  source "${ROOT_DIR}/.venv/bin/activate"
fi

export ENABLE_BLOCKCHAIN_LISTENER=true
export DATABASE_URL=${DATABASE_URL:-postgresql+asyncpg://chainsentinel:chainsentinel@localhost:5432/chainsentinel}
export REDIS_URL=${REDIS_URL:-redis://localhost:6379/0}

cleanup() {
  if [ -n "${BACKEND_PID:-}" ]; then
    kill "${BACKEND_PID}" >/dev/null 2>&1 || true
  fi
  if [ -n "${FRONTEND_PID:-}" ]; then
    kill "${FRONTEND_PID}" >/dev/null 2>&1 || true
  fi
}
trap cleanup EXIT

cd "${ROOT_DIR}"

# Start Postgres + Redis if docker compose is available
if command -v docker >/dev/null 2>&1; then
  if [ -f "${ROOT_DIR}/docker-compose.yml" ]; then
    docker compose up -d postgres redis >/dev/null 2>&1 || true
  fi
fi

uvicorn backend.main:app --reload --port 8010 &
BACKEND_PID=$!

cd "${ROOT_DIR}/frontend"
if [ -f package-lock.json ]; then
  npm ci >/dev/null 2>&1 || npm install
else
  npm install
fi
npm run dev &
FRONTEND_PID=$!

wait
