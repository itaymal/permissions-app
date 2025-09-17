"""
Access Request and Grant schemas
"""

from pydantic import BaseModel
from typing import Optional, List, Dict, Any
from datetime import datetime
from ..models.access import RequestStatus, AccessType


class AccessRequestBase(BaseModel):
    """Base access request schema"""
    access_type: AccessType
    resource_type: str
    resource_id: Optional[str] = None
    justification: str
    duration_hours: Optional[int] = None
    priority: Optional[str] = "normal"


class AccessRequestCreate(AccessRequestBase):
    """Access request creation schema"""
    role_id: Optional[int] = None
    permission_id: Optional[int] = None
    group_id: Optional[int] = None
    metadata: Optional[Dict[str, Any]] = {}


class AccessRequestUpdate(BaseModel):
    """Access request update schema"""
    status: Optional[RequestStatus] = None
    approval_notes: Optional[str] = None


class AccessRequestResponse(AccessRequestBase):
    """Access request response schema"""
    id: int
    status: RequestStatus
    requested_at: datetime
    reviewed_at: Optional[datetime] = None
    expires_at: Optional[datetime] = None
    approval_notes: Optional[str] = None
    requester: dict
    approver: Optional[dict] = None
    role: Optional[dict] = None
    permission: Optional[dict] = None
    group: Optional[dict] = None
    
    class Config:
        orm_mode = True


class AccessRequestListResponse(BaseModel):
    """Access request list response schema"""
    requests: List[AccessRequestResponse]
    total: int
    page: int
    size: int


class AccessGrantBase(BaseModel):
    """Base access grant schema"""
    resource_type: str
    resource_id: Optional[str] = None
    is_temporary: Optional[bool] = False


class AccessGrantCreate(AccessGrantBase):
    """Access grant creation schema"""
    user_id: int
    role_id: Optional[int] = None
    permission_id: Optional[int] = None
    expires_at: Optional[datetime] = None
    metadata: Optional[Dict[str, Any]] = {}


class AccessGrantResponse(AccessGrantBase):
    """Access grant response schema"""
    id: int
    granted_at: datetime
    expires_at: Optional[datetime] = None
    revoked_at: Optional[datetime] = None
    last_used_at: Optional[datetime] = None
    is_active: bool
    user: dict
    role: Optional[dict] = None
    permission: Optional[dict] = None
    
    class Config:
        orm_mode = True


class AccessGrantListResponse(BaseModel):
    """Access grant list response schema"""
    grants: List[AccessGrantResponse]
    total: int
    page: int
    size: int


class AuditLogResponse(BaseModel):
    """Audit log response schema"""
    id: int
    action: str
    resource_type: str
    resource_id: Optional[str] = None
    timestamp: datetime
    user: Optional[dict] = None
    creator: Optional[dict] = None
    old_values: Optional[Dict[str, Any]] = None
    new_values: Optional[Dict[str, Any]] = None
    ip_address: Optional[str] = None
    risk_score: int
    
    class Config:
        orm_mode = True


class AuditLogListResponse(BaseModel):
    """Audit log list response schema"""
    logs: List[AuditLogResponse]
    total: int
    page: int
    size: int
