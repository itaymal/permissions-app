"""
Role and Permission models
"""

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Text, ForeignKey, Table, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from ..core.database import Base


# Association table for many-to-many relationship between roles and permissions
role_permission_table = Table(
    'role_permissions',
    Base.metadata,
    Column('role_id', Integer, ForeignKey('roles.id'), primary_key=True),
    Column('permission_id', Integer, ForeignKey('permissions.id'), primary_key=True),
    Column('created_at', DateTime(timezone=True), server_default=func.now()),
    Column('created_by', Integer, ForeignKey('users.id'))
)


class Role(Base):
    """Role model for RBAC"""
    __tablename__ = "roles"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), unique=True, index=True, nullable=False)
    description = Column(Text)
    is_system_role = Column(Boolean, default=False)  # Built-in vs custom roles
    is_active = Column(Boolean, default=True)
    
    # GCP Integration
    gcp_role_name = Column(String(255))  # Maps to GCP predefined roles
    gcp_custom_role_id = Column(String(255))  # For GCP custom roles
    
    # Hierarchy
    parent_role_id = Column(Integer, ForeignKey('roles.id'))
    
    # Metadata
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    created_by = Column(Integer, ForeignKey('users.id'))
    
    # Relationships
    permissions = relationship("Permission", secondary=role_permission_table, back_populates="roles")
    parent_role = relationship("Role", remote_side=[id])
    child_roles = relationship("Role")
    creator = relationship("User", foreign_keys=[created_by])
    group_id = Column(Integer, ForeignKey('groups.id'))
    group = relationship("Group", back_populates="roles")
    access_grants = relationship("AccessGrant", back_populates="role")


class Permission(Base):
    """Permission model"""
    __tablename__ = "permissions"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), unique=True, index=True, nullable=False)
    description = Column(Text)
    resource_type = Column(String(100), nullable=False)  # gcp, github, slack, etc.
    action = Column(String(100), nullable=False)  # read, write, admin, etc.
    resource_pattern = Column(String(500))  # Resource path/pattern
    
    # GCP specific fields
    gcp_permission = Column(String(255))  # GCP permission string
    gcp_resource_type = Column(String(100))  # project, bucket, instance, etc.
    
    # Additional metadata
    extra_metadata = Column(JSON)
    is_active = Column(Boolean, default=True)
    risk_level = Column(String(20), default="low")  # low, medium, high, critical
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    created_by = Column(Integer, ForeignKey('users.id'))
    
    # Relationships
    roles = relationship("Role", secondary=role_permission_table, back_populates="permissions")
    creator = relationship("User", foreign_keys=[created_by])


class RolePermission(Base):
    """Extended role-permission relationship with conditions"""
    __tablename__ = "role_permission_grants"
    
    id = Column(Integer, primary_key=True, index=True)
    role_id = Column(Integer, ForeignKey('roles.id'), nullable=False)
    permission_id = Column(Integer, ForeignKey('permissions.id'), nullable=False)
    
    # Conditional access
    conditions = Column(JSON)  # Time-based, IP-based, etc.
    expires_at = Column(DateTime(timezone=True))
    
    # Metadata
    granted_at = Column(DateTime(timezone=True), server_default=func.now())
    granted_by = Column(Integer, ForeignKey('users.id'))
    
    # Relationships
    role = relationship("Role", foreign_keys=[role_id])
    permission = relationship("Permission", foreign_keys=[permission_id])
    grantor = relationship("User", foreign_keys=[granted_by])
