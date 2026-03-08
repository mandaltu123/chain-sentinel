import asyncio
import time
import uuid
from pathlib import Path
from typing import List, Optional

from fastapi import FastAPI, HTTPException
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from web3 import Web3

from .ai_explainer import generate_explanation
from .block_listener import BlockListener
from .config import APP_NAME, BSC_RPC_URL
from .contract_fetcher import fetch_contract_bytecode
from .database import alert_store
from .risk_analyzer import analyze_contract

app = FastAPI(title=APP_NAME)
web3 = Web3(Web3.HTTPProvider(BSC_RPC_URL))

BASE_DIR = Path(__file__).resolve().parent.parent
FRONTEND_DIR = BASE_DIR / "frontend"

if FRONTEND_DIR.exists():
    app.mount("/frontend", StaticFiles(directory=FRONTEND_DIR), name="frontend")


class AnalyzeRequest(BaseModel):
    address: Optional[str] = None
    bytecode: Optional[str] = None


class AlertResponse(BaseModel):
    contract: str
    riskScore: int
    riskLevel: str
    issues: List[str]
    explanation: Optional[str] = None


@app.on_event("startup")
async def startup() -> None:
    await alert_store.init()
    listener = BlockListener(web3)
    app.state.listener_task = asyncio.create_task(listener.run())


@app.on_event("shutdown")
async def shutdown() -> None:
    task = getattr(app.state, "listener_task", None)
    if task:
        task.cancel()


@app.get("/health")
async def health() -> dict:
    return {"status": "ok", "app": APP_NAME}


@app.get("/", include_in_schema=False)
async def root() -> RedirectResponse:
    return RedirectResponse(url="/frontend/dashboard.html")


@app.get("/alerts")
async def alerts(limit: int = 50) -> List[dict]:
    return await alert_store.list_alerts(limit=limit)


@app.get("/contract/{address}", response_model=AlertResponse)
async def contract(address: str) -> AlertResponse:
    bytecode = fetch_contract_bytecode(web3, address)
    if not bytecode:
        raise HTTPException(status_code=404, detail="Contract not found")
    analysis = analyze_contract(bytecode)
    explanation = await generate_explanation(analysis["issues"], analysis["risk_level"])
    return AlertResponse(
        contract=address,
        riskScore=analysis["risk_score"],
        riskLevel=analysis["risk_level"],
        issues=analysis["issues"],
        explanation=explanation,
    )


@app.post("/analyze", response_model=AlertResponse)
async def analyze(request: AnalyzeRequest, store: bool = False) -> AlertResponse:
    if not request.address and not request.bytecode:
        raise HTTPException(status_code=400, detail="address or bytecode required")

    bytecode = request.bytecode
    address = request.address or "0x0000000000000000000000000000000000000000"
    if bytecode is None and request.address:
        bytecode = fetch_contract_bytecode(web3, request.address)

    if not bytecode:
        raise HTTPException(status_code=404, detail="Contract bytecode not found")

    analysis = analyze_contract(bytecode)
    explanation = await generate_explanation(analysis["issues"], analysis["risk_level"])

    response = AlertResponse(
        contract=address,
        riskScore=analysis["risk_score"],
        riskLevel=analysis["risk_level"],
        issues=analysis["issues"],
        explanation=explanation,
    )
    if store:
        await alert_store.init()
        await alert_store.add_alert(
            {
                "id": str(uuid.uuid4()),
                "contract": address,
                "risk_score": analysis["risk_score"],
                "risk_level": analysis["risk_level"],
                "issues": analysis["issues"],
                "explanation": explanation,
                "tx_hash": None,
                "created_at": time.time(),
            }
        )
    return response
