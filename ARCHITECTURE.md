# IAM Platform Architecture

## System Overview

This platform provides centralized user access management, monitoring, and permission governance across GCP resources and SaaS applications.

## Architecture Components

### Frontend (React + TypeScript)
- **Technology**: React 18, TypeScript, Tailwind CSS, shadcn/ui
- **Key Features**:
  - Centralized dashboard
  - Role-based access control interface
  - Permission visualization (graphs/trees)
  - Self-service access request portal
  - Analytics and recommendations dashboard
  - Responsive design with smooth animations

### Backend (FastAPI + Python)
- **Technology**: FastAPI, Python 3.11+, SQLAlchemy, Alembic
- **Key Features**:
  - RESTful API with automatic OpenAPI documentation
  - OAuth2/JWT authentication
  - Google SSO integration
  - GCP IAM API integration
  - Slack API integration
  - Background tasks for monitoring and cleanup

### Database (PostgreSQL)
- **Technology**: PostgreSQL 14+
- **Schema**:
  - Users, Groups, Roles, Permissions
  - Access requests and approvals
  - Audit logs and activity tracking
  - Analytics data and recommendations

### External Integrations
- **GCP IAM**: Primary integration for cloud resource management
- **Google SSO**: Authentication provider
- **Slack**: Approval workflow notifications
- **Future**: GitHub, Jira, Notion APIs

## Data Flow

1. **Authentication**: Users authenticate via Google SSO
2. **Dashboard**: Frontend fetches user data and permissions from backend
3. **GCP Sync**: Backend periodically syncs with GCP IAM APIs
4. **Access Requests**: Users submit requests → Slack notifications → Approval workflow
5. **Analytics**: Background jobs analyze usage patterns and generate recommendations
6. **Audit**: All permission changes logged with full traceability

## Security Model

- **Authentication**: OAuth2 with JWT tokens
- **Authorization**: Role-based access control (RBAC)
- **Encryption**: Sensitive data encrypted at rest
- **Audit**: Complete audit trail of all operations
- **Network**: HTTPS only, secure headers

## Deployment Architecture

### Local Development
```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   React App     │    │   FastAPI       │    │   PostgreSQL    │
│   (Port 3000)   │◄──►│   (Port 8000)   │◄──►│   (Port 5432)   │
└─────────────────┘    └─────────────────┘    └─────────────────┘
```

### GCP VM Deployment
```
┌─────────────────────────────────────────────────────────────────┐
│                        GCP VM Instance                          │
│  ┌─────────────────┐    ┌─────────────────┐    ┌─────────────┐  │
│  │   Nginx Proxy   │    │   FastAPI       │    │ Cloud SQL   │  │
│  │   (Port 80/443) │◄──►│   (Port 8000)   │◄──►│ PostgreSQL  │  │
│  └─────────────────┘    └─────────────────┘    └─────────────┘  │
│           │                                                      │
│           ▼                                                      │
│  ┌─────────────────┐                                             │
│  │   React Build   │                                             │
│  │   (Static)      │                                             │
│  └─────────────────┘                                             │
└─────────────────────────────────────────────────────────────────┘
```

## Key Features Implementation

### 1. Centralized Dashboard
- Real-time user/group/role overview
- Permission matrix visualization
- Quick actions and shortcuts
- Activity feed and alerts

### 2. RBAC System
- Hierarchical role structure
- Custom role creation
- Permission inheritance
- Granular GCP role mapping

### 3. Over-privilege Detection
- Usage pattern analysis
- Least-privilege recommendations
- Automated risk scoring
- Compliance reporting

### 4. Time-bound Access
- Temporary permission grants
- Automatic expiration
- Extension request workflow
- Cleanup automation

### 5. Self-service Portal
- Access request forms
- Approval routing
- Status tracking
- Notification system

### 6. Analytics Engine
- Usage pattern analysis
- Inactive permission detection
- Access trend reporting
- Security recommendations

## Scalability Considerations

- **Database**: Indexed queries, connection pooling
- **API**: Async operations, background tasks
- **Frontend**: Code splitting, lazy loading
- **Caching**: Redis for session management (future)
- **Monitoring**: Structured logging, metrics collection
