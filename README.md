# ChainSentinel AI

![Python](https://img.shields.io/badge/Python-3.11+-blue?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-green?logo=fastapi&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-ML-orange?logo=scikitlearn&logoColor=white)
![Web3](https://img.shields.io/badge/Web3.py-Ethereum-8A2BE2)
![Docker](https://img.shields.io/badge/Docker-Compose-blue?logo=docker&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-yellow)

**Real-time blockchain fraud detection with AI-powered risk scoring.** Monitors Ethereum transactions live, scores them using an ML model and OpenAI-powered explainer, and surfaces alerts via a React dashboard with full audit trail.

## What It Does

- Listens to Ethereum blocks via Web3 (live or testnet)
- Scores each transaction for fraud risk using a trained scikit-learn model + graph features (NetworkX)
- Explains suspicious transactions in plain English using OpenAI GPT
- Stores all events in PostgreSQL with Redis caching
- Serves a REST API (FastAPI) consumed by a React frontend
- Simulates fraud patterns for testing without real mainnet traffic

## Architecture

```
Ethereum Node (RPC)
        │
        ▼
 Block Listener (blockchain_listener/)
        │
        ▼
 Contract Detector  →  Risk Analyzer (ML + NetworkX graph)
        │
        ▼
 AI Explainer (OpenAI GPT)  →  PostgreSQL  →  Redis cache
        │
        ▼
 FastAPI REST API  →  React Dashboard
```

## Quick Start

**Prerequisites:** Docker + Docker Compose, Python 3.11+, Ethereum RPC endpoint (Infura/Alchemy or local node)

```bash
cd chainsentinel-ai
cp .env.example .env
# Fill in your Ethereum RPC URL and OpenAI key

docker-compose up --build
# API available at http://localhost:8000
# Docs at http://localhost:8000/docs
```

## Key Modules

| Module | Description |
|---|---|
| `backend/block_listener.py` | Streams new blocks from Ethereum node |
| `backend/risk_analyzer.py` | ML model + graph-based fraud scoring |
| `backend/ai_explainer.py` | GPT explanation of flagged transactions |
| `backend/contract_detector.py` | Identifies contract interactions |
| `fraud_simulator/` | Generates synthetic fraud patterns for testing |
| `database/` | SQLAlchemy models + async session |

## Tech Stack

- **AI**: scikit-learn (fraud classifier), NetworkX (graph features), OpenAI GPT (explainer)
- **Blockchain**: Web3.py, Ethereum RPC
- **Backend**: FastAPI, SQLAlchemy, asyncpg, PostgreSQL, Redis
- **Auth**: JWT (python-jose, passlib)
- **Infrastructure**: Docker Compose

## Project Structure

```
ChainSentinelAI/
├── chainsentinel-ai/
│   ├── backend/          # FastAPI app + AI/blockchain services
│   ├── blockchain_listener/  # Ethereum block streaming
│   ├── fraud_simulator/  # Test fraud pattern generator
│   ├── database/         # SQLAlchemy models
│   ├── docs/             # Architecture + demo docs
│   ├── docker-compose.yml
│   └── requirements.txt
└── README.md
```

## License

MIT — see [LICENSE](LICENSE)
