from typing import List, Any
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from pydantic import BaseModel

from app.core import deps
from app.models.thanks import Thanks
from app.schemas.common import ResResult

router = APIRouter()

class ThanksResponse(BaseModel):
    content: str
    author: str
    
    class Config:
        from_attributes = True

@router.get("/getAllThanks", response_model=ResResult[List[ThanksResponse]])
async def get_all_thanks(db: AsyncSession = Depends(deps.get_db)) -> Any:
    stmt = select(Thanks).order_by(Thanks.priority.desc())
    result = await db.execute(stmt)
    thanks_list = result.scalars().all()
    
    return ResResult(data=[ThanksResponse.model_validate(t) for t in thanks_list], message="获取成功")
