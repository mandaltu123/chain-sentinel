from typing import Optional

from web3 import Web3


def fetch_contract_bytecode(web3: Web3, address: str) -> Optional[str]:
    try:
        checksum = web3.to_checksum_address(address)
        bytecode = web3.eth.get_code(checksum)
        if bytecode:
            return bytecode.hex()
        return None
    except Exception:
        return None
