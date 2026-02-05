from typing import Any, List, Optional
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, desc

from app.core import deps
from app.models.updater import UpdaterServer, UpdaterInfo
from app.schemas.common import ResResult
from app.schemas.updater import UpdaterServerResponse, UpdaterInfoResponse

router = APIRouter()

@router.get("/updaterServer/getAllUpdaterServer", response_model=ResResult[List[UpdaterServerResponse]])
async def get_servers(db: AsyncSession = Depends(deps.get_db)) -> Any:
    stmt = select(UpdaterServer).order_by(UpdaterServer.priority.desc())
    result = await db.execute(stmt)
    servers = result.scalars().all()
    return ResResult(data=[UpdaterServerResponse.model_validate(s) for s in servers])

@router.get("/updater/getNewLatestInfoByBaseVersion", response_model=ResResult[UpdaterInfoResponse])
async def get_latest_version(
    type: int = 0, # 0: Stable, 1: Insiders
    baseVersion: str = "0.0.0",
    db: AsyncSession = Depends(deps.get_db)
) -> Any:
    channel = "insiders" if type == 1 else "stable"
    stmt = select(UpdaterInfo).where(UpdaterInfo.channel == channel).order_by(UpdaterInfo.updateTime.desc())
    result = await db.execute(stmt)
    info = result.scalars().first()
    
    if not info:
        return ResResult(code="404", message="No update info found")
        
    return ResResult(data=UpdaterInfoResponse.model_validate(info))
