from dataclasses import dataclass
from typing import Dict, List


@dataclass
class WalletSignals:
    risky_contract_interactions: int
    token_deployments: int
    suspicious_trades: int
    liquidity_removals: int


def score_wallet(signals: WalletSignals) -> Dict:
    score = min(
        100,
        signals.risky_contract_interactions * 15
        + signals.token_deployments * 20
        + signals.suspicious_trades * 10
        + signals.liquidity_removals * 25,
    )

    issues: List[str] = []
    if signals.risky_contract_interactions:
        issues.append("Interacts with risky contracts")
    if signals.token_deployments:
        issues.append("Repeated token deployments")
    if signals.suspicious_trades:
        issues.append("Suspicious trading activity")
    if signals.liquidity_removals:
        issues.append("Liquidity removal pattern")

    level = "HIGH" if score >= 70 else "MEDIUM" if score >= 40 else "LOW"
    return {"risk_score": score, "risk_level": level, "issues": issues}
