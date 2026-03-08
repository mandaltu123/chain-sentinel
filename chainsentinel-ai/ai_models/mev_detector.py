from typing import Dict, List


def detect_sandwich(transfers: List[Dict]) -> Dict:
    # Basic pattern detection: attacker buy -> victim buy -> attacker sell
    pattern = [tx.get("role") for tx in transfers]
    detected = pattern == ["attacker_buy", "victim_buy", "attacker_sell"]
    return {
        "detected": detected,
        "pattern": pattern,
        "alert": "MEV Sandwich Attack Detected" if detected else "No MEV pattern",
    }
