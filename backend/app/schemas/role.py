"""
Role and Permission schemas
"""

from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime


class RoleBase(BaseModel):
    """Base role schema"""
    name: str
    description: Optional[str] = None
    is_active: Optional[bool] = True
    gcp_role_name: Optional[str] = None


class RoleCreate(RoleBase):
    """Role creation schema"""
    parent_role_id: Optional[int] = None
    permission_ids: Optional[List[int]] = []


class RoleUpdate(BaseModel):
    """Role update schema"""
    name: Optional[str] = None
    description: Optional[str] = None
    is_active: Optional[bool] = None
    gcp_role_name: Optional[str] = None
    parent_role_id: Optional[int] = None


class RoleResponse(RoleBase):
    """Role response schema"""
    id: int
    is_system_role: bool
    parent_role_id: Optional[int] = None
    created_at: datetime
    permissions: List[dict] = []
    child_roles: List[dict] = []
    
    class Config:
        orm_mode = True


class RoleListResponse(BaseModel):
    """Role list response schema"""
    roles: List[RoleResponse]
    total: int
    page: int
    size: int
