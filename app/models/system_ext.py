from typing import Optional
from sqlalchemy import String, DateTime
from sqlalchemy.orm import Mapped, mapped_column
from app.models.base import Base
from app.core.utils import generate_uuid
from datetime import datetime

class BanList(Base):
    __tablename__ = "ban_list"

    id: Mapped[str] = mapped_column(String, primary_key=True, default=generate_uuid)
    mac: Mapped[str] = mapped_column(String, unique=True, index=True)
    reason: Mapped[str] = mapped_column(String, default="Violation of rules")
    expire_time: Mapped[Optional[str]] = mapped_column(String, nullable=True) # ISO format string for simplicity
    create_time: Mapped[str] = mapped_column(String, default=lambda: datetime.now().isoformat())

class OnlineUser(Base):
    __tablename__ = "online_users"

    id: Mapped[str] = mapped_column(String, primary_key=True, default=generate_uuid)
    username: Mapped[str] = mapped_column(String)
    mac: Mapped[str] = mapped_column(String)
    login_time: Mapped[str] = mapped_column(String, default=lambda: datetime.now().isoformat())
