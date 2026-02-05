from typing import Optional
from sqlalchemy import String, Integer, ForeignKey, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.models.base import Base
from app.core.utils import generate_uuid

class QuestionBank(Base):
    __tablename__ = "question_bank"

    id: Mapped[str] = mapped_column(String, primary_key=True, default=generate_uuid)
    name: Mapped[Optional[str]] = mapped_column(String, nullable=True) # Sometimes used for UserID in legacy?
    problem: Mapped[str] = mapped_column(Text)
    options: Mapped[str] = mapped_column(Text) # JSON or delimited string
    answer: Mapped[int] = mapped_column(Integer)
    difficulty: Mapped[int] = mapped_column(Integer, default=0) # 0: Easy, 1: Medium, 2: Hard
    type: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    enable: Mapped[int] = mapped_column(Integer, default=1)
    
    user_id: Mapped[Optional[str]] = mapped_column(ForeignKey("users.id"), nullable=True)
    creator: Mapped[Optional["User"]] = relationship(back_populates="questions")
