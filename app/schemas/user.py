from typing import Optional, List
from pydantic import BaseModel, EmailStr

class UserBase(BaseModel):
    username: Optional[str] = None
    email: Optional[str] = None
    role: Optional[str] = "user"
    tag: Optional[str] = None
    side: Optional[int] = 3
    badge: Optional[str] = None
    mac: Optional[str] = None
    exp: Optional[int] = 0

class UserCreate(UserBase):
    username: str
    password: str
    email: EmailStr

class UserUpdate(UserBase):
    id: str
    password: Optional[str] = None

class OnlineUserCreate(BaseModel):
    username: str
    mac: str

class UserResponse(UserBase):
    id: str

    class Config:
        from_attributes = True

class LoginDto(BaseModel):
    name: str
    pwd: str

class TokenVo(BaseModel):
    access_token: str
    user: UserResponse

class ChangePwdDto(BaseModel):
    id: str
    oldPwd: str
    newPwd: str

class BadgeDto(BaseModel):
    userId: str
    badgeId: str

class Badge(BaseModel):
    id: str
    name: str
    # Add other fields if needed

class BadgeVo(BaseModel):
    badgeName: Optional[str] = None
    level: int = 0
    exp: int = 0
    nextLevelExp: int = 100
    canUseBadges: List[Badge] = []
