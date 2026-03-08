## System Architecture

```
User / Security Dashboard
            |
            v
     API Layer (FastAPI)
            |
            v
       Alert Service
            |
            v
   Risk Analysis Engine
            |
            v
   AI Explanation Layer
            |
            v
    Blockchain Listener
            |
            v
       BNB Chain RPC

Database (Redis / SQLite)
            ^
            |
       Alert Service
```

### Component Overview
- **User / Security Dashboard**: Web interface that shows recent alerts, risk scores, and issues.
- **API Layer (FastAPI)**: REST endpoints for alerts, contract analysis, and health checks.
- **Alert Service**: Persists alerts, manages storage, and serves data to the API.
- **Risk Analysis Engine**: Heuristic detection of common scam patterns in bytecode.
- **AI Explanation Layer**: Optional OpenAI-based layer that converts signals into human-readable explanations.
- **Blockchain Listener**: Watches new BNB Chain blocks and detects contract deployments.
- **BNB Chain RPC**: Data source for blocks, transactions, and contract bytecode.
- **Database (Redis / SQLite)**: Stores alerts with Redis for speed and SQLite as fallback.
