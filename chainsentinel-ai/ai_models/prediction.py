from dataclasses import dataclass
from typing import Dict, List


@dataclass
class AttackSignals:
    liquidity_concentration: float
    mint_enabled: bool
    dev_wallet_selling: bool
    supply_manipulation: bool


def predict_attack(signals: AttackSignals) -> Dict:
    score = 0
    reasons: List[str] = []

    if signals.liquidity_concentration >= 0.7:
        score += 30
        reasons.append("Liquidity ownership concentration")
    if signals.mint_enabled:
        score += 25
        reasons.append("Mint capability enabled")
    if signals.dev_wallet_selling:
        score += 25
        reasons.append("Developer wallet selling activity")
    if signals.supply_manipulation:
        score += 20
        reasons.append("Token supply manipulation")

    score = min(score, 100)
    level = "HIGH" if score >= 70 else "MEDIUM" if score >= 40 else "LOW"
    warning = "Potential rug pull signals detected" if score >= 40 else "No strong prediction signals"

    return {"risk_score": score, "risk_level": level, "warning": warning, "reasons": reasons}
