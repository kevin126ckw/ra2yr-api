import asyncio
import logging
from app.core.db import AsyncSessionLocal
from app.models import User, SystemConfig
from app.core.security import get_password_hash
from sqlalchemy import select

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

async def init_db():
    async with AsyncSessionLocal() as session:
        # Check if admin exists
        result = await session.execute(select(User).where(User.username == "admin"))
        user = result.scalars().first()
        
        if not user:
            logger.info("Creating admin user...")
            admin_user = User(
                username="admin",
                email="admin@example.com",
                password=get_password_hash("admin123"),
                role="admin",
                side=3
            )
            session.add(admin_user)
            
        # Init System Config
        configs = [
            SystemConfig(section="user", key="side", value="Soviet,Allied,Yuri"),
            SystemConfig(section="component", key="type", value="Map,Mission,Mod"),
        ]
        
        for conf in configs:
            result = await session.execute(
                select(SystemConfig).where(
                    (SystemConfig.section == conf.section) & (SystemConfig.key == conf.key)
                )
            )
            if not result.scalars().first():
                session.add(conf)
        
        await session.commit()
        logger.info("Initialization complete.")

if __name__ == "__main__":
    asyncio.run(init_db())
