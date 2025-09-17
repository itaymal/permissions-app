# IAM Platform Deployment Guide

This guide provides detailed instructions for deploying the IAM Platform in both development and production environments.

## 🏗️ Architecture Overview

### Local Development
```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   React App     │    │   FastAPI       │    │   PostgreSQL    │
│   (Port 3000)   │◄──►│   (Port 8000)   │◄──►│   (Port 5432)   │
└─────────────────┘    └─────────────────┘    └─────────────────┘
```

### Production (GCP VM)
```
┌─────────────────────────────────────────────────────────────────┐
│                        GCP VM Instance                          │
│  ┌─────────────────┐    ┌─────────────────┐    ┌─────────────┐  │
│  │   Nginx Proxy   │    │   FastAPI       │    │ PostgreSQL  │  │
│  │   (Port 80/443) │◄──►│   (Port 8000)   │◄──►│ (Port 5432) │  │
│  └─────────────────┘    └─────────────────┘    └─────────────┘  │
│           │                                                      │
│           ▼                                                      │
│  ┌─────────────────┐                                             │
│  │   React Build   │                                             │
│  │   (Static)      │                                             │
│  └─────────────────┘                                             │
└─────────────────────────────────────────────────────────────────┘
```

## 🚀 Quick Development Setup

### Prerequisites
- Python 3.11+
- Node.js 18+
- PostgreSQL 14+
- Git

### Automated Setup
```bash
# Run the setup script
chmod +x scripts/setup-dev.sh
./scripts/setup-dev.sh
```

### Manual Setup

#### 1. Backend Setup
```bash
cd backend

# Create virtual environment
python3.11 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env with your settings
```

#### 2. Database Setup
```bash
# Create PostgreSQL database
createdb iam_platform
createuser iam_user
psql -c "ALTER USER iam_user PASSWORD 'iam_password';"

# Run migrations
cd backend
source venv/bin/activate
alembic upgrade head
```

#### 3. Frontend Setup
```bash
cd frontend

# Install dependencies
npm install

# Configure environment
cp .env.example .env
# Edit .env with your settings
```

#### 4. Start Development Servers
```bash
# Terminal 1 - Backend
cd backend
source venv/bin/activate
uvicorn main:app --reload --host 0.0.0.0 --port 8000

# Terminal 2 - Frontend
cd frontend
npm run dev
```

## 🌐 Production Deployment

### Option 1: GCP VM Deployment (Recommended)

#### Prerequisites
- GCP account with billing enabled
- gcloud CLI installed and authenticated
- Domain name (optional but recommended)

#### Automated Deployment
```bash
# Run deployment script
chmod +x scripts/deploy-gcp.sh
./scripts/deploy-gcp.sh your-project-id us-central1-a iam-platform your-domain.com
```

#### Manual Deployment Steps

##### 1. Create VM Instance
```bash
gcloud compute instances create iam-platform \
  --zone=us-central1-a \
  --machine-type=e2-medium \
  --boot-disk-size=20GB \
  --image-family=ubuntu-2204-lts \
  --image-project=ubuntu-os-cloud \
  --tags=http-server,https-server \
  --metadata-from-file startup-script=scripts/startup-script.sh
```

##### 2. Configure Firewall
```bash
gcloud compute firewall-rules create allow-iam-platform \
  --allow tcp:80,tcp:443 \
  --source-ranges 0.0.0.0/0 \
  --target-tags http-server,https-server
```

##### 3. Deploy Application Code
```bash
# SSH into the VM
gcloud compute ssh iam-platform --zone=us-central1-a

# Clone your repository
cd /opt/iam-platform
git clone https://github.com/your-username/iam-platform.git .

# Backend setup
cd backend
source venv/bin/activate
pip install -r requirements.txt

# Frontend setup
cd ../frontend
npm install
npm run build

# Configure services
sudo systemctl restart iam-backend
sudo systemctl reload nginx
```

##### 4. SSL Certificate
```bash
# Install SSL certificate
sudo certbot --nginx -d your-domain.com
```

### Option 2: Docker Deployment

#### Create Dockerfile for Backend
```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

#### Create Dockerfile for Frontend
```dockerfile
FROM node:18-alpine as builder

WORKDIR /app
COPY package*.json ./
RUN npm ci

COPY . .
RUN npm run build

FROM nginx:alpine
COPY --from=builder /app/dist /usr/share/nginx/html
COPY nginx.conf /etc/nginx/conf.d/default.conf

EXPOSE 80
```

#### Docker Compose
```yaml
version: '3.8'

services:
  db:
    image: postgres:14
    environment:
      POSTGRES_DB: iam_platform
      POSTGRES_USER: iam_user
      POSTGRES_PASSWORD: iam_password
    volumes:
      - postgres_data:/var/lib/postgresql/data
    ports:
      - "5432:5432"

  backend:
    build: ./backend
    environment:
      DATABASE_URL: postgresql+asyncpg://iam_user:iam_password@db:5432/iam_platform
    depends_on:
      - db
    ports:
      - "8000:8000"

  frontend:
    build: ./frontend
    ports:
      - "80:80"
    depends_on:
      - backend

volumes:
  postgres_data:
```

## 🔧 Configuration Management

### Environment Variables

#### Backend Configuration
```bash
# Required
DATABASE_URL=postgresql+asyncpg://user:pass@host:port/db
SECRET_KEY=your-super-secret-key
GOOGLE_CLIENT_ID=your-google-client-id
GOOGLE_CLIENT_SECRET=your-google-client-secret

