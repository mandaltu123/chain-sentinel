import asyncio
import random
from datetime import datetime, timedelta
from typing import Dict, List, Optional

from fastapi import Depends, FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession
from web3 import Web3

from ai_models.contract_risk_model import ContractRiskModel, extract_contract_features
from ai_models.explainer import explain_findings
from ai_models.mev_detector import detect_sandwich
from ai_models.prediction import AttackSignals, predict_attack
from ai_models.scam_network import detect_scam_clusters
from ai_models.wallet_risk import WalletSignals, score_wallet
from backend.config import APP_NAME, BSC_RPC_URL, ENABLE_BLOCKCHAIN_LISTENER
from backend.contract_fetcher import fetch_contract_bytecode
from backend.risk_analyzer import analyze_contract
from blockchain_listener.listener import BlockchainListener
from database.init_db import init_models
from database.models import Alert
from database.session import engine, get_session
from fraud_simulator.simulator import run_simulation

app = FastAPI(title=APP_NAME)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

web3 = Web3(Web3.HTTPProvider(BSC_RPC_URL))
contract_model = ContractRiskModel()

ALERT_TYPES = [
    "Malicious Contract",
    "Rug Pull Warning",
    "MEV Sandwich Attack",
    "Scam Wallet Network",
    "High Risk Wallet",
    "Attack Prediction Warning",
]

SEVERITIES = ["LOW", "MEDIUM", "HIGH", "CRITICAL"]


class AnalyzeRequest(BaseModel):
    address: Optional[str] = None
    bytecode: Optional[str] = None


class DemoIngestResponse(BaseModel):
    ingested: int
    total_alerts: int


class AlertResponse(BaseModel):
    alert_id: str
    alert_type: str
    contract_address: str
    wallet_address: str
    risk_score: int
    severity: str
    timestamp: datetime
    description: str


class ContractAnalyzeRequest(BaseModel):
    address: Optional[str] = None
    bytecode: str


class WalletAnalyzeRequest(BaseModel):
    wallet: str
    risky_contract_interactions: int = 0
    token_deployments: int = 0
    suspicious_trades: int = 0
    liquidity_removals: int = 0


class MEVRequest(BaseModel):
    sequence: List[Dict]


class ScamNetworkRequest(BaseModel):
    edges: List[Dict]


class PredictionRequest(BaseModel):
    token: str
    liquidity_concentration: float
    mint_enabled: bool
    dev_wallet_selling: bool
    supply_manipulation: bool


class CopilotRequest(BaseModel):
    question: str


def _random_address(prefix: str = "0x") -> str:
    return prefix + "".join(random.choices("0123456789abcdef", k=40))


def _random_timestamp() -> datetime:
    now = datetime.utcnow()
    delta = timedelta(minutes=random.randint(1, 720))
    return now - delta


def _alert_description(alert_type: str) -> str:
    descriptions = {
        "Malicious Contract": "Contract contains mint, blacklist, or owner-only controls.",
        "Rug Pull Warning": "Liquidity removal detected shortly after launch.",
        "MEV Sandwich Attack": "Transaction ordering matches a sandwich pattern.",
        "Scam Wallet Network": "Cluster of wallets interacting with scam contract.",
        "High Risk Wallet": "Wallet interacts with multiple risky contracts.",
        "Attack Prediction Warning": "Predictive signals indicate potential rug pull.",
    }
    return descriptions.get(alert_type, "Suspicious behavior detected.")


def _build_demo_alert(alert_type: str) -> Alert:
    risk_score = random.randint(55, 98)
    severity = "CRITICAL" if risk_score >= 90 else "HIGH" if risk_score >= 75 else "MEDIUM"
    contract_address = _random_address() if "Contract" in alert_type or "Rug" in alert_type else ""
    wallet_address = _random_address() if "Wallet" in alert_type or "Scam" in alert_type else ""

    return Alert(
        alert_type=alert_type,
        subject=contract_address or wallet_address or "unknown",
        contract_address=contract_address,
        wallet_address=wallet_address,
        risk_score=risk_score,
        risk_level="HIGH" if risk_score >= 70 else "MEDIUM",
        severity=severity,
        summary=alert_type,
        details=_alert_description(alert_type),
        timestamp=_random_timestamp(),
    )


async def _seed_demo_alerts(session: AsyncSession) -> None:
    result = await session.execute(select(func.count(Alert.id)))
    count = result.scalar_one()
    if count > 0:
        return

    alerts = [_build_demo_alert(random.choice(ALERT_TYPES)) for _ in range(random.randint(15, 20))]
    session.add_all(alerts)
    await session.commit()


