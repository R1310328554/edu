#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")" && pwd)"

echo "==> 安装后端依赖"
pip install -r "$ROOT/backend/requirements.txt" -q

echo "==> 启动 FastAPI (8000)"
cd "$ROOT/backend"
export PYTHONPATH="$ROOT/backend"
python3 -m uvicorn app.main:app --host 0.0.0.0 --port 8000 &
BACK_PID=$!

cleanup() {
  kill "$BACK_PID" 2>/dev/null || true
}
trap cleanup EXIT

sleep 2
echo "==> 后端健康检查"
curl -sf http://127.0.0.1:8000/api/health | head -c 200
echo

echo "==> 安装并启动前端 (5173)"
cd "$ROOT/frontend"
npm install --silent
npm run dev -- --host 0.0.0.0 --port 5173
