from typing import Optional
from pydantic import BaseModel

class QuestionBankBase(BaseModel):
    name: Optional[str] = None
    problem: str
    options: str
    answer: int
    difficulty: int = 0
    type: Optional[str] = None
    enable: int = 1

class QuestionBankCreate(QuestionBankBase):
    pass

class QuestionBankUpdate(QuestionBankBase):
    id: str

class QuestionBankResponse(QuestionBankBase):
    id: str

    class Config:
        from_attributes = True