# Optional
DEBUG=false
LOG_LEVEL=INFO
GCP_PROJECT_ID=your-gcp-project
SLACK_BOT_TOKEN=xoxb-your-token
```

#### Frontend Configuration
```bash
VITE_API_URL=https://your-domain.com
VITE_GOOGLE_CLIENT_ID=your-google-client-id
```

### Database Migrations

#### Create Migration
```bash
cd backend
source venv/bin/activate
alembic revision --autogenerate -m "Description of changes"
```

#### Apply Migrations
```bash
alembic upgrade head
```

#### Rollback Migration
```bash
alembic downgrade -1
```

## 🔒 Security Configuration

### SSL/TLS Setup
```bash
# Using Let's Encrypt
sudo certbot --nginx -d your-domain.com

# Manual certificate
sudo nginx -t
sudo systemctl reload nginx
```

### Firewall Configuration
```bash
# Ubuntu UFW
sudo ufw allow 22/tcp
sudo ufw allow 80/tcp
sudo ufw allow 443/tcp
sudo ufw enable

# GCP Firewall
gcloud compute firewall-rules create allow-ssh \
  --allow tcp:22 \
  --source-ranges YOUR_IP/32
```

### Security Headers
The application includes these security headers:
- `X-Frame-Options: SAMEORIGIN`
- `X-Content-Type-Options: nosniff`
- `Referrer-Policy: no-referrer-when-downgrade`
- `Content-Security-Policy: default-src 'self'`

## 📊 Monitoring & Logging

### Application Logs
```bash
# Backend logs
sudo journalctl -u iam-backend -f

# Nginx logs
sudo tail -f /var/log/nginx/access.log
sudo tail -f /var/log/nginx/error.log
```

### Health Checks
```bash
# Backend health
curl http://localhost:8000/health

# Full application
curl -I https://your-domain.com
```

### Monitoring Setup
```bash
# Install monitoring tools
sudo apt install -y htop iotop netstat-nat

# System resources
htop
df -h
free -h
```

## 🔄 Backup & Recovery

### Database Backup
```bash
# Manual backup
pg_dump iam_platform > backup_$(date +%Y%m%d).sql

# Automated daily backup (cron)
0 2 * * * /usr/bin/pg_dump iam_platform > /backups/iam_platform_$(date +\%Y\%m\%d).sql
```

### Application Backup
```bash
# Backup application files
tar -czf iam_platform_backup.tar.gz /opt/iam-platform

# Backup configuration
cp /opt/iam-platform/backend/.env /backups/
cp /etc/nginx/sites-available/iam-platform /backups/
```

### Recovery Process
```bash
# Restore database
psql iam_platform < backup_20240115.sql

# Restore application
tar -xzf iam_platform_backup.tar.gz -C /
sudo systemctl restart iam-backend
sudo systemctl reload nginx
```

## 🚀 Performance Optimization

### Database Optimization
```sql
-- Add indexes for common queries
CREATE INDEX idx_users_email ON users(email);
CREATE INDEX idx_audit_logs_timestamp ON audit_logs(timestamp);
CREATE INDEX idx_access_grants_user_id ON access_grants(user_id);
```

### Nginx Optimization
```nginx
# Enable gzip compression
gzip on;
gzip_types text/plain text/css application/json application/javascript text/xml application/xml application/xml+rss text/javascript;

# Enable caching
location ~* \.(js|css|png|jpg|jpeg|gif|ico|svg)$ {
    expires 1y;
    add_header Cache-Control "public, immutable";
}
```

### Application Optimization
```python
# Use connection pooling
engine = create_async_engine(
    DATABASE_URL,
    pool_size=20,
    max_overflow=30,
    pool_pre_ping=True
)
```

## 🔧 Troubleshooting

### Common Issues

#### Backend Won't Start
```bash
# Check logs
sudo journalctl -u iam-backend -n 50

# Check configuration
cd /opt/iam-platform/backend
source venv/bin/activate
python -c "from app.core.config import settings; print(settings)"
```

#### Database Connection Issues
```bash
# Test connection
psql -h localhost -U iam_user -d iam_platform

# Check PostgreSQL status
sudo systemctl status postgresql
```

#### Frontend Build Issues
```bash
# Clear cache and rebuild
cd /opt/iam-platform/frontend
rm -rf node_modules dist
npm install
npm run build
```

#### SSL Certificate Issues
```bash
# Renew certificate
sudo certbot renew

# Check certificate
sudo certbot certificates
```

### Performance Issues
```bash
# Monitor system resources
htop
iotop
netstat -tulpn

# Check application performance
curl -w "@curl-format.txt" -o /dev/null -s https://your-domain.com
```

## 📈 Scaling Considerations

### Horizontal Scaling
- Use load balancer (GCP Load Balancer)
- Multiple backend instances
- Shared database (Cloud SQL)
- Redis for session management

### Vertical Scaling
- Increase VM instance size
- Optimize database queries
- Enable caching layers
- Use CDN for static assets

### Database Scaling
- Read replicas for analytics
- Connection pooling
- Query optimization
- Database partitioning

## 🔄 CI/CD Pipeline

### GitHub Actions Example
```yaml
name: Deploy to GCP

on:
  push:
    branches: [main]

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      
      - name: Setup gcloud
        uses: google-github-actions/setup-gcloud@v0
        with:
          service_account_key: ${{ secrets.GCP_SA_KEY }}
          project_id: ${{ secrets.GCP_PROJECT_ID }}
          
      - name: Deploy to VM
        run: |
          gcloud compute ssh iam-platform --zone=us-central1-a --command="
            cd /opt/iam-platform &&
            git pull origin main &&
            cd backend && source venv/bin/activate && pip install -r requirements.txt &&
            cd ../frontend && npm install && npm run build &&
            sudo systemctl restart iam-backend &&
            sudo systemctl reload nginx
          "
```

This deployment guide provides comprehensive instructions for setting up the IAM Platform in various environments. Choose the deployment method that best fits your requirements and infrastructure.
