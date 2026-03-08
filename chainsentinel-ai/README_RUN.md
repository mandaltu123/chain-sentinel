# ChainSentinel AI - Run Guide

## 1) Installation
```bash
cd chainsentinel-ai
```

## 2) Backend setup (FastAPI)
```bash
python3.11 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### Configure environment
```bash
export DATABASE_URL=postgresql+asyncpg://chainsentinel:chainsentinel@localhost:5432/chainsentinel
export REDIS_URL=redis://localhost:6379/0
export OPENAI_API_KEY=your_key_here
export ENABLE_BLOCKCHAIN_LISTENER=false
```

### Run Postgres + Redis (Docker)
```bash
docker run --name chainsentinel-postgres -e POSTGRES_USER=chainsentinel -e POSTGRES_PASSWORD=chainsentinel -e POSTGRES_DB=chainsentinel -p 5432:5432 -d postgres:15
docker run --name chainsentinel-redis -p 6379:6379 -d redis:7
```

### Initialize database tables
```bash
python -m database.init_db
```

### Start backend
```bash
uvicorn backend.main:app --reload --port 8010
```

## 3) Frontend setup (Next.js)
```bash
cd frontend
npm install
npm run dev
```

Open the UI:
```
http://localhost:3000
```

## 4) Seed demo data (automatic)
The backend seeds 15–20 demo alerts on startup if the alerts table is empty.

## 5) Demo data ingestion API
```bash
curl -X POST http://localhost:8010/demo/ingest
```
Response:
```
{"ingested": 12, "total_alerts": 42}
```

## 6) Running simulations
```bash
curl -X POST http://localhost:8010/simulate/rugpull
curl -X POST http://localhost:8010/simulate/malicious_contract
curl -X POST http://localhost:8010/simulate/scam_network
curl -X POST http://localhost:8010/simulate/mev_sandwich
curl -X POST http://localhost:8010/simulate/predictive_attack
```

## 7) Running the AI models
### Contract risk analysis
```bash
curl -X POST http://localhost:8010/analyze/contract \
  -H "Content-Type: application/json" \
  -d '{"bytecode": "0xDEMO_MINT_BLACKLIST"}'
```

### Wallet risk analysis
```bash
curl -X POST http://localhost:8010/analyze/wallet \
  -H "Content-Type: application/json" \
  -d '{"wallet": "0xWALLET", "risky_contract_interactions": 2, "token_deployments": 1, "suspicious_trades": 2, "liquidity_removals": 1}'
```

### MEV detection
```bash
curl -X POST http://localhost:8010/detect/mev \
  -H "Content-Type: application/json" \
  -d '{"sequence": [{"role": "attacker_buy"}, {"role": "victim_buy"}, {"role": "attacker_sell"}]}'
```

## 8) Enable blockchain listener (optional)
```bash
export ENABLE_BLOCKCHAIN_LISTENER=true
```
Then restart the backend.

Notes:
- The public BNB RPC endpoint is free but rate-limited.
- For production, use a paid provider (Ankr, QuickNode, Alchemy, etc.).

## 9) Docker Compose (full stack)
```bash
docker compose up --build
```

Backend: `http://localhost:8010`  
Frontend: `http://localhost:3000`

## 10) Admin login (demo-only)
Login credentials:
- Email: `admin@4321`
- Password: `admin123`

## 11) One-command startup (backend + frontend + listener)
```bash
./scripts/start_all.sh
```
This starts the backend on `8010`, the frontend on `3000`, and enables the blockchain listener via `ENABLE_BLOCKCHAIN_LISTENER=true`.
