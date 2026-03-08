import asyncio

from sqlalchemy.ext.asyncio import AsyncEngine

from .models import Base
from .session import engine


async def init_models(db_engine: AsyncEngine) -> None:
    async with db_engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


def main() -> None:
    asyncio.run(init_models(engine))


if __name__ == "__main__":
    main()
