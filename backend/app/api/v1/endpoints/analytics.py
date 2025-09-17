"""
Analytics and recommendations endpoints
"""

from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional

from ....core.database import get_db
from ....core.auth import get_current_user

router = APIRouter()


@router.get("/unused-permissions")
async def get_unused_permissions(
    days: int = Query(30, ge=1, le=365),
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Get permissions that haven't been used in X days"""
    return {
        "unused_permissions": [
            {
                "id": 1,
                "name": "GCP Storage Admin",
                "last_used": "2023-10-15T14:30:00Z",
                "days_unused": 92,
                "users_affected": 3,
                "risk_level": "medium"
            },
            {
                "id": 2,
                "name": "GitHub Admin",
                "last_used": "2023-11-20T09:15:00Z",
                "days_unused": 56,
                "users_affected": 1,
                "risk_level": "low"
            }
        ],
        "total_unused": 12,
        "potential_savings": "Removing these permissions could reduce attack surface by 15%"
    }


@router.get("/over-privileged-users")
async def get_over_privileged_users(
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Get users with excessive permissions"""
    return {
        "over_privileged_users": [
            {
                "user_id": 1,
                "email": "john.doe@company.com",
                "excessive_permissions": [
                    "GCP Project Owner",
                    "GitHub Admin",
                    "Slack Workspace Admin"
                ],
                "risk_score": 85,
                "recommendations": [
                    "Replace 'GCP Project Owner' with 'GCP Editor'",
                    "Remove 'Slack Workspace Admin' - not used in 60 days"
                ]
            }
        ],
        "total_over_privileged": 5,
        "average_risk_reduction": "42% risk reduction possible"
    }


@router.get("/access-patterns")
async def get_access_patterns(
    days: int = Query(30, ge=1, le=365),
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Get access pattern analysis"""
    return {
        "peak_usage_hours": [9, 10, 11, 14, 15, 16],
        "most_accessed_resources": [
            {"resource": "GCP Production Project", "access_count": 245},
            {"resource": "GitHub Main Repository", "access_count": 189},
            {"resource": "Slack Engineering Channel", "access_count": 156}
        ],
        "unusual_access": [
            {
                "user": "jane.smith@company.com",
                "resource": "GCP Billing Account",
                "timestamp": "2024-01-15T02:30:00Z",
                "reason": "Access outside normal hours"
            }
        ],
        "access_frequency": {
            "daily_average": 127,
            "weekly_trend": [120, 125, 130, 135, 140, 138, 95],
            "growth_rate": "5% increase this month"
        }
    }


@router.get("/recommendations")
async def get_security_recommendations(
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Get security and optimization recommendations"""
    return {
        "high_priority": [
            {
                "id": 1,
                "type": "security",
                "title": "Enable MFA for Admin Users",
                "description": "3 admin users don't have MFA enabled",
                "impact": "High security risk",
                "effort": "Low"
            },
            {
                "id": 2,
                "type": "access",
                "title": "Review Temporary Access",
                "description": "5 temporary access grants are about to expire",
                "impact": "Service disruption risk",
                "effort": "Medium"
            }
        ],
        "medium_priority": [
            {
                "id": 3,
                "type": "optimization",
                "title": "Consolidate Similar Roles",
                "description": "4 roles have 90%+ permission overlap",
                "impact": "Reduced complexity",
                "effort": "Medium"
            }
        ],
        "low_priority": [
            {
                "id": 4,
                "type": "cleanup",
                "title": "Remove Unused Permissions",
                "description": "12 permissions haven't been used in 90+ days",
                "impact": "Reduced attack surface",
                "effort": "Low"
            }
        ]
    }
