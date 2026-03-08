# ChainSentinel AI

## Problem Statement
Web3 loses billions of dollars each year to scams, rug pulls, and MEV attacks. The speed and openness of BNB Chain make it easy for malicious actors to launch risky contracts and disappear before users can react.

## How ChainSentinel AI Solves It
ChainSentinel AI is an AI-powered security platform that detects, explains, and predicts fraud using:
- ML risk scoring for smart contracts
- Wallet behavior analysis
- MEV sandwich detection
- Graph intelligence for scam wallet networks
- LLM-based explanations for human-readable alerts
- Fraud simulation engine for live demo scenarios

## AI Fraud Detection Architecture
```
Contract Bytecode -> Feature Extraction -> ML Risk Model -> Risk Score
Wallet Signals -> Behavior Scoring -> Wallet Risk
Transactions -> Pattern Detector -> MEV Alerts
Wallet Graph -> NetworkX Clustering -> Scam Networks
Signals -> Prediction Engine -> Early Warning
Findings -> OpenAI -> Explanations
```

## System Architecture
```
Frontend (Next.js + Tailwind + Charts)
            |
            v
Backend API (FastAPI + Alerts)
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
PostgreSQL + Redis
            |
            v
OpenAI API
```

## Simulation Scenarios
- **Rug Pull Simulation:** fake token + liquidity removal + dev wallet selling
- **Malicious Contract Simulation:** mint, blacklist, liquidity withdraw
- **Scam Wallet Network:** coordinated wallets interacting with scam contract
- **MEV Sandwich Attack:** attacker buy → victim buy → attacker sell
- **Predictive Attack Warning:** high liquidity concentration + mint enabled

## Hackathon Relevance
- Real-time alerts with AI explanations
- Predictive security warnings
- Polished cybersecurity dashboard
- Demo-ready simulation panel and cinematic rug pull

## Why It Matters for BNB Chain
ChainSentinel AI helps protect BNB Chain by surfacing threats earlier, improving trust, and enabling safer participation for users and builders.
