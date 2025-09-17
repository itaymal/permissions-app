# IAM Platform - Identity & Access Management

A comprehensive, lightweight platform for centralized user access management, monitoring, and permission governance across Google Cloud Platform (GCP) resources and SaaS applications.

## 🚀 Features

### Core Features
- **Centralized Dashboard**: Complete overview of users, groups, roles, and permissions
- **Role-Based Access Control (RBAC)**: Granular GCP roles and custom role management
- **Over-privilege Detection**: Identify and recommend least-privilege alternatives
- **Time-bound Access**: Temporary permissions with automatic expiration
- **Self-service Portal**: Access request workflows with approval management
- **Complete Audit Trail**: Full logging of all permission changes

### Analytics & Recommendations
- **Unused Permission Detection**: Identify permissions not accessed for 30/60/90 days
- **Access Pattern Analysis**: Detect unusual or excessive access
- **Security Recommendations**: Data-driven optimization suggestions
- **Risk Assessment**: Automated risk scoring and alerts

### UI/UX
- **Modern Interface**: Clean, professional design with React + Tailwind + shadcn/ui
- **Permission Visualization**: Graph/tree views of permission hierarchies
- **Advanced Filtering**: Searchable and filterable user/role matrices
- **Responsive Design**: Desktop and mobile optimized with smooth animations

## 🏗️ Architecture

### Tech Stack
- **Frontend**: React 18, TypeScript, Tailwind CSS, shadcn/ui, Vite
- **Backend**: FastAPI (Python 3.11+), SQLAlchemy, Alembic
- **Database**: PostgreSQL 14+
- **Authentication**: OAuth2/JWT with Google SSO
- **Integrations**: GCP IAM API, Slack API

### System Components
```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   React App     │    │   FastAPI       │    │   PostgreSQL    │
│   (Port 3000)   │◄──►│   (Port 8000)   │◄──►│   (Port 5432)   │
└─────────────────┘    └─────────────────┘    └─────────────────┘
```

## 🚦 Quick Start

### Prerequisites
- Python 3.11+
- Node.js 18+
- PostgreSQL 14+
- Git

### 1. Clone Repository
```bash
git clone <repository-url>
cd permissions-app
```

### 2. Backend Setup
```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
cp .env.example .env
# Edit .env with your configuration
```

### 3. Database Setup
```bash
# Create PostgreSQL database
createdb iam_platform

# Run migrations
alembic upgrade head
```

### 4. Frontend Setup
```bash
cd ../frontend

# Install dependencies
npm install

# Create .env file
cp .env.example .env
# Configure API endpoint if needed
```

### 5. Run Development Servers
```bash
# Terminal 1 - Backend
cd backend
uvicorn main:app --reload --host 0.0.0.0 --port 8000

# Terminal 2 - Frontend
cd frontend
npm run dev
```

Visit `http://localhost:3000` to access the application.

## 🔧 Configuration

### Environment Variables

#### Backend (.env)
```bash
# Database
DATABASE_URL=postgresql+asyncpg://iam_user:iam_password@localhost:5432/iam_platform

# Security
SECRET_KEY=your-super-secret-key-change-in-production
DEBUG=false

# Google OAuth
GOOGLE_CLIENT_ID=your-google-client-id
GOOGLE_CLIENT_SECRET=your-google-client-secret
GOOGLE_REDIRECT_URI=http://localhost:3000/auth/callback

# GCP Integration
GCP_PROJECT_ID=your-gcp-project-id
GCP_SERVICE_ACCOUNT_KEY=path/to/service-account-key.json

# Slack Integration
SLACK_BOT_TOKEN=xoxb-your-slack-bot-token
SLACK_SIGNING_SECRET=your-slack-signing-secret
SLACK_APPROVAL_CHANNEL=#access-requests

# Redis (for background tasks)
REDIS_URL=redis://localhost:6379/0
```

#### Frontend (.env)
```bash
VITE_API_URL=http://localhost:8000
VITE_GOOGLE_CLIENT_ID=your-google-client-id
```

### Google OAuth Setup
1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project or select existing
3. Enable Google+ API
4. Create OAuth 2.0 credentials
5. Add authorized redirect URIs:
   - `http://localhost:3000/auth/callback` (development)
   - `https://your-domain.com/auth/callback` (production)

### GCP Service Account Setup
1. Create a service account in GCP Console
2. Grant necessary IAM permissions:
   - `roles/iam.serviceAccountAdmin`
   - `roles/resourcemanager.projectIamAdmin`
   - `roles/iam.roleViewer`
3. Download JSON key file
4. Set `GCP_SERVICE_ACCOUNT_KEY` in environment

## 🚀 Production Deployment

### GCP VM Deployment

#### 1. Create VM Instance
```bash
# Create VM with Ubuntu 22.04
gcloud compute instances create iam-platform \
  --zone=us-central1-a \
  --machine-type=e2-medium \
  --boot-disk-size=20GB \
  --image-family=ubuntu-2204-lts \
  --image-project=ubuntu-os-cloud \
  --tags=http-server,https-server
```

#### 2. Setup Firewall Rules
```bash
gcloud compute firewall-rules create allow-iam-platform \
  --allow tcp:80,tcp:443 \
  --source-ranges 0.0.0.0/0 \
  --target-tags http-server,https-server
```