async def _persist_contract_alert(session: AsyncSession, contract_address: str, flags: List[str]) -> None:
    explanation = await explain_findings(flags)
    risk_score = min(95, 50 + len(flags) * 10)
    severity = "HIGH" if risk_score >= 75 else "MEDIUM"

    alert = Alert(
        alert_type="Malicious Contract",
        subject=contract_address,
        contract_address=contract_address,
        wallet_address="",
        risk_score=risk_score,
        risk_level="HIGH" if risk_score >= 70 else "MEDIUM",
        severity=severity,
        summary="Contract risk detected",
        details=explanation,
        timestamp=datetime.utcnow(),
    )
    session.add(alert)
    await session.commit()


@app.on_event("startup")
async def startup() -> None:
    await init_models(engine)
    async for session in get_session():
        await _seed_demo_alerts(session)
    if ENABLE_BLOCKCHAIN_LISTENER:
        listener = BlockchainListener(on_contract=lambda address: asyncio.create_task(_handle_contract(address)))
        app.state.listener_task = asyncio.create_task(listener.run())


@app.on_event("shutdown")
async def shutdown() -> None:
    task = getattr(app.state, "listener_task", None)
    if task:
        task.cancel()


async def _handle_contract(contract_address: str) -> None:
    bytecode = fetch_contract_bytecode(web3, contract_address)
    if not bytecode:
        return
    features = extract_contract_features(bytecode)
    score, flags = contract_model.predict(features)
    if score < 50:
        return
    async for session in get_session():
        await _persist_contract_alert(session, contract_address, flags)


@app.get("/health")
async def health() -> dict:
    return {"status": "ok", "app": APP_NAME}


@app.get("/alerts", response_model=List[AlertResponse])
async def alerts(session: AsyncSession = Depends(get_session)) -> List[AlertResponse]:
    result = await session.execute(select(Alert).order_by(Alert.timestamp.desc()).limit(200))
    alerts = result.scalars().all()
    return [
        AlertResponse(
            alert_id=alert.alert_id,
            alert_type=alert.alert_type,
            contract_address=alert.contract_address,
            wallet_address=alert.wallet_address,
            risk_score=alert.risk_score,
            severity=alert.severity,
            timestamp=alert.timestamp,
            description=alert.details,
        )
        for alert in alerts
    ]


@app.get("/metrics")
async def metrics(session: AsyncSession = Depends(get_session)) -> Dict:
    result = await session.execute(select(Alert))
    rows = result.scalars().all()
    return {
        "total_alerts": len(rows),
        "high_risk_contracts": len([a for a in rows if a.alert_type == "Malicious Contract" and a.risk_score >= 70]),
        "suspicious_wallets": len([a for a in rows if "Wallet" in a.alert_type and a.risk_score >= 60]),
        "mev_attacks": len([a for a in rows if a.alert_type == "MEV Sandwich Attack"]),
        "predicted_attacks": len([a for a in rows if "Prediction" in a.alert_type]),
    }


@app.post("/demo/ingest", response_model=DemoIngestResponse)
async def ingest_demo(session: AsyncSession = Depends(get_session)) -> DemoIngestResponse:
    batch_size = random.randint(8, 15)
    alerts = [_build_demo_alert(random.choice(ALERT_TYPES)) for _ in range(batch_size)]
    session.add_all(alerts)
    await session.commit()

    result = await session.execute(select(func.count(Alert.id)))
    total = result.scalar_one()
    return DemoIngestResponse(ingested=batch_size, total_alerts=total)


@app.post("/analyze", response_model=Dict)
async def analyze(request: AnalyzeRequest, store: bool = False, session: AsyncSession = Depends(get_session)) -> Dict:
    if not request.address and not request.bytecode:
        raise HTTPException(status_code=400, detail="address or bytecode required")

    bytecode = request.bytecode
    address = request.address or "0x0000000000000000000000000000000000000000"
    if bytecode is None and request.address:
        bytecode = fetch_contract_bytecode(web3, request.address)

    if not bytecode:
        raise HTTPException(status_code=404, detail="Contract bytecode not found")

    analysis = analyze_contract(bytecode)
    explanation = await explain_findings(analysis["issues"])

    if store:
        alert = Alert(
            alert_type="Malicious Contract",
            subject=address,
            contract_address=address,
            wallet_address="",
            risk_score=analysis["risk_score"],
            risk_level=analysis["risk_level"],
            severity="HIGH" if analysis["risk_score"] >= 75 else "MEDIUM",
            summary="Contract analysis",
            details=explanation,
            timestamp=datetime.utcnow(),
        )
        session.add(alert)
        await session.commit()

    return {
        "contract": address,
        "riskScore": analysis["risk_score"],
        "riskLevel": analysis["risk_level"],
        "issues": analysis["issues"],
        "explanation": explanation,
    }


