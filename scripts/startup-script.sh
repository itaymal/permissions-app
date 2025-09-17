#!/bin/bash

# GCP VM Startup Script for IAM Platform
# This script runs on VM startup to install and configure the application

set -e

echo "🚀 Starting IAM Platform installation..."

# Update system
apt update && apt upgrade -y

# Install dependencies
apt install -y \
    python3.11 \
    python3.11-venv \
    python3-pip \
    nodejs \
    npm \
    postgresql \
    postgresql-contrib \
    nginx \
    certbot \
    python3-certbot-nginx \
    git \
    curl \
    wget \
    unzip

# Configure PostgreSQL
systemctl start postgresql
systemctl enable postgresql

# Create database and user
sudo -u postgres createuser --interactive --pwprompt iam_user || echo "User already exists"
sudo -u postgres createdb iam_platform -O iam_user || echo "Database already exists"

# Create application directory
mkdir -p /opt/iam-platform
cd /opt/iam-platform

# Clone repository (you'll need to update this with your actual repo)
# git clone https://github.com/your-username/iam-platform.git .

# For now, create placeholder structure
mkdir -p backend frontend

# Backend setup
cd backend
python3.11 -m venv venv
source venv/bin/activate

# Create requirements.txt placeholder (will be replaced by actual file)
cat > requirements.txt << 'EOF'
fastapi==0.104.1
uvicorn[standard]==0.24.0
sqlalchemy==2.0.23
alembic==1.12.1
psycopg2-binary==2.9.9
asyncpg==0.29.0
python-jose[cryptography]==3.3.0
passlib[bcrypt]==1.7.4
google-auth==2.23.4
google-auth-oauthlib==1.1.0
google-cloud-iam==2.12.1
pydantic==2.5.0
pydantic-settings==2.0.3
python-dotenv==1.0.0
EOF

pip install -r requirements.txt

# Create .env file
cat > .env << 'EOF'
APP_NAME=IAM Platform
DEBUG=false
HOST=0.0.0.0
PORT=8000
DATABASE_URL=postgresql+asyncpg://iam_user:iam_password@localhost:5432/iam_platform
SECRET_KEY=change-this-in-production-please
GOOGLE_CLIENT_ID=your-google-client-id
GOOGLE_CLIENT_SECRET=your-google-client-secret
GCP_PROJECT_ID=your-gcp-project-id
LOG_LEVEL=INFO
EOF

cd ../frontend

# Create package.json placeholder
cat > package.json << 'EOF'
{
  "name": "iam-platform-frontend",
  "private": true,
  "version": "0.0.0",
  "type": "module",
  "scripts": {
    "dev": "vite",
    "build": "tsc && vite build",
    "preview": "vite preview"
  },
  "dependencies": {
    "react": "^18.2.0",
    "react-dom": "^18.2.0"
  },
  "devDependencies": {
    "@types/react": "^18.2.37",
    "@types/react-dom": "^18.2.15",
    "@vitejs/plugin-react": "^4.1.1",
    "typescript": "^5.2.2",
    "vite": "^5.0.0"
  }
}
EOF

npm install

# Create simple index.html
mkdir -p dist
cat > dist/index.html << 'EOF'
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>IAM Platform</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 0; padding: 20px; background: #f5f5f5; }
        .container { max-width: 800px; margin: 0 auto; background: white; padding: 40px; border-radius: 8px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }
        h1 { color: #333; text-align: center; }
        .status { text-align: center; color: #666; }
    </style>
</head>
<body>
    <div class="container">
        <h1>🔐 IAM Platform</h1>
        <div class="status">
            <p>Application is being configured...</p>
            <p>Please complete the setup process to access the full application.</p>
        </div>
    </div>
</body>
</html>
EOF

cd ..

# Set ownership
chown -R www-data:www-data /opt/iam-platform

# Create systemd service for backend
cat > /etc/systemd/system/iam-backend.service << 'EOF'
[Unit]
Description=IAM Platform Backend
After=network.target

[Service]
User=www-data
Group=www-data
WorkingDirectory=/opt/iam-platform/backend
Environment=PATH=/opt/iam-platform/backend/venv/bin
ExecStart=/opt/iam-platform/backend/venv/bin/python -m uvicorn main:app --host 0.0.0.0 --port 8000
Restart=always
RestartSec=3

[Install]
WantedBy=multi-user.target
EOF

# Create nginx configuration
cat > /etc/nginx/sites-available/iam-platform << 'EOF'
server {
    listen 80 default_server;
    listen [::]:80 default_server;
    
    server_name _;
    
    # Security headers
    add_header X-Frame-Options "SAMEORIGIN" always;
    add_header X-Content-Type-Options "nosniff" always;
    add_header Referrer-Policy "no-referrer-when-downgrade" always;
    add_header Content-Security-Policy "default-src 'self' http: https: data: blob: 'unsafe-inline'" always;
    
    # Frontend
    location / {
        root /opt/iam-platform/frontend/dist;
        try_files $uri $uri/ /index.html;
        
        # Cache static assets
        location ~* \.(js|css|png|jpg|jpeg|gif|ico|svg)$ {
            expires 1y;
            add_header Cache-Control "public, immutable";
        }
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
        
        # Timeouts
        proxy_connect_timeout 60s;
        proxy_send_timeout 60s;
        proxy_read_timeout 60s;
    }
    
    # Health check
    location /health {
        proxy_pass http://localhost:8000/health;
        proxy_http_version 1.1;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
    
    # Security
    location ~ /\. {
        deny all;
    }
    
    location ~ ^/(\.user.ini|\.htaccess|\.htpasswd|\.sh|\.bak|\.swp|\.swo)$ {
        deny all;
    }
}
EOF

# Remove default nginx site
rm -f /etc/nginx/sites-enabled/default

# Enable our site
ln -sf /etc/nginx/sites-available/iam-platform /etc/nginx/sites-enabled/

# Test nginx configuration
nginx -t

# Enable and start services
systemctl daemon-reload
systemctl enable postgresql
systemctl enable nginx
systemctl enable iam-backend

systemctl start postgresql
systemctl start nginx
# Note: iam-backend will fail until the actual application code is deployed

# Create log directory
mkdir -p /var/log/iam-platform
chown www-data:www-data /var/log/iam-platform

# Create backup directory
mkdir -p /backups
chown postgres:postgres /backups

# Create daily backup script
cat > /etc/cron.daily/iam-platform-backup << 'EOF'
#!/bin/bash
DATE=$(date +%Y%m%d_%H%M%S)
sudo -u postgres pg_dump iam_platform > /backups/iam_platform_$DATE.sql
find /backups -name "iam_platform_*.sql" -mtime +7 -delete
EOF

chmod +x /etc/cron.daily/iam-platform-backup

echo "✅ IAM Platform installation completed!"
echo "📋 Next steps:"
echo "1. Deploy your application code to /opt/iam-platform"
echo "2. Update configuration files in /opt/iam-platform/backend/.env"
echo "3. Run database migrations"
echo "4. Build frontend application"
echo "5. Start the backend service: systemctl start iam-backend"
echo "6. Setup SSL certificate with certbot"
