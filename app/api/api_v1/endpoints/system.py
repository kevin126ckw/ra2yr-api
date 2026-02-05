import os
from typing import Any
from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import FileResponse
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.core import deps
from app.models.system import SystemConfig
from app.schemas.common import ResResult

router = APIRouter()
FLAGS_DIR = "static/flags"

@router.get("/dict/getValue", response_model=ResResult[str])
async def get_config_value(
    section: str, 
    key: str, 
    db: AsyncSession = Depends(deps.get_db)
) -> Any:
    stmt = select(SystemConfig).where(
        (SystemConfig.section == section) & (SystemConfig.key == key)
    )
    result = await db.execute(stmt)
    config = result.scalars().first()
    
    if not config:
        return ResResult(data="")
        
    return ResResult(data=config.value)

@router.get("/flags/{countryCode}.png")
async def get_flag(countryCode: str):
    file_path = os.path.join(FLAGS_DIR, f"{countryCode}.png")
    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="Flag not found")
    return FileResponse(file_path)
