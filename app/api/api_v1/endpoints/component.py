import os
import shutil
import hashlib
from typing import Any, List
from fastapi import APIRouter, Depends, UploadFile, File, Form, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, delete

from app.core import deps
from app.core.deps import get_current_user
from app.models.user import User
from app.models.component import Component
from app.schemas.common import ResResult
from app.schemas.component import ComponentResponse

router = APIRouter()
UPLOAD_DIR = "static/uploads"

def calculate_hash(file_path: str) -> str:
    sha256_hash = hashlib.sha256()
    with open(file_path, "rb") as f:
        for byte_block in iter(lambda: f.read(4096), b""):
            sha256_hash.update(byte_block)
    return sha256_hash.hexdigest()

@router.get("/getAllComponent", response_model=ResResult[List[ComponentResponse]])
async def get_all_components(id: str, db: AsyncSession = Depends(deps.get_db)) -> Any:
    stmt = select(Component).where(Component.uploadUser == id)
    result = await db.execute(stmt)
    components = result.scalars().all()
    return ResResult(data=[ComponentResponse.model_validate(c) for c in components])

@router.post("/addComponent", response_model=ResResult[bool])
async def add_component(
    name: str = Form(...),
    author: str = Form(None),
    description: str = Form(None),
    tags: str = Form(None),
    type: int = Form(...),
    version: str = Form(None),
    uploadUser: str = Form(...),
    file: UploadFile = File(...),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(deps.get_db)
) -> Any:
    # Save file
    file_path = os.path.join(UPLOAD_DIR, file.filename)
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    
    file_hash = calculate_hash(file_path)
    file_size = os.path.getsize(file_path)
    
    component = Component(
        name=name,
        author=author,
        description=description,
        tags=tags,
        type=type,
        version=version,
        uploadUser=current_user.id, # Force verify against token or use Form? Safe to use token.
        file=file.filename, # Store filename or relative path
        size=file_size,
        hash=file_hash
    )
    db.add(component)
    await db.commit()
    return ResResult(data=True)

@router.post("/updComponent", response_model=ResResult[bool])
async def update_component(
    id: str = Form(...),
    name: str = Form(...),
    author: str = Form(None),
    description: str = Form(None),
    tags: str = Form(None),
    type: int = Form(...),
    version: str = Form(None),
    file: UploadFile = File(None),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(deps.get_db)
) -> Any:
    stmt = select(Component).where(Component.id == id)
    result = await db.execute(stmt)
    component = result.scalars().first()
    if not component:
        return ResResult(code="404", message="Component not found", data=False)
    
    if component.uploadUser != current_user.id and current_user.role != "admin":
         return ResResult(code="403", message="Not authorized", data=False)

    component.name = name
    component.author = author
    component.description = description
    component.tags = tags
    component.type = type
    component.version = version
    
    if file:
        file_path = os.path.join(UPLOAD_DIR, file.filename)
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        component.file = file.filename
        component.hash = calculate_hash(file_path)
        component.size = os.path.getsize(file_path)
    
    await db.commit()
    return ResResult(data=True)

@router.post("/delComponent", response_model=ResResult[bool])
async def delete_component(
    # The doc says it sends Component object, but usually ID is enough. 
    # Assuming Body with ID.
    component_in: ComponentResponse, 
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(deps.get_db)
) -> Any:
    stmt = select(Component).where(Component.id == component_in.id)
    result = await db.execute(stmt)
    component = result.scalars().first()
    if not component:
        return ResResult(code="404", message="Not found", data=False)
        
    if component.uploadUser != current_user.id and current_user.role != "admin":
         return ResResult(code="403", message="Not authorized", data=False)
         
    await db.delete(component)
    await db.commit()
    return ResResult(data=True)
