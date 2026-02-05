import asyncio
from app.core.db import AsyncSessionLocal
from app.models.updater import UpdaterInfo
from sqlalchemy import select

async def check_data():
    async with AsyncSessionLocal() as session:
        result = await session.execute(select(UpdaterInfo))
        infos = result.scalars().all()
        print(f"Total records: {len(infos)}")
        for info in infos:
            print(f"ID: {info.id}, Version: {info.version}, Channel: '{info.channel}'")

if __name__ == "__main__":
    asyncio.run(check_data())