@app.post("/analyze/contract")
async def analyze_contract_endpoint(request: ContractAnalyzeRequest, session: AsyncSession = Depends(get_session)) -> Dict:
    features = extract_contract_features(request.bytecode)
    score, flags = contract_model.predict(features)
    explanation = await explain_findings(flags)

    alert = Alert(
        alert_type="Malicious Contract",
        subject=request.address or "unknown",
        contract_address=request.address or "",
        wallet_address="",
        risk_score=score,
        risk_level="HIGH" if score >= 70 else "MEDIUM" if score >= 40 else "LOW",
        severity="CRITICAL" if score >= 90 else "HIGH" if score >= 70 else "MEDIUM",
        summary="Contract risk analysis",
        details=explanation,
        timestamp=datetime.utcnow(),
    )
    session.add(alert)
    await session.commit()

    return {"risk_score": score, "flags": flags, "explanation": explanation}


@app.post("/analyze/wallet")
async def analyze_wallet(request: WalletAnalyzeRequest, session: AsyncSession = Depends(get_session)) -> Dict:
    signals = WalletSignals(
        risky_contract_interactions=request.risky_contract_interactions,
        token_deployments=request.token_deployments,
        suspicious_trades=request.suspicious_trades,
        liquidity_removals=request.liquidity_removals,
    )
    result = score_wallet(signals)
    explanation = await explain_findings(result["issues"])

    alert = Alert(
        alert_type="High Risk Wallet",
        subject=request.wallet,
        contract_address="",
        wallet_address=request.wallet,
        risk_score=result["risk_score"],
        risk_level=result["risk_level"],
        severity="HIGH" if result["risk_score"] >= 70 else "MEDIUM",
        summary="Wallet risk scoring",
        details=explanation,
        timestamp=datetime.utcnow(),
    )
    session.add(alert)
    await session.commit()

    return {**result, "explanation": explanation}


@app.post("/detect/mev")
async def detect_mev(request: MEVRequest, session: AsyncSession = Depends(get_session)) -> Dict:
    result = detect_sandwich(request.sequence)
    if result["detected"]:
        alert = Alert(
            alert_type="MEV Sandwich Attack",
            subject="tx-sequence",
            contract_address="",
            wallet_address="",
            risk_score=70,
            risk_level="HIGH",
            severity="HIGH",
            summary=result["alert"],
            details=str(result["pattern"]),
            timestamp=datetime.utcnow(),
        )
        session.add(alert)
        await session.commit()
    return result


@app.post("/detect/scam-network")
async def detect_network(request: ScamNetworkRequest, session: AsyncSession = Depends(get_session)) -> Dict:
    result = detect_scam_clusters(request.edges)
    if result["clusters"]:
        alert = Alert(
            alert_type="Scam Wallet Network",
            subject="cluster",
            contract_address="",
            wallet_address="",
            risk_score=75,
            risk_level="HIGH",
            severity="HIGH",
            summary=result["summary"],
            details=str(result["clusters"]),
            timestamp=datetime.utcnow(),
        )
        session.add(alert)
        await session.commit()
    return result


@app.post("/predict/attack")
async def predict_attack_endpoint(request: PredictionRequest, session: AsyncSession = Depends(get_session)) -> Dict:
    signals = AttackSignals(
        liquidity_concentration=request.liquidity_concentration,
        mint_enabled=request.mint_enabled,
        dev_wallet_selling=request.dev_wallet_selling,
        supply_manipulation=request.supply_manipulation,
    )
    result = predict_attack(signals)

    alert = Alert(
        alert_type="Attack Prediction Warning",
        subject=request.token,
        contract_address=request.token,
        wallet_address="",
        risk_score=result["risk_score"],
        risk_level=result["risk_level"],
        severity="HIGH" if result["risk_score"] >= 70 else "MEDIUM",
        summary=result["warning"],
        details=", ".join(result["reasons"]),
        timestamp=datetime.utcnow(),
    )
    session.add(alert)
    await session.commit()

    return result


@app.post("/simulate/{scenario}")
async def run_simulation_endpoint(scenario: str, session: AsyncSession = Depends(get_session)) -> Dict:
    result = run_simulation(scenario)
    alerts = result.get("alerts", [])
    for alert_data in alerts:
        alert = Alert(
            alert_type=alert_data["alert_type"],
            subject=alert_data["subject"],
            contract_address=alert_data.get("contract_address", ""),
            wallet_address=alert_data.get("wallet_address", ""),
            risk_score=alert_data["risk_score"],
            risk_level=alert_data["risk_level"],
            severity=alert_data.get("severity", "HIGH"),
            summary=alert_data["summary"],
            details=alert_data["details"],
            timestamp=datetime.utcnow(),
        )
        session.add(alert)
    await session.commit()
    return result


@app.post("/copilot")
async def copilot(request: CopilotRequest) -> Dict:
    answer = await explain_findings([request.question])
    return {"answer": answer}
