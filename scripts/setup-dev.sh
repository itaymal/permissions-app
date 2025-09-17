#!/bin/bash

# IAM Platform Development Setup Script
# This script sets up the development environment for the IAM Platform

set -e

echo "🚀 Setting up IAM Platform Development Environment"
echo "================================================="

# Check prerequisites
echo "📋 Checking prerequisites..."

# Check Python
if ! command -v python3.11 &> /dev/null; then
    echo "❌ Python 3.11 is required but not installed."
    exit 1
fi

# Check Node.js
if ! command -v node &> /dev/null; then
    echo "❌ Node.js is required but not installed."
    exit 1
fi

# Check PostgreSQL
if ! command -v psql &> /dev/null; then
    echo "❌ PostgreSQL is required but not installed."
    exit 1
fi

echo "✅ All prerequisites found"

# Setup Backend
echo "🐍 Setting up Python backend..."
cd backend

# Create virtual environment
if [ ! -d "venv" ]; then
    python3.11 -m venv venv
fi

# Activate virtual environment
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create .env file if it doesn't exist
if [ ! -f ".env" ]; then
    cp .env.example .env
    echo "📝 Created backend .env file - please update with your configuration"
fi

cd ..

# Setup Frontend
echo "⚛️  Setting up React frontend..."
cd frontend

# Install dependencies
npm install

# Create .env file if it doesn't exist
if [ ! -f ".env" ]; then
    cp .env.example .env
    echo "📝 Created frontend .env file - please update with your configuration"
fi

cd ..

# Database setup
echo "🗄️  Setting up database..."
echo "Please ensure PostgreSQL is running and create the database:"
echo "  createdb iam_platform"
echo "  createuser iam_user"
echo "  psql -c \"ALTER USER iam_user PASSWORD 'iam_password';\""
echo ""

# Instructions
echo "✅ Development environment setup complete!"
echo ""
echo "📋 Next steps:"
echo "1. Update backend/.env with your configuration (Google OAuth, GCP, etc.)"
echo "2. Update frontend/.env with your configuration"
echo "3. Create and configure the PostgreSQL database"
echo "4. Run database migrations: cd backend && source venv/bin/activate && alembic upgrade head"
echo "5. Start the backend: cd backend && source venv/bin/activate && uvicorn main:app --reload"
echo "6. Start the frontend: cd frontend && npm run dev"
echo ""
echo "🌐 Access the application at http://localhost:3000"
