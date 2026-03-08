import random
from typing import Dict, List


def simulate_rug_pull() -> Dict:
    return {
        "alerts": [
            {
                "alert_type": "Malicious Contract",
                "subject": "0xRUGPULLTOKEN",
                "contract_address": "0xRUGPULLTOKEN",
                "wallet_address": "",
                "risk_score": 92,
                "risk_level": "HIGH",
                "severity": "CRITICAL",
                "summary": "Rug pull signals detected",
                "details": "Owner can mint, liquidity withdrawn, and dev wallet sold large supply.",
            },
            {
                "alert_type": "High Risk Wallet",
                "subject": "0xDEVWALLET",
                "contract_address": "",
                "wallet_address": "0xDEVWALLET",
                "risk_score": 85,
                "risk_level": "HIGH",
                "severity": "HIGH",
                "summary": "Dev wallet risk",
                "details": "Wallet removed liquidity and sold majority of supply.",
            },
            {
                "alert_type": "Attack Prediction Warning",
                "subject": "0xRUGPULLTOKEN",
                "contract_address": "0xRUGPULLTOKEN",
                "wallet_address": "",
                "risk_score": 88,
                "risk_level": "HIGH",
                "severity": "HIGH",
                "summary": "Early warning",
                "details": "Predictive engine flagged rug pull signals.",
            },
        ]
    }


def simulate_malicious_contract() -> Dict:
    return {
        "alerts": [
            {
                "alert_type": "Malicious Contract",
                "subject": "0xMALICIOUS",
                "contract_address": "0xMALICIOUS",
                "wallet_address": "",
                "risk_score": 80,
                "risk_level": "HIGH",
                "severity": "HIGH",
                "summary": "Malicious contract detected",
                "details": "Mint, blacklist, and liquidity withdrawal functions present.",
            }
        ]
    }


def simulate_scam_network() -> Dict:
    wallets = [f"0xSCAM{idx:02x}" for idx in range(1, 6)]
    return {
        "clusters": [wallets],
        "alerts": [
            {
                "alert_type": "Scam Wallet Network",
                "subject": "cluster-1",
                "contract_address": "",
                "wallet_address": wallets[0],
                "risk_score": 75,
                "risk_level": "HIGH",
                "severity": "HIGH",
                "summary": "Scam wallet cluster",
                "details": "Multiple wallets coordinating interactions with scam contract.",
            }
        ],
    }


def simulate_mev_attack() -> Dict:
    return {
        "sequence": ["attacker_buy", "victim_buy", "attacker_sell"],
        "alerts": [
            {
                "alert_type": "MEV Sandwich Attack",
                "subject": "tx-seq-1",
                "contract_address": "",
                "wallet_address": "",
                "risk_score": 70,
                "risk_level": "HIGH",
                "severity": "HIGH",
                "summary": "MEV Sandwich Attack Detected",
                "details": "Attacker buy -> victim buy -> attacker sell sequence.",
            }
        ],
    }


def simulate_predictive_attack() -> Dict:
    return {
        "alerts": [
            {
                "alert_type": "Attack Prediction Warning",
                "subject": "0xPREDICTIVE",
                "contract_address": "0xPREDICTIVE",
                "wallet_address": "",
                "risk_score": 78,
                "risk_level": "HIGH",
                "severity": "HIGH",
                "summary": "Predictive attack warning",
                "details": "High liquidity concentration and mint enabled.",
            }
        ]
    }


def run_simulation(name: str) -> Dict:
    scenarios = {
        "rugpull": simulate_rug_pull,
        "malicious_contract": simulate_malicious_contract,
        "scam_network": simulate_scam_network,
        "mev_sandwich": simulate_mev_attack,
        "predictive_attack": simulate_predictive_attack,
    }
    if name not in scenarios:
        return {"error": "Unknown simulation"}
    return scenarios[name]()
