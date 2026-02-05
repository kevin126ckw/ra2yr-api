from typing import Optional, List
from sqlalchemy import String, Integer, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.models.base import Base
from app.core.utils import generate_uuid

class User(Base):
    __tablename__ = "users"

    id: Mapped[str] = mapped_column(String, primary_key=True, default=generate_uuid)
    username: Mapped[str] = mapped_column(String, unique=True, index=True)
    password: Mapped[str] = mapped_column(String)
    email: Mapped[str] = mapped_column(String, unique=True, index=True)
    role: Mapped[str] = mapped_column(String, default="user") # user, admin, creator
    tag: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    side: Mapped[int] = mapped_column(Integer, default=3) # 0: Soviet, 1: Allied, 2: Yuri, 3: Neutral
    badge: Mapped[Optional[str]] = mapped_column(String, nullable=True) # Equipped Badge ID
    mac: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    exp: Mapped[int] = mapped_column(Integer, default=0)
    
    # Relationships
    components: Mapped[List["Component"]] = relationship(back_populates="uploader")
    questions: Mapped[List["QuestionBank"]] = relationship(back_populates="creator")

class Badge(Base):
    __tablename__ = "badges"

    id: Mapped[str] = mapped_column(String, primary_key=True, default=generate_uuid)
    name: Mapped[str] = mapped_column(String)
    # Add other fields if necessary, e.g., image path, required level
    required_level: Mapped[int] = mapped_column(Integer, default=0)
    image_path: Mapped[Optional[str]] = mapped_column(String, nullable=True)
