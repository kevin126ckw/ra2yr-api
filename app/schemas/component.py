from typing import Optional
from pydantic import BaseModel

class ComponentBase(BaseModel):
    name: str
    author: Optional[str] = None
    description: Optional[str] = None
    tags: Optional[str] = None
    type: int
    version: Optional[str] = None
    uploadUser: Optional[str] = None

class ComponentCreate(ComponentBase):
    pass

class ComponentUpdate(ComponentBase):
    id: str
    file: Optional[str] = None # When updating metadata only, file might not change, but upload API handles file separately

class ComponentResponse(ComponentBase):
    id: str
    file: str
    size: int
    hash: Optional[str] = None
    uploadTime: str
    passTime: Optional[str] = None
    uploadUserName: Optional[str] = None # Computed field
    typeName: Optional[str] = None # Computed field
    downCount: int

    class Config:
        from_attributes = True
