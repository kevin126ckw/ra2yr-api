from typing import Any
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.core import deps
from app.models.anno import Announcement
from app.schemas.common import ResResult

router = APIRouter()

@router.get("/getAnnoByType", response_model=ResResult[str])
async def get_anno(type: str, db: AsyncSession = Depends(deps.get_db)) -> Any:
    stmt = select(Announcement).where(Announcement.type == type)
    result = await db.execute(stmt)
    anno = result.scalars().first()
    
    if not anno:
        return ResResult(data="")
        
    return ResResult(data=anno.content, message="获取成功")
