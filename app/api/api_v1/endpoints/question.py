from typing import Any, List
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.core import deps
from app.core.deps import get_current_user
from app.models.user import User
from app.models.question import QuestionBank
from app.schemas.common import ResResult
from app.schemas.question import QuestionBankResponse, QuestionBankCreate, QuestionBankUpdate

router = APIRouter()

@router.get("/getQuestionBankByUserID", response_model=ResResult[List[QuestionBankResponse]])
async def get_questions(id: str, db: AsyncSession = Depends(deps.get_db)) -> Any:
    # id param is userId
    stmt = select(QuestionBank).where(QuestionBank.user_id == id)
    result = await db.execute(stmt)
    questions = result.scalars().all()
    return ResResult(data=[QuestionBankResponse.model_validate(q) for q in questions])

@router.post("/addQuestionBank", response_model=ResResult[bool])
async def add_question(
    question_in: QuestionBankCreate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(deps.get_db)
) -> Any:
    question = QuestionBank(
        name=question_in.name,
        problem=question_in.problem,
        options=question_in.options,
        answer=question_in.answer,
        difficulty=question_in.difficulty,
        type=question_in.type,
        enable=question_in.enable,
        user_id=current_user.id
    )
    db.add(question)
    await db.commit()
    return ResResult(data=True)

@router.post("/updQuestionBank", response_model=ResResult[bool])
async def update_question(
    question_in: QuestionBankUpdate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(deps.get_db)
) -> Any:
    stmt = select(QuestionBank).where(QuestionBank.id == question_in.id)
    result = await db.execute(stmt)
    question = result.scalars().first()
    if not question:
        return ResResult(code="404", message="Not found", data=False)
    
    if question.user_id != current_user.id and current_user.role != "admin":
        return ResResult(code="403", message="Not authorized", data=False)
        
    question.problem = question_in.problem
    question.options = question_in.options
    question.answer = question_in.answer
    question.difficulty = question_in.difficulty
    question.type = question_in.type
    question.enable = question_in.enable
    
    await db.commit()
    return ResResult(data=True)

@router.post("/delQuestionBank", response_model=ResResult[bool])
async def delete_question(
    question_in: QuestionBankUpdate, # Assuming update schema has ID
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(deps.get_db)
) -> Any:
    stmt = select(QuestionBank).where(QuestionBank.id == question_in.id)
    result = await db.execute(stmt)
    question = result.scalars().first()
    if not question:
        return ResResult(code="404", message="Not found", data=False)
        
    if question.user_id != current_user.id and current_user.role != "admin":
        return ResResult(code="403", message="Not authorized", data=False)
        
    await db.delete(question)
    await db.commit()
    return ResResult(data=True)
