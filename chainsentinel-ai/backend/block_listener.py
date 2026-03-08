import asyncio
import time
import uuid
from typing import Optional

from web3 import Web3

from .ai_explainer import generate_explanation
from .config import BSC_RPC_URL, LISTENER_POLL_INTERVAL
from .contract_detector import extract_contract_creations
from .contract_fetcher import fetch_contract_bytecode
from .database import alert_store
from .risk_analyzer import analyze_contract


class BlockListener:
    def __init__(self, web3: Optional[Web3] = None) -> None:
        self.web3 = web3 or Web3(Web3.HTTPProvider(BSC_RPC_URL))
        self._running = False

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
                        await self._process_block(number)
                    last_block = latest
            except Exception:
                await asyncio.sleep(LISTENER_POLL_INTERVAL)
            await asyncio.sleep(LISTENER_POLL_INTERVAL)

    async def _process_block(self, number: int) -> None:
        block = self.web3.eth.get_block(number, full_transactions=False)
        creations = extract_contract_creations(self.web3, block)
        for creation in creations:
            contract_address = creation["contract_address"]
            bytecode = fetch_contract_bytecode(self.web3, contract_address)
            if not bytecode:
                continue
            analysis = analyze_contract(bytecode)
            explanation = await generate_explanation(
                analysis["issues"], analysis["risk_level"]
            )
            alert = {
                "id": str(uuid.uuid4()),
                "contract": contract_address,
                "risk_score": analysis["risk_score"],
                "risk_level": analysis["risk_level"],
                "issues": analysis["issues"],
                "explanation": explanation,
                "tx_hash": creation.get("tx_hash"),
                "created_at": time.time(),
            }
            await alert_store.add_alert(alert)

    def stop(self) -> None:
        self._running = False


if __name__ == "__main__":
    async def _main() -> None:
        await alert_store.init()
        listener = BlockListener()
        await listener.run()

    asyncio.run(_main())
