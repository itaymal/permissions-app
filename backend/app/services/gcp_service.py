"""
GCP Service for IAM integration using local credentials
"""

from typing import List, Dict, Any, Optional
from google.auth import default
from google.cloud import iam_v1
from google.cloud import resourcemanager_v1
from ..core.config import settings
from ..core.logging import logger


class GCPService:
    """GCP IAM service using Application Default Credentials"""
    
    def __init__(self):
        self.project_id = settings.GCP_PROJECT_ID
        self.credentials = None
        self.iam_client = None
        self.resource_manager_client = None
        self._initialize_clients()
    
    def _initialize_clients(self):
        """Initialize GCP clients with local credentials"""
        try:
            if settings.USE_LOCAL_CREDENTIALS:
                # Use Application Default Credentials (your gcloud login)
                self.credentials, _ = default()
                logger.info("Using Application Default Credentials (gcloud)")
            else:
                # Use service account key (production)
                from google.oauth2 import service_account
                self.credentials = service_account.Credentials.from_service_account_file(
                    settings.GCP_SERVICE_ACCOUNT_KEY
                )
                logger.info("Using service account credentials")
            
            # Initialize clients
            self.iam_client = iam_v1.IAMClient(credentials=self.credentials)
            self.resource_manager_client = resourcemanager_v1.ProjectsClient(credentials=self.credentials)
            
        except Exception as e:
            logger.error(f"Failed to initialize GCP clients: {e}")
            # Continue without GCP integration for now
    
    async def get_project_iam_policy(self) -> Optional[Dict[str, Any]]:
        """Get IAM policy for the configured project"""
        if not self.project_id or not self.resource_manager_client:
            return None
        
        try:
            request = resourcemanager_v1.GetIamPolicyRequest(
                resource=f"projects/{self.project_id}"
            )
            policy = self.resource_manager_client.get_iam_policy(request=request)
            
            # Convert to dict for easier handling
            bindings = []
            for binding in policy.bindings:
                bindings.append({
                    "role": binding.role,
                    "members": list(binding.members),
                    "condition": {
                        "title": binding.condition.title if binding.condition else None,
                        "description": binding.condition.description if binding.condition else None,
                        "expression": binding.condition.expression if binding.condition else None,
                    } if binding.condition else None
                })
            
            return {
                "bindings": bindings,
                "etag": policy.etag,
                "version": policy.version
            }
            
        except Exception as e:
            logger.error(f"Failed to get IAM policy: {e}")
            return None
    
    async def list_projects(self) -> List[Dict[str, Any]]:
        """List accessible GCP projects"""
        if not self.resource_manager_client:
            return []
        
        try:
            projects = []
            request = resourcemanager_v1.ListProjectsRequest()
            page_result = self.resource_manager_client.list_projects(request=request)
            
            for project in page_result:
                projects.append({
                    "project_id": project.project_id,
                    "name": project.name,
                    "project_number": project.project_number,
                    "state": project.state.name,
                    "labels": dict(project.labels) if project.labels else {}
                })
            
            return projects
            
        except Exception as e:
            logger.error(f"Failed to list projects: {e}")
            return []
    
    async def get_user_permissions(self, user_email: str) -> List[Dict[str, Any]]:
        """Get all permissions for a specific user across projects"""
        if not self.project_id:
            return []
        
        try:
            policy = await self.get_project_iam_policy()
            if not policy:
                return []
            
            user_permissions = []
            user_member = f"user:{user_email}"
            
            for binding in policy["bindings"]:
                if user_member in binding["members"]:
                    user_permissions.append({
                        "role": binding["role"],
                        "resource": f"projects/{self.project_id}",
                        "condition": binding["condition"]
                    })
            
            return user_permissions
            
        except Exception as e:
            logger.error(f"Failed to get user permissions: {e}")
            return []
    
    async def get_role_usage_stats(self) -> Dict[str, Any]:
        """Get statistics about role usage"""
        try:
            policy = await self.get_project_iam_policy()
            if not policy:
                return {}
            
            role_stats = {}
            for binding in policy["bindings"]:
                role = binding["role"]
                member_count = len(binding["members"])
                
                if role not in role_stats:
                    role_stats[role] = {
                        "role": role,
                        "total_members": 0,
                        "user_count": 0,
                        "service_account_count": 0,
                        "group_count": 0
                    }
                
                role_stats[role]["total_members"] += member_count
                
                # Count member types
                for member in binding["members"]:
                    if member.startswith("user:"):
                        role_stats[role]["user_count"] += 1
                    elif member.startswith("serviceAccount:"):
                        role_stats[role]["service_account_count"] += 1
                    elif member.startswith("group:"):
                        role_stats[role]["group_count"] += 1
            
            return {
                "roles": list(role_stats.values()),
                "total_roles": len(role_stats),
                "project_id": self.project_id
            }
            
        except Exception as e:
            logger.error(f"Failed to get role usage stats: {e}")
            return {}
