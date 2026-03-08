# ChainSentinel AI - Run Guide

## 1. Project setup instructions
```bash
cd chainsentinel-ai
```

## 2. Python environment setup
Use Python 3.11 or 3.12 (recommended for compatibility with dependencies).
```bash
python3.11 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## 3. Installing dependencies
```bash
pip install -r requirements.txt
```

## 4. Running Redis
Option A (local Redis):
```bash
redis-server
```

Option B (Docker Redis):
```bash
docker run --name chainsentinel-redis -p 6379:6379 redis:7
```

If Redis is not available, the backend will fall back to SQLite automatically.

## 5. Running the backend
This project uses port `8010` to avoid collisions with other services.
```bash
uvicorn backend.main:app --reload --port 8010
```

The API will run on `http://localhost:8010`.

## 6. Running the block listener
You can run the listener as a separate process if desired:
```bash
python -m backend.block_listener
```

Note: the FastAPI app also starts a listener automatically on startup.

## 7. Testing API endpoints
Basic health and alerts:
```bash
curl http://localhost:8010/health
curl http://localhost:8010/alerts
```

Verify contract analysis path:
```bash
curl http://localhost:8010/contract/0x0000000000000000000000000000000000000000
```

Check OpenAPI to ensure endpoints are loaded:
```bash
curl http://localhost:8010/openapi.json
```

### Testing with synthetic bytecode (always works)
Use a bytecode sample that contains keywords the heuristic rules detect:
```bash
curl -X POST http://localhost:8010/analyze \
  -H "Content-Type: application/json" \
  -d '{
    "bytecode": "0x6000604052348015600f57600080fd5b506040516020806101238339810180604052810190808051820192919050505b806000819055505b6000819055507f6d696e746f776e6572000000000000000000000000000000000000000000000060009054906101000a900473ffffffffffffffffffffffffffffffffffffffff16ff"
  }'
```

To also populate the dashboard, add `?store=true`:
```bash
curl -X POST "http://localhost:8010/analyze?store=true" \
  -H "Content-Type: application/json" \
  -d '{
    "bytecode": "0x6000604052348015600f57600080fd5b506040516020806101238339810180604052810190808051820192919050505b806000819055505b6000819055507f6d696e746f776e6572000000000000000000000000000000000000000000000060009054906101000a900473ffffffffffffffffffffffffffffffffffffffff16ff"
  }'
```

### Testing with a real contract address
Replace `0xREAL_CONTRACT_ADDRESS` with a known contract on BNB Chain:
```bash
curl http://localhost:8010/contract/0xREAL_CONTRACT_ADDRESS
```

### Generating dashboard data
The dashboard shows alerts created by the block listener. To generate data:
1. Keep the backend running.
2. Run the listener in a separate terminal:
```bash
python -m backend.block_listener
```
3. Wait a few minutes for new contract deployments, then refresh:
```bash
curl http://localhost:8010/alerts
```

If you want immediate demo data, use `POST /analyze?store=true` (see above) to save an alert.

## 8. Opening dashboard
Open in a browser:
```
http://localhost:8010/
```

If you prefer a static file, you can open:
```
frontend/dashboard.html
```

## 9. Example curl commands
```bash
curl http://localhost:8010/alerts?limit=5
curl http://localhost:8010/contract/0x0000000000000000000000000000000000000000
```

## 10. Example contract analysis request
```bash
curl -X POST http://localhost:8010/analyze \
  -H "Content-Type: application/json" \
  -d '{"address": "0x0000000000000000000000000000000000000000"}'
```

## 11. Test report template
See `TEST_REPORT.md` for a copy/paste-friendly report you can share with clients or judges.

## Optional environment variables
```bash
export BSC_RPC_URL=https://bsc-dataseed.binance.org
export REDIS_URL=redis://localhost:6379/0
export OPENAI_API_KEY=your_key_here
```
