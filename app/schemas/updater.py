from typing import Optional
from pydantic import BaseModel

class UpdaterServerBase(BaseModel):
    type: int
    name: str
    location: Optional[str] = None
    url: str
    priority: int

class UpdaterServerResponse(UpdaterServerBase):
    id: str

    class Config:
        from_attributes = True

class UpdaterInfoResponse(BaseModel):
    id: str
    version: str
    file: Optional[str] = None
    hash: Optional[str] = None
    size: Optional[str] = None
    log: Optional[str] = None
    channel: str
    updateTime: str

    class Config:
        from_attributes = True
