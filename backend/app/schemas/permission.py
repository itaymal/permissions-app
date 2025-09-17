"""
Permission schemas
"""

from pydantic import BaseModel
from typing import Optional, List, Dict, Any
from datetime import datetime


class PermissionBase(BaseModel):
    """Base permission schema"""
    name: str
    description: Optional[str] = None
    resource_type: str
    action: str
    resource_pattern: Optional[str] = None
    risk_level: Optional[str] = "low"


class PermissionCreate(PermissionBase):
    """Permission creation schema"""
    gcp_permission: Optional[str] = None
    gcp_resource_type: Optional[str] = None
    metadata: Optional[Dict[str, Any]] = {}


class PermissionUpdate(BaseModel):
    """Permission update schema"""
    name: Optional[str] = None
    description: Optional[str] = None
    resource_pattern: Optional[str] = None
    risk_level: Optional[str] = None
    is_active: Optional[bool] = None
    metadata: Optional[Dict[str, Any]] = None


class PermissionResponse(PermissionBase):
    """Permission response schema"""
    id: int
    gcp_permission: Optional[str] = None
    gcp_resource_type: Optional[str] = None
    is_active: bool
    created_at: datetime
    metadata: Dict[str, Any] = {}
    
    class Config:
        orm_mode = True


class PermissionListResponse(BaseModel):
    """Permission list response schema"""
    permissions: List[PermissionResponse]
    total: int
    page: int
    size: int
