import asyncio
from typing import Callable, Optional

from web3 import Web3

from backend.config import BSC_RPC_URL


class BlockchainListener:
    def __init__(self, on_contract: Optional[Callable[[str], None]] = None) -> None:
        self.web3 = Web3(Web3.HTTPProvider(BSC_RPC_URL))
        self._running = False
        self.on_contract = on_contract

    async def run(self) -> None:
        self._running = True
        last_block = None
        while self._running:
            try:
                latest = self.web3.eth.block_number
                if last_block is None:
                    last_block = latest
                if latest > last_block:
                    for number in range(last_block + 1, latest + 1):
                        block = self.web3.eth.get_block(number, full_transactions=False)
                        for tx_hash in block.get("transactions", []):
                            receipt = self.web3.eth.get_transaction_receipt(tx_hash)
                            contract_address = receipt.get("contractAddress")
                            if contract_address and self.on_contract:
                                self.on_contract(contract_address)
                    last_block = latest
            except Exception:
                await asyncio.sleep(3)
            await asyncio.sleep(3)

    def stop(self) -> None:
        self._running = False
