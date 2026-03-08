import os

APP_NAME = os.getenv("APP_NAME", "ChainSentinel AI")
API_HOST = os.getenv("API_HOST", "0.0.0.0")
API_PORT = int(os.getenv("API_PORT", "8010"))

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql+asyncpg://chainsentinel:chainsentinel@localhost:5432/chainsentinel",
)
REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379/0")

BSC_RPC_URL = os.getenv("BSC_RPC_URL", "https://bsc-dataseed.binance.org")
ENABLE_BLOCKCHAIN_LISTENER = os.getenv("ENABLE_BLOCKCHAIN_LISTENER", "false").lower() == "true"

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")

JWT_SECRET = os.getenv("JWT_SECRET", "dev_secret_change_me")
JWT_ALGORITHM = "HS256"
JWT_EXPIRE_MINUTES = int(os.getenv("JWT_EXPIRE_MINUTES", "720"))
