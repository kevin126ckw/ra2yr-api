from datetime import datetime
from pydantic import BaseModel
from typing import Optional

class CustomMapBase(BaseModel):
    sha1: str
    file_name: str
    game_id: str
    file_size: int
    upload_time: datetime

class CustomMapCreate(CustomMapBase):
    file_path: str

class CustomMap(CustomMapBase):
    id: int
    class Config:
        from_attributes = True

class MapUploadResponse(BaseModel):
    sha1: str
