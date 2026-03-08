from dataclasses import dataclass
from typing import Dict, List, Tuple

import numpy as np
from sklearn.linear_model import LogisticRegression


@dataclass
class ContractFeatures:
    owner_only: int
    mint: int
    blacklist: int
    liquidity_withdrawal: int
    transfer_restriction: int


class ContractRiskModel:
    def __init__(self) -> None:
        self.model = LogisticRegression()
        self._trained = False

    def train(self) -> None:
        # Synthetic training data for demo purposes
        X = np.array(
            [
                [1, 1, 1, 1, 1],
                [1, 1, 0, 1, 1],
                [1, 0, 0, 0, 0],
                [0, 0, 0, 0, 0],
                [1, 1, 1, 0, 0],
                [0, 1, 0, 1, 0],
                [0, 0, 1, 0, 1],
                [1, 0, 0, 1, 0],
            ]
        )
        y = np.array([1, 1, 0, 0, 1, 1, 1, 1])
        self.model.fit(X, y)
        self._trained = True

    def predict(self, features: ContractFeatures) -> Tuple[int, List[str]]:
        if not self._trained:
            self.train()

        feature_vector = np.array(
            [
                features.owner_only,
                features.mint,
                features.blacklist,
                features.liquidity_withdrawal,
                features.transfer_restriction,
            ]
        ).reshape(1, -1)

        probability = float(self.model.predict_proba(feature_vector)[0][1])
        score = int(min(max(probability * 100, 0), 100))

        flags = []
        if features.mint:
            flags.append("Unlimited mint")
        if features.blacklist:
            flags.append("Blacklist capability")
        if features.liquidity_withdrawal:
            flags.append("Liquidity withdrawal")
        if features.transfer_restriction:
            flags.append("Transfer restrictions")
        if features.owner_only:
            flags.append("Owner-only controls")

        return score, flags


def extract_contract_features(bytecode_text: str) -> ContractFeatures:
    text = bytecode_text.lower()
    return ContractFeatures(
        owner_only=int("owner" in text),
        mint=int("mint" in text),
        blacklist=int("blacklist" in text or "deny" in text),
        liquidity_withdrawal=int("liquidity" in text and "withdraw" in text),
        transfer_restriction=int("pause" in text or "freeze" in text or "restrict" in text),
    )
