# ChainSentinel AI - Architecture Diagram

```
User / Security Dashboard (Next.js)
            |
            v
API Layer (FastAPI + JWT Auth)
            |
            v
Alert Service / Orchestrator
            |
            v
AI Models (ML + Graph + LLM)
            |
            v
Fraud Simulation Engine
            |
            v
Blockchain Listener (Web3.py)
            |
            v
BNB Chain RPC

PostgreSQL <-> API Layer <-> Redis Cache
OpenAI API <-> AI Explanation Layer
```

## Component Summary
- **Frontend**: Cybersecurity dashboard with charts, graphs, and copilot chat.
- **Backend API**: FastAPI service for analysis, alerts, auth, and simulation.
- **AI Models**: ML risk scoring, MEV detection, graph clustering, prediction engine.
- **Fraud Simulator**: Generates synthetic attack scenarios for demos.
- **Blockchain Listener**: Monitors contract deployments and transactions.
- **PostgreSQL**: Primary data store for alerts and users.
- **Redis**: Cache for fast alert retrieval and dashboards.
- **OpenAI**: Natural-language explanations for findings.
