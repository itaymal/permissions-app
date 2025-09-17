"""
GCP-specific models for resource and IAM tracking
"""

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Text, ForeignKey, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from ..core.database import Base


class GCPProject(Base):
    """GCP Project tracking"""
    __tablename__ = "gcp_projects"
    
    id = Column(Integer, primary_key=True, index=True)
    project_id = Column(String(255), unique=True, index=True, nullable=False)
    project_name = Column(String(255))
    project_number = Column(String(255))
    
    # Status
    is_active = Column(Boolean, default=True)
    is_monitored = Column(Boolean, default=True)
    
    # Metadata
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    last_synced_at = Column(DateTime(timezone=True))
    
    # Additional info
    description = Column(Text)
    labels = Column(JSON)
    
    # Relationships
    resources = relationship("GCPResource", back_populates="project")
    bindings = relationship("GCPBinding", back_populates="project")


class GCPResource(Base):
    """GCP Resource tracking (VMs, buckets, etc.)"""
    __tablename__ = "gcp_resources"
    
    id = Column(Integer, primary_key=True, index=True)
    project_id = Column(Integer, ForeignKey('gcp_projects.id'), nullable=False)
    
    # Resource identification
    resource_name = Column(String(500), nullable=False)  # Full resource name
    resource_type = Column(String(100), nullable=False)  # compute.instance, storage.bucket
    resource_id = Column(String(255))  # Short ID
    
    # Location
    zone = Column(String(100))
    region = Column(String(100))
    
    # Status
    is_active = Column(Boolean, default=True)
    status = Column(String(50))
    
    # Metadata
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    last_synced_at = Column(DateTime(timezone=True))
    
    # Additional data
    extra_metadata = Column(JSON)
    labels = Column(JSON)
    
    # Relationships
    project = relationship("GCPProject", back_populates="resources")
    bindings = relationship("GCPBinding", back_populates="resource")


class GCPBinding(Base):
    """GCP IAM Policy Bindings tracking"""
    __tablename__ = "gcp_bindings"
    
    id = Column(Integer, primary_key=True, index=True)
    project_id = Column(Integer, ForeignKey('gcp_projects.id'), nullable=False)
    resource_id = Column(Integer, ForeignKey('gcp_resources.id'))
    
    # Binding details
    role = Column(String(255), nullable=False)  # GCP role (e.g., roles/viewer)
    member = Column(String(255), nullable=False)  # user:, serviceAccount:, group:
    member_type = Column(String(50))  # user, serviceAccount, group
    
    # Conditions (for conditional IAM)
    condition_title = Column(String(255))
    condition_description = Column(Text)
    condition_expression = Column(Text)
    
    # Our system mapping
    user_id = Column(Integer, ForeignKey('users.id'))
    role_id = Column(Integer, ForeignKey('roles.id'))
    
    # Tracking
    discovered_at = Column(DateTime(timezone=True), server_default=func.now())
    last_seen_at = Column(DateTime(timezone=True))
    is_managed_by_us = Column(Boolean, default=False)  # Did we create this binding?
    
    # Risk analysis
    risk_level = Column(String(20), default="low")
    last_used_at = Column(DateTime(timezone=True))
    usage_frequency = Column(Integer, default=0)
    
    # Additional metadata
    extra_metadata = Column(JSON)
    
    # Relationships
    project = relationship("GCPProject", back_populates="bindings")
    resource = relationship("GCPResource", back_populates="bindings")
    user = relationship("User")
    mapped_role = relationship("Role")
