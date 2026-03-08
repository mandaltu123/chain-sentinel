from typing import Dict, List

from web3 import Web3


def extract_contract_creations(web3: Web3, block: Dict) -> List[Dict]:
    creations = []
    for tx_hash in block.get("transactions", []):
        try:
            receipt = web3.eth.get_transaction_receipt(tx_hash)
        except Exception:
            continue
        contract_address = receipt.get("contractAddress")
        if contract_address:
            creations.append(
                {
                    "tx_hash": tx_hash.hex() if hasattr(tx_hash, "hex") else str(tx_hash),
                    "contract_address": contract_address,
                }
            )
    return creations