#### 3. Connect and Setup Server
```bash
# SSH into the VM
gcloud compute ssh iam-platform --zone=us-central1-a

# Update system
sudo apt update && sudo apt upgrade -y

# Install dependencies
sudo apt install -y python3.11 python3.11-venv python3-pip nodejs npm postgresql postgresql-contrib nginx certbot python3-certbot-nginx git

# Setup PostgreSQL
sudo -u postgres createuser --interactive iam_user
sudo -u postgres createdb iam_platform -O iam_user
sudo -u postgres psql -c "ALTER USER iam_user PASSWORD 'secure_password';"
```

#### 4. Deploy Application
```bash
# Clone repository
git clone <your-repo-url> /opt/iam-platform
cd /opt/iam-platform

# Backend setup
cd backend
python3.11 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Configure environment
sudo cp .env.example .env
sudo nano .env  # Update with production values

# Run migrations
alembic upgrade head

# Frontend setup
cd ../frontend
npm install
npm run build
```

#### 5. Setup System Services

**Backend Service** (`/etc/systemd/system/iam-backend.service`):
```ini
[Unit]
Description=IAM Platform Backend
After=network.target

[Service]
User=www-data
Group=www-data
WorkingDirectory=/opt/iam-platform/backend
Environment=PATH=/opt/iam-platform/backend/venv/bin
ExecStart=/opt/iam-platform/backend/venv/bin/uvicorn main:app --host 0.0.0.0 --port 8000
Restart=always

[Install]
WantedBy=multi-user.target
```

**Enable and start services**:
```bash
sudo systemctl daemon-reload
sudo systemctl enable iam-backend
sudo systemctl start iam-backend
```

#### 6. Configure Nginx

**Nginx Configuration** (`/etc/nginx/sites-available/iam-platform`):
```nginx
server {
    listen 80;
    server_name your-domain.com;

    # Frontend
    location / {
        root /opt/iam-platform/frontend/dist;
        try_files $uri $uri/ /index.html;
        
        # Security headers
        add_header X-Frame-Options "SAMEORIGIN" always;
        add_header X-Content-Type-Options "nosniff" always;
        add_header Referrer-Policy "no-referrer-when-downgrade" always;
        add_header Content-Security-Policy "default-src 'self' http: https: data: blob: 'unsafe-inline'" always;
    }

    # Backend API
    location /api/ {
        proxy_pass http://localhost:8000;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection 'upgrade';
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_cache_bypass $http_upgrade;
    }

    # Security
    location ~ /\. {
        deny all;
    }
}
```

**Enable site**:
```bash
sudo ln -s /etc/nginx/sites-available/iam-platform /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl reload nginx
```

#### 7. SSL Certificate
```bash
sudo certbot --nginx -d your-domain.com
```

#### 8. Setup Cloud SQL (Optional)
For production, consider using Cloud SQL instead of local PostgreSQL:

```bash
# Create Cloud SQL instance
gcloud sql instances create iam-platform-db \
  --database-version=POSTGRES_14 \
  --tier=db-f1-micro \
  --region=us-central1

# Create database and user
gcloud sql databases create iam_platform --instance=iam-platform-db
gcloud sql users create iam_user --instance=iam-platform-db --password=secure_password
```

## 🔒 Security Considerations

### Production Security Checklist
- [ ] Change all default passwords and secrets
- [ ] Enable SSL/TLS with valid certificates
- [ ] Configure firewall rules (only necessary ports)
- [ ] Set up regular database backups
- [ ] Enable audit logging
- [ ] Configure rate limiting
- [ ] Set up monitoring and alerting
- [ ] Regular security updates
- [ ] Implement IP whitelisting for admin access
- [ ] Enable MFA for admin accounts

### Security Headers
The application includes security headers:
- X-Frame-Options
- X-Content-Type-Options
- Referrer-Policy
- Content-Security-Policy

## 📊 Monitoring & Maintenance

### Log Files
- Backend logs: `/var/log/iam-backend/`
- Nginx logs: `/var/log/nginx/`
- PostgreSQL logs: `/var/log/postgresql/`

### Database Backup
```bash
# Daily backup script
#!/bin/bash
DATE=$(date +%Y%m%d_%H%M%S)
pg_dump iam_platform > /backups/iam_platform_$DATE.sql
find /backups -name "iam_platform_*.sql" -mtime +7 -delete
```

### Health Checks
- Backend: `GET /health`
- Database: Connection monitoring
- Frontend: Service worker status

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make changes with tests
4. Submit a pull request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Support

For support and questions:
- Check the documentation
- Review existing issues
- Create a new issue with detailed information

## 🚀 Roadmap

### Phase 1 (Current)
- ✅ Core IAM functionality
- ✅ GCP integration
- ✅ Basic analytics
- ✅ Web interface

### Phase 2 (Planned)
- [ ] Advanced GCP resource monitoring
- [ ] GitHub integration
- [ ] Jira integration
- [ ] Notion integration
- [ ] Advanced analytics with ML
- [ ] Mobile app
- [ ] API rate limiting
- [ ] Advanced RBAC features

### Phase 3 (Future)
- [ ] Multi-cloud support (AWS, Azure)
- [ ] SCIM provisioning
- [ ] Advanced compliance reporting
- [ ] Custom integrations framework
- [ ] High availability deployment
# permissions-app
