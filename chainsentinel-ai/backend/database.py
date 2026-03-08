import json
import time
from typing import Any, Dict, List, Optional

import aiosqlite

try:
    import redis.asyncio as redis_async
except Exception:  # pragma: no cover - optional dependency
    redis_async = None

from .config import MAX_ALERTS, REDIS_URL, SQLITE_PATH


class AlertStore:
    def __init__(self) -> None:
        self._redis = None
        self._sqlite_path = SQLITE_PATH

    async def init(self) -> None:
        if redis_async is not None:
            try:
                self._redis = redis_async.from_url(REDIS_URL, decode_responses=True)
                await self._redis.ping()
                return
            except Exception:
                self._redis = None
        await self._init_sqlite()

    async def _init_sqlite(self) -> None:
        async with aiosqlite.connect(self._sqlite_path) as db:
            await db.execute(
                """
                CREATE TABLE IF NOT EXISTS alerts (
                    id TEXT PRIMARY KEY,
                    contract TEXT,
                    risk_score INTEGER,
                    risk_level TEXT,
                    issues TEXT,
                    explanation TEXT,
                    tx_hash TEXT,
                    created_at REAL
                )
                """
            )
            await db.commit()

    async def add_alert(self, alert: Dict[str, Any]) -> None:
        alert = dict(alert)
        alert.setdefault("created_at", time.time())
        if self._redis is not None:
            await self._redis.lpush("alerts", json.dumps(alert))
            await self._redis.ltrim("alerts", 0, MAX_ALERTS - 1)
            return

        async with aiosqlite.connect(self._sqlite_path) as db:
            await db.execute(
                """
                INSERT OR REPLACE INTO alerts
                (id, contract, risk_score, risk_level, issues, explanation, tx_hash, created_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    alert.get("id"),
                    alert.get("contract"),
                    alert.get("risk_score"),
                    alert.get("risk_level"),
                    json.dumps(alert.get("issues", [])),
                    alert.get("explanation"),
                    alert.get("tx_hash"),
                    alert.get("created_at"),
                ),
            )
            await db.commit()

    async def list_alerts(self, limit: int = 50) -> List[Dict[str, Any]]:
        if self._redis is not None:
            items = await self._redis.lrange("alerts", 0, limit - 1)
            return [json.loads(item) for item in items]

        async with aiosqlite.connect(self._sqlite_path) as db:
            cursor = await db.execute(
                """
                SELECT id, contract, risk_score, risk_level, issues, explanation, tx_hash, created_at
                FROM alerts
                ORDER BY created_at DESC
                LIMIT ?
                """,
                (limit,),
            )
            rows = await cursor.fetchall()
        alerts = []
        for row in rows:
            alerts.append(
                {
                    "id": row[0],
                    "contract": row[1],
                    "risk_score": row[2],
                    "risk_level": row[3],
                    "issues": json.loads(row[4] or "[]"),
                    "explanation": row[5],
                    "tx_hash": row[6],
                    "created_at": row[7],
                }
            )
        return alerts

    async def get_alert_by_contract(self, contract: str) -> Optional[Dict[str, Any]]:
        if self._redis is not None:
            items = await self._redis.lrange("alerts", 0, MAX_ALERTS - 1)
            for item in items:
                parsed = json.loads(item)
                if parsed.get("contract", "").lower() == contract.lower():
                    return parsed
            return None

        async with aiosqlite.connect(self._sqlite_path) as db:
            cursor = await db.execute(
                """
                SELECT id, contract, risk_score, risk_level, issues, explanation, tx_hash, created_at
                FROM alerts
                WHERE lower(contract) = lower(?)
                ORDER BY created_at DESC
                LIMIT 1
                """,
                (contract,),
            )
            row = await cursor.fetchone()
        if row is None:
            return None
        return {
            "id": row[0],
            "contract": row[1],
            "risk_score": row[2],
            "risk_level": row[3],
            "issues": json.loads(row[4] or "[]"),
            "explanation": row[5],
            "tx_hash": row[6],
            "created_at": row[7],
        }


alert_store = AlertStore()
