import os

BSC_RPC_URL = os.getenv("BSC_RPC_URL", "https://bsc-dataseed.binance.org")
REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379/0")
SQLITE_PATH = os.getenv("SQLITE_PATH", "./alerts.db")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")

LISTENER_POLL_INTERVAL = float(os.getenv("LISTENER_POLL_INTERVAL", "3.0"))
MAX_ALERTS = int(os.getenv("MAX_ALERTS", "500"))

APP_NAME = os.getenv("APP_NAME", "ChainSentinel AI")
