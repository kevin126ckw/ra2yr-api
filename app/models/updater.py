from typing import Optional
from sqlalchemy import String, Integer, Text
from sqlalchemy.orm import Mapped, mapped_column
from app.models.base import Base
from app.core.utils import generate_uuid
from datetime import datetime

class UpdaterServer(Base):
    __tablename__ = "updater_servers"

    id: Mapped[str] = mapped_column(String, primary_key=True, default=generate_uuid)
    type: Mapped[int] = mapped_column(Integer, default=0)
    name: Mapped[str] = mapped_column(String)
    location: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    url: Mapped[str] = mapped_column(String)
    priority: Mapped[int] = mapped_column(Integer, default=0)

class UpdaterInfo(Base):
    __tablename__ = "updater_info"

    id: Mapped[str] = mapped_column(String, primary_key=True, default=generate_uuid)
    version: Mapped[str] = mapped_column(String) # Removed unique=True to allow same version in different channels
    file: Mapped[Optional[str]] = mapped_column(String, nullable=True) # Changed to Optional
    hash: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    size: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    log: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    channel: Mapped[str] = mapped_column(String, default="stable") # stable, insiders
    updateTime: Mapped[str] = mapped_column(String, default=lambda: datetime.now().isoformat())
