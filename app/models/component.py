from typing import Optional
from sqlalchemy import String, Integer, ForeignKey, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.models.base import Base
from app.core.utils import generate_uuid
from datetime import datetime

class Component(Base):
    __tablename__ = "components"

    id: Mapped[str] = mapped_column(String, primary_key=True, default=generate_uuid)
    name: Mapped[str] = mapped_column(String, index=True)
    author: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    type: Mapped[int] = mapped_column(Integer) # 0: Map, 1: Mission, 2: Mod, 3: MapPack, 4: Other
    tags: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    file: Mapped[str] = mapped_column(String) # File path or URL
    size: Mapped[int] = mapped_column(Integer, default=0)
    hash: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    
    uploadTime: Mapped[str] = mapped_column(String, default=lambda: datetime.now().isoformat())
    passTime: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    
    uploadUser: Mapped[str] = mapped_column(ForeignKey("users.id"))
    uploader: Mapped["User"] = relationship(back_populates="components")
    
    downCount: Mapped[int] = mapped_column(Integer, default=0)
    version: Mapped[Optional[str]] = mapped_column(String, nullable=True)
