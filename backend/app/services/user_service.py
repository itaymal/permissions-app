"""
User service for business logic
"""

from typing import Optional, List, Tuple
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from sqlalchemy.orm import selectinload
from datetime import datetime

from ..models.user import User, Group
from ..schemas.user import UserCreate, UserUpdate


class UserService:
    """User service class"""
    
    def __init__(self, db: AsyncSession):
        self.db = db
    
    async def get_by_id(self, user_id: int) -> Optional[User]:
        """Get user by ID"""
        result = await self.db.execute(
            select(User)
            .options(selectinload(User.groups))
            .where(User.id == user_id)
        )
        return result.scalar_one_or_none()
    
    async def get_by_email(self, email: str) -> Optional[User]:
        """Get user by email"""
        result = await self.db.execute(
            select(User)
            .options(selectinload(User.groups))
            .where(User.email == email)
        )
        return result.scalar_one_or_none()
    
    async def get_by_google_id(self, google_id: str) -> Optional[User]:
        """Get user by Google ID"""
        result = await self.db.execute(
            select(User)
            .options(selectinload(User.groups))
            .where(User.google_id == google_id)
        )
        return result.scalar_one_or_none()
    
    async def get_or_create_google_user(self, google_data: dict) -> User:
        """Get or create user from Google OAuth data"""
        # Try to find existing user
        user = await self.get_by_google_id(google_data["google_id"])
        if user:
            # Update last login
            user.last_login = datetime.utcnow()
            await self.db.commit()
            return user
        
        # Try to find by email
        user = await self.get_by_email(google_data["email"])
        if user:
            # Link Google account
            user.google_id = google_data["google_id"]
            user.avatar_url = google_data.get("avatar_url")
            user.last_login = datetime.utcnow()
            await self.db.commit()
            return user
        
        # Create new user
        user = User(
            email=google_data["email"],
            full_name=google_data["full_name"],
            google_id=google_data["google_id"],
            avatar_url=google_data.get("avatar_url"),
            last_login=datetime.utcnow()
        )
        self.db.add(user)
        await self.db.commit()
        await self.db.refresh(user)
        return user
    
    async def create(self, user_data: UserCreate) -> User:
        """Create new user"""
        user = User(**user_data.dict())
        self.db.add(user)
        await self.db.commit()
        await self.db.refresh(user)
        return user
    
    async def update(self, user_id: int, user_data: UserUpdate) -> Optional[User]:
        """Update user"""
        user = await self.get_by_id(user_id)
        if not user:
            return None
        
        for field, value in user_data.dict(exclude_unset=True).items():
            setattr(user, field, value)
        
        await self.db.commit()
        await self.db.refresh(user)
        return user
    
    async def delete(self, user_id: int) -> bool:
        """Soft delete user"""
        user = await self.get_by_id(user_id)
        if not user:
            return False
        
        user.is_active = False
        await self.db.commit()
        return True
    
    async def get_all(
        self, 
        skip: int = 0, 
        limit: int = 100,
        search: Optional[str] = None,
        is_active: Optional[bool] = None
    ) -> Tuple[List, int]:
        """Get all users with pagination and filtering"""
        query = select(User).options(selectinload(User.groups))
        
        if search:
            query = query.where(
                User.full_name.ilike(f"%{search}%") | 
                User.email.ilike(f"%{search}%")
            )
        
        if is_active is not None:
            query = query.where(User.is_active == is_active)
        
        # Get total count
        count_query = select(func.count(User.id))
        if search:
            count_query = count_query.where(
                User.full_name.ilike(f"%{search}%") | 
                User.email.ilike(f"%{search}%")
            )
        if is_active is not None:
            count_query = count_query.where(User.is_active == is_active)
        
        total = await self.db.scalar(count_query)
        
        # Get users
        query = query.offset(skip).limit(limit).order_by(User.created_at.desc())
        result = await self.db.execute(query)
        users = result.scalars().all()
        
        return users, total
