from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import FileResponse
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from pathlib import Path

from app.core import deps
from app.models.custom_map import CustomMap

router = APIRouter()

@router.get("/Custom_Map/{filename}")
async def client_download_map(filename: str, db: AsyncSession = Depends(deps.get_db)):
    """
    Client specific endpoint to download maps by SHA1.
    Path: /Client/Custom_Map/{sha}.map
    """
    if not filename.lower().endswith(".map"):
        raise HTTPException(status_code=400, detail="Invalid file extension")
    
    # Extract SHA1 from filename (remove .map)
    sha1 = filename[:-4]
    
    # Query Database
    stmt = select(CustomMap).where(CustomMap.sha1 == sha1)
    result = await db.execute(stmt)
    map_obj = result.scalars().first()
    
    if map_obj:
        file_path = Path(map_obj.file_path)
        if file_path.exists():
            return FileResponse(
                path=file_path, 
                filename=filename, 
                media_type="application/octet-stream"
            )
            
    raise HTTPException(status_code=404, detail="Map not found")
