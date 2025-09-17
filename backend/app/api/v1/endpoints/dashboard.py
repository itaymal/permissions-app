"""
Dashboard endpoints for overview data
"""

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from ....core.database import get_db
from ....core.auth import get_current_user

router = APIRouter()


@router.get("/overview")
async def get_dashboard_overview(
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Get dashboard overview statistics"""
    # Placeholder implementation with mock data
    return {
        "total_users": 150,
        "active_users": 142,
        "total_roles": 25,
        "total_permissions": 85,
        "pending_requests": 12,
        "recent_activity": [
            {
                "id": 1,
                "action": "Access Granted",
                "user": "john.doe@company.com",
                "resource": "GCP Project: production-app",
                "timestamp": "2024-01-15T10:30:00Z"
            },
            {
                "id": 2,
                "action": "Role Created",
                "user": "admin@company.com",
                "resource": "Developer Role",
                "timestamp": "2024-01-15T09:15:00Z"
            }
        ],
        "risk_alerts": [
            {
                "id": 1,
                "type": "over_privileged",
                "message": "5 users have excessive GCP permissions",
                "severity": "medium"
            },
            {
                "id": 2,
                "type": "unused_permissions",
                "message": "12 permissions haven't been used in 90 days",
                "severity": "low"
            }
        ]
    }


@router.get("/user-stats")
async def get_user_statistics(
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Get user-related statistics"""
    return {
        "user_growth": [
            {"month": "Jan", "count": 120},
            {"month": "Feb", "count": 135},
            {"month": "Mar", "count": 150}
        ],
        "active_users_trend": [
            {"date": "2024-01-01", "active": 115},
            {"date": "2024-01-08", "active": 128},
            {"date": "2024-01-15", "active": 142}
        ],
        "role_distribution": [
            {"role": "Viewer", "count": 85},
            {"role": "Developer", "count": 45},
            {"role": "Admin", "count": 15},
            {"role": "Super Admin", "count": 5}
        ]
    }


@router.get("/permission-matrix")
async def get_permission_matrix(
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Get permission matrix data for visualization"""
    return {
        "users": [
            {"id": 1, "name": "John Doe", "email": "john.doe@company.com"},
            {"id": 2, "name": "Jane Smith", "email": "jane.smith@company.com"}
        ],
        "roles": [
            {"id": 1, "name": "Developer", "permissions": [1, 2, 3]},
            {"id": 2, "name": "Admin", "permissions": [1, 2, 3, 4, 5]}
        ],
        "permissions": [
            {"id": 1, "name": "GCP Viewer", "resource_type": "gcp"},
            {"id": 2, "name": "GCP Editor", "resource_type": "gcp"},
            {"id": 3, "name": "GitHub Read", "resource_type": "github"}
        ],
        "assignments": [
            {"user_id": 1, "role_id": 1},
            {"user_id": 2, "role_id": 2}
        ]
    }
