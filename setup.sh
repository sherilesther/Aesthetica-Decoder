#!/bin/bash

# Aesthetica Decoder Setup Script

echo "🎨 Setting up Aesthetica Decoder..."

# Check Python version
echo "Checking Python version..."
python3 --version

# Check Node.js version
echo "Checking Node.js version..."
if command -v node &> /dev/null; then
    NODE_VERSION=$(node -v | cut -d'v' -f2 | cut -d'.' -f1)
    if [ "$NODE_VERSION" -lt 18 ]; then
        echo "⚠️  WARNING: Node.js version is too old. Next.js 14 requires Node.js >= 18.17.0"
        echo "   Current version: $(node -v)"
        echo "   Please upgrade Node.js: https://nodejs.org/"
        echo ""
        read -p "Continue anyway? (y/n) " -n 1 -r
        echo
        if [[ ! $REPLY =~ ^[Yy]$ ]]; then
            exit 1
        fi
    fi
else
    echo "❌ Node.js not found. Please install Node.js >= 18.17.0"
    exit 1
fi

# Backend setup
echo "📦 Setting up backend..."
cd backend
if [ ! -d "venv" ]; then
    python3 -m venv venv
fi
source venv/bin/activate
pip install --upgrade pip
echo "Installing Python dependencies (this may take a few minutes)..."
pip install -r requirements.txt
if [ $? -eq 0 ]; then
    echo "✅ Backend dependencies installed successfully"
else
    echo "❌ Backend setup failed. Check error messages above."
    cd ..
    exit 1
fi
cd ..

# Frontend setup
echo "📦 Setting up frontend..."
cd frontend
if [ ! -d "node_modules" ]; then
    echo "Installing Node.js dependencies (this may take a few minutes)..."
    npm install
    if [ $? -eq 0 ]; then
        echo "✅ Frontend dependencies installed successfully"
    else
        echo "❌ Frontend setup failed. Check error messages above."
        echo "   You may need to upgrade Node.js to version 18 or higher."
        cd ..
        exit 1
    fi
else
    echo "✅ Frontend dependencies already installed"
fi
cd ..

echo "✅ Setup complete!"
echo ""
echo "To run the application:"
echo "1. Backend: cd backend && source venv/bin/activate && uvicorn main:app --reload"
echo "2. Frontend: cd frontend && npm run dev"
echo ""
echo "Backend will run on http://localhost:8000"
echo "Frontend will run on http://localhost:3000"

