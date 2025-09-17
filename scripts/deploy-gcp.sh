#!/bin/bash

# IAM Platform GCP Deployment Script
# This script deploys the IAM Platform to a GCP VM

set -e

# Configuration
PROJECT_ID=${1:-"your-gcp-project-id"}
ZONE=${2:-"us-central1-a"}
INSTANCE_NAME=${3:-"iam-platform"}
DOMAIN=${4:-"your-domain.com"}

echo "🚀 Deploying IAM Platform to GCP"
echo "================================="
echo "Project ID: $PROJECT_ID"
echo "Zone: $ZONE"
echo "Instance: $INSTANCE_NAME"
echo "Domain: $DOMAIN"
echo ""

# Check if gcloud is installed and authenticated
if ! command -v gcloud &> /dev/null; then
    echo "❌ gcloud CLI is required but not installed."
    exit 1
fi

# Set project
gcloud config set project $PROJECT_ID

# Create VM instance
echo "🖥️  Creating VM instance..."
gcloud compute instances create $INSTANCE_NAME \
    --zone=$ZONE \
    --machine-type=e2-medium \
    --boot-disk-size=20GB \
    --image-family=ubuntu-2204-lts \
    --image-project=ubuntu-os-cloud \
    --tags=http-server,https-server \
    --metadata-from-file startup-script=scripts/startup-script.sh

# Create firewall rules
echo "🔥 Setting up firewall rules..."
gcloud compute firewall-rules create allow-iam-platform \
    --allow tcp:80,tcp:443 \
    --source-ranges 0.0.0.0/0 \
    --target-tags http-server,https-server || echo "Firewall rule already exists"

# Get external IP
EXTERNAL_IP=$(gcloud compute instances describe $INSTANCE_NAME --zone=$ZONE --format='get(networkInterfaces[0].accessConfigs[0].natIP)')

echo "✅ VM instance created successfully!"
echo "📍 External IP: $EXTERNAL_IP"
echo ""
echo "📋 Next steps:"
echo "1. Point your domain ($DOMAIN) to IP: $EXTERNAL_IP"
echo "2. Wait for the startup script to complete (5-10 minutes)"
echo "3. SSH into the instance: gcloud compute ssh $INSTANCE_NAME --zone=$ZONE"
echo "4. Configure the application:"
echo "   - Update /opt/iam-platform/backend/.env"
echo "   - Update /opt/iam-platform/frontend/.env"
echo "   - Restart services: sudo systemctl restart iam-backend"
echo "5. Setup SSL: sudo certbot --nginx -d $DOMAIN"
echo ""
echo "🌐 Your application will be available at: https://$DOMAIN"
