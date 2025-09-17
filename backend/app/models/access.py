"""
Access Request, Grant, and Audit models
"""

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Text, ForeignKey, JSON, Enum as SQLEnum
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from enum import Enum
from ..core.database import Base


class RequestStatus(str, Enum):
    """Access request status enumeration"""
    PENDING = "pending"
    APPROVED = "approved"
    REJECTED = "rejected"
    EXPIRED = "expired"
    CANCELLED = "cancelled"


class AccessType(str, Enum):
    """Type of access being requested"""
    ROLE_ASSIGNMENT = "role_assignment"
    PERMISSION_GRANT = "permission_grant"
    GROUP_MEMBERSHIP = "group_membership"
    RESOURCE_ACCESS = "resource_access"


class AccessRequest(Base):
    """Access request model for approval workflows"""
    __tablename__ = "access_requests"
    
    id = Column(Integer, primary_key=True, index=True)
    
    # Request details
    access_type = Column(SQLEnum(AccessType), nullable=False)
    resource_type = Column(String(100), nullable=False)  # gcp, github, slack, etc.
    resource_id = Column(String(255))  # Specific resource identifier
    role_id = Column(Integer, ForeignKey('roles.id'))
    permission_id = Column(Integer, ForeignKey('permissions.id'))
    group_id = Column(Integer, ForeignKey('groups.id'))
    
    # Request metadata
    justification = Column(Text, nullable=False)
    duration_hours = Column(Integer)  # For temporary access
    priority = Column(String(20), default="normal")  # low, normal, high, urgent
    
    # Status and workflow
    status = Column(SQLEnum(RequestStatus), default=RequestStatus.PENDING)
    requested_at = Column(DateTime(timezone=True), server_default=func.now())
    reviewed_at = Column(DateTime(timezone=True))
    expires_at = Column(DateTime(timezone=True))
    
    # People involved
    requester_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    approved_by = Column(Integer, ForeignKey('users.id'))
    
    # Additional data
    extra_metadata = Column(JSON)
    approval_notes = Column(Text)
    
    # Slack integration
    slack_message_ts = Column(String(50))  # Slack message timestamp
    slack_channel = Column(String(100))
    
    # Relationships
    requester = relationship("User", foreign_keys=[requester_id], back_populates="access_requests")
    approver = relationship("User", foreign_keys=[approved_by], back_populates="approved_requests")
    role = relationship("Role")
    permission = relationship("Permission")
    group = relationship("Group")
    access_grants = relationship("AccessGrant", back_populates="access_request")


class AccessGrant(Base):
    """Granted access with expiration tracking"""
    __tablename__ = "access_grants"
    
    id = Column(Integer, primary_key=True, index=True)
    
    # Grant details
    user_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    role_id = Column(Integer, ForeignKey('roles.id'))
    permission_id = Column(Integer, ForeignKey('permissions.id'))
    resource_type = Column(String(100), nullable=False)
    resource_id = Column(String(255))
    
    # Timing
    granted_at = Column(DateTime(timezone=True), server_default=func.now())
    expires_at = Column(DateTime(timezone=True))
    revoked_at = Column(DateTime(timezone=True))
    last_used_at = Column(DateTime(timezone=True))
    
    # Status
    is_active = Column(Boolean, default=True)
    is_temporary = Column(Boolean, default=False)
    
    # Tracking
    granted_by = Column(Integer, ForeignKey('users.id'))
    revoked_by = Column(Integer, ForeignKey('users.id'))
    access_request_id = Column(Integer, ForeignKey('access_requests.id'))
    
    # GCP Integration
    gcp_binding_id = Column(String(255))  # Reference to GCP IAM binding
    
    # Additional metadata
    extra_metadata = Column(JSON)
    
    # Relationships
    user = relationship("User", foreign_keys=[user_id], back_populates="access_grants")
    role = relationship("Role", back_populates="access_grants")
    permission = relationship("Permission")
    grantor = relationship("User", foreign_keys=[granted_by])
    revoker = relationship("User", foreign_keys=[revoked_by])
    access_request = relationship("AccessRequest", back_populates="access_grants")


class AuditLog(Base):
    """Comprehensive audit logging"""
    __tablename__ = "audit_logs"
    
    id = Column(Integer, primary_key=True, index=True)
    
    # Event details
    action = Column(String(100), nullable=False)  # create, update, delete, grant, revoke
    resource_type = Column(String(100), nullable=False)  # user, role, permission, etc.
    resource_id = Column(String(255))
    
    # Context
    user_id = Column(Integer, ForeignKey('users.id'))  # User affected
    created_by = Column(Integer, ForeignKey('users.id'))  # User who performed action
    ip_address = Column(String(45))
    user_agent = Column(String(500))
    
    # Changes
    old_values = Column(JSON)
    new_values = Column(JSON)
    
    # Metadata
    timestamp = Column(DateTime(timezone=True), server_default=func.now())
    session_id = Column(String(255))
    request_id = Column(String(255))
    
    # Risk assessment
    risk_score = Column(Integer, default=0)  # 0-100
    
    # Additional context
    extra_metadata = Column(JSON)
    
    # Relationships
    user = relationship("User", foreign_keys=[user_id], back_populates="audit_logs")
    creator = relationship("User", foreign_keys=[created_by], back_populates="created_audit_logs")
