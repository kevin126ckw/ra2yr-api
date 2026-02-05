from typing import Any, Optional
from fastapi import APIRouter, Depends, HTTPException, Body
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.core import deps, security
from app.core.deps import get_current_user
from app.models.user import User, Badge
from app.schemas.common import ResResult
from app.models.system_ext import BanList, OnlineUser
from app.schemas.user import (
    LoginDto, TokenVo, UserResponse, UserCreate, ChangePwdDto, 
    BadgeDto, BadgeVo, Badge as BadgeSchema, OnlineUserCreate
)

router = APIRouter()

@router.get("/checkBanUserByMac", response_model=ResResult[Optional[str]])
async def check_ban_user(mac: str, db: AsyncSession = Depends(deps.get_db)) -> Any:
    stmt = select(BanList).where(BanList.mac == mac)
    result = await db.execute(stmt)
    ban_record = result.scalars().first()
    
    if ban_record:
        # Check expire time if needed, assuming simple check for now or expire_time > now
        # If expire_time is None, it means permanent ban
        if ban_record.expire_time:
             # Simple string comparison or datetime parsing. 
             # Assuming ISO format, string compare works for standard ISO.
             from datetime import datetime
             try:
                 expire = datetime.fromisoformat(ban_record.expire_time)
                 if datetime.now() > expire:
                     return ResResult(data=None) # Expired
             except ValueError:
                 pass # Invalid format, assume valid ban
        
        return ResResult(data=f"Banned: {ban_record.reason}. Expires: {ban_record.expire_time or 'Never'}")
        
    return ResResult(data=None)

@router.post("/addOnlineUser", response_model=ResResult[bool])
async def add_online_user(user_in: OnlineUserCreate, db: AsyncSession = Depends(deps.get_db)) -> Any:
    # Check if user already online, update if so, else insert
    stmt = select(OnlineUser).where(OnlineUser.mac == user_in.mac)
    result = await db.execute(stmt)
    online_user = result.scalars().first()
    
    from datetime import datetime
    now_str = datetime.now().isoformat()
    
    if online_user:
        online_user.username = user_in.username
        online_user.login_time = now_str
    else:
        online_user = OnlineUser(
            username=user_in.username,
            mac=user_in.mac,
            login_time=now_str
        )
        db.add(online_user)
        
    await db.commit()
    return ResResult(data=True)

@router.post("/login", response_model=ResResult[TokenVo])
async def login(login_dto: LoginDto, db: AsyncSession = Depends(deps.get_db)) -> Any:
    # Check by username or email
    stmt = select(User).where(
        (User.username == login_dto.name) | (User.email == login_dto.name)
    )
    result = await db.execute(stmt)
    user = result.scalars().first()
    
    if not user or not security.verify_password(login_dto.pwd, user.password):
        return ResResult(code="401", message="Invalid credentials")
    
    access_token = security.create_access_token(user.id)
    return ResResult(data=TokenVo(
        access_token=access_token,
        user=UserResponse.model_validate(user)
    ))

@router.post("/loginByToken", response_model=ResResult[TokenVo])
async def login_by_token(
    token: str = Body(..., embed=True), # Check if client sends plain string or {"token": "..."}
    db: AsyncSession = Depends(deps.get_db)
) -> Any:
    # This endpoint seems to re-validate token and return user info
    # In API doc schema is just string. If Body is plain string, might need adjustment.
    # Assuming standard dependency usage for validation
    try:
        user = await deps.get_current_user(db=db, token=token)
        return ResResult(data=TokenVo(
            access_token=token,
            user=UserResponse.model_validate(user)
        ))
    except Exception:
         return ResResult(code="401", message="Invalid token")

@router.post("/register", response_model=ResResult[bool])
async def register(user_in: UserCreate, db: AsyncSession = Depends(deps.get_db)) -> Any:
    stmt = select(User).where(User.email == user_in.email)
    result = await db.execute(stmt)
    if result.scalars().first():
        return ResResult(code="400", message="Email already registered", data=False)
    
    stmt = select(User).where(User.username == user_in.username)
    result = await db.execute(stmt)
    if result.scalars().first():
        return ResResult(code="400", message="Username already taken", data=False)
    
    user = User(
        username=user_in.username,
        email=user_in.email,
        password=security.get_password_hash(user_in.password),
        side=user_in.side,
        role="user"
    )
    db.add(user)
    await db.commit()
    return ResResult(data=True)

@router.get("/getSignCode", response_model=ResResult[str])
async def get_sign_code(email: str) -> Any:
    # Mock sending email
    return ResResult(data="123456")

@router.get("/getResetCode", response_model=ResResult[str])
async def get_reset_code(email: str) -> Any:
    return ResResult(data="123456")

@router.post("/reset", response_model=ResResult[bool])
async def reset_password(user_in: UserCreate, db: AsyncSession = Depends(deps.get_db)) -> Any:
    # In reality, verify code here. For now, trust the call.
    stmt = select(User).where(User.email == user_in.email)
    result = await db.execute(stmt)
    user = result.scalars().first()
    if not user:
        return ResResult(code="404", message="User not found", data=False)
    
    user.password = security.get_password_hash(user_in.password)
    await db.commit()
    return ResResult(data=True)

@router.post("/changePassword", response_model=ResResult[bool])
async def change_password(
    pwd_dto: ChangePwdDto,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(deps.get_db)
) -> Any:
    if not security.verify_password(pwd_dto.oldPwd, current_user.password):
        return ResResult(code="400", message="Incorrect old password", data=False)
    
    current_user.password = security.get_password_hash(pwd_dto.newPwd)
    await db.commit()
    return ResResult(data=True)

@router.post("/editUser", response_model=ResResult[bool])
async def edit_user(
    user_in: UserCreate, # Using UserCreate schema but password optional handling needed? 
    # The doc says it sends User object.
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(deps.get_db)
) -> Any:
    # Map fields
    current_user.username = user_in.username
    if user_in.email:
        current_user.email = user_in.email
    current_user.side = user_in.side
    # Don't update password here usually, or handle separately
    
    await db.commit()
    return ResResult(data=True)

@router.get("/getUserExp", response_model=ResResult[BadgeVo])
async def get_user_exp(userId: str, db: AsyncSession = Depends(deps.get_db)) -> Any:
    stmt = select(User).where(User.id == userId)
    result = await db.execute(stmt)
    user = result.scalars().first()
    if not user:
        return ResResult(code="404", message="User not found")
    
    # Calculate Level/Exp logic mock
    level = user.exp // 100
    next_exp = (level + 1) * 100
    
    # Get all badges
    stmt_badges = select(Badge)
    result_badges = await db.execute(stmt_badges)
    badges = result_badges.scalars().all()
    
    return ResResult(data=BadgeVo(
        badgeName=user.badge, # Mock name or fetch
        level=level,
        exp=user.exp,
        nextLevelExp=next_exp,
        canUseBadges=[BadgeSchema(id=b.id, name=b.name) for b in badges]
    ))

@router.post("/updUserBadge", response_model=ResResult[bool])
async def update_user_badge(
    badge_dto: BadgeDto,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(deps.get_db)
) -> Any:
    current_user.badge = badge_dto.badgeId
    await db.commit()
    return ResResult(data=True)
