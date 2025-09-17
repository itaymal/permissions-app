"""
User schemas
"""

from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import datetime


class UserBase(BaseModel):
    """Base user schema"""
    email: EmailStr
    full_name: str
    is_active: Optional[bool] = True


class UserCreate(UserBase):
    """User creation schema"""
    google_id: Optional[str] = None
    avatar_url: Optional[str] = None


class UserUpdate(BaseModel):
    """User update schema"""
    full_name: Optional[str] = None
    is_active: Optional[bool] = None
    avatar_url: Optional[str] = None


class UserLogin(BaseModel):
    """User login schema"""
    email: EmailStr
    password: str


class UserResponse(UserBase):
    """User response schema"""
    id: int
    google_id: Optional[str] = None
    avatar_url: Optional[str] = None
    is_admin: bool
    last_login: Optional[datetime] = None
    created_at: datetime
    groups: List[dict] = []
    roles: List[dict] = []
    
    class Config:
        orm_mode = True


class UserListResponse(BaseModel):
    """User list response schema"""
    users: List[UserResponse]
    total: int
    page: int
    size: int


class GroupBase(BaseModel):
    """Base group schema"""
    name: str
    description: Optional[str] = None
    is_active: Optional[bool] = True


class GroupCreate(GroupBase):
    """Group creation schema"""
    pass


class GroupUpdate(BaseModel):
    """Group update schema"""
    name: Optional[str] = None
    description: Optional[str] = None
    is_active: Optional[bool] = None


class GroupResponse(GroupBase):
    """Group response schema"""
    id: int
    created_at: datetime
    member_count: int = 0
    
    class Config:
        orm_mode = True
