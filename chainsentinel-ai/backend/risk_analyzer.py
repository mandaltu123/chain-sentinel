from typing import Dict, List, Tuple


def _extract_ascii_strings(bytecode_hex: str) -> str:
    cleaned = bytecode_hex[2:] if bytecode_hex.startswith("0x") else bytecode_hex
    try:
        raw = bytes.fromhex(cleaned)
    except ValueError:
        return ""
    text = "".join(chr(b) if 32 <= b <= 126 else " " for b in raw)
    return " ".join(text.split())


def analyze_contract(bytecode_hex: str) -> Dict:
    issues: List[str] = []
    score = 0

    ascii_text = _extract_ascii_strings(bytecode_hex).lower()

    rules: List[Tuple[str, List[str], int]] = [
        ("Unlimited token minting", ["mint", "owner"], 30),
        ("Blacklist functions detected", ["blacklist", "deny", "block"], 20),
        ("Liquidity withdrawal patterns", ["liquidity", "withdraw", "remove"], 20),
        ("Suspicious function names", ["settax", "setfee", "exclude", "pause"], 15),
        ("Large mint events", ["mint", "airdrop"], 15),
        ("Owner privileged transfer", ["owner", "transfer"], 10),
    ]

    for label, keywords, points in rules:
        if all(keyword in ascii_text for keyword in keywords):
            issues.append(label)
            score += points

    score = min(score, 100)
    if score >= 60:
        level = "HIGH"
    elif score >= 30:
        level = "MEDIUM"
    else:
        level = "LOW"

    return {"risk_score": score, "risk_level": level, "issues": issues}
