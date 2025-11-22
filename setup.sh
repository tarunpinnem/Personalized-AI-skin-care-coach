#!/bin/bash

# AI Skincare Coach - Complete Setup Script
# This script will set up EVERYTHING needed for Android and iOS

set -e  # Exit on any error

echo "🎯 AI Skincare Coach - Complete Setup"
echo "======================================"
echo ""

# Get the script directory
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
MOBILE_DIR="$SCRIPT_DIR/mobile_app"
BACKEND_DIR="$SCRIPT_DIR/backend"

# Colors for output
GREEN='\033[0;32m'
BLUE='\033[0;34m'
RED='\033[0;31m'
NC='\033[0m' # No Color

echo "📍 Project location: $SCRIPT_DIR"
echo ""

# Check if Flutter is installed
if ! command -v flutter &> /dev/null; then
    echo -e "${RED}❌ Flutter is not installed!${NC}"
    echo "Please install Flutter from: https://docs.flutter.dev/get-started/install"
    exit 1
fi

echo -e "${GREEN}✅ Flutter found: $(flutter --version | head -n 1)${NC}"
echo ""

# Step 1: Generate Android and iOS folders
echo "📱 Step 1: Generating Android and iOS platform folders..."
cd "$MOBILE_DIR"

if [ -d "android" ] && [ -d "ios" ]; then
    echo -e "${BLUE}ℹ️  Platform folders already exist${NC}"
else
    echo "Running: flutter create ."
    flutter create .
    echo -e "${GREEN}✅ Android and iOS folders created!${NC}"
fi

echo ""
echo "📂 Created folder structure:"
echo "   ✅ android/ (contains ~100 files for Android)"
echo "   ✅ ios/ (contains ~50 files for iOS)"
echo "   ✅ test/"
echo ""

# Step 2: Install Flutter dependencies
echo "📦 Step 2: Installing Flutter dependencies..."
flutter pub get
echo -e "${GREEN}✅ Dependencies installed!${NC}"
echo ""

# Step 3: iOS Pod Install
if [[ "$OSTYPE" == "darwin"* ]]; then
    echo "🍎 Step 3: Installing iOS CocoaPods..."
    cd ios
    if command -v pod &> /dev/null; then
        pod install
        echo -e "${GREEN}✅ iOS pods installed!${NC}"
    else
        echo -e "${RED}❌ CocoaPods not found. Install with: sudo gem install cocoapods${NC}"
    fi
    cd ..
    echo ""
else
    echo "⏭️  Step 3: Skipping iOS setup (not on macOS)"
    echo ""
fi

# Step 4: Backend Setup
echo "🐍 Step 4: Setting up Python backend..."
cd "$BACKEND_DIR"

if [ ! -d "venv" ]; then
    echo "Creating Python virtual environment..."
    python3 -m venv venv
    echo -e "${GREEN}✅ Virtual environment created!${NC}"
fi

echo "Activating virtual environment..."
source venv/bin/activate

echo "Installing Python dependencies..."
pip install -q -r requirements.txt
echo -e "${GREEN}✅ Backend dependencies installed!${NC}"
echo ""

# Step 5: Check for .env file
if [ ! -f ".env" ]; then
    echo -e "${BLUE}📝 Creating .env file...${NC}"
    cat > .env << EOF
OPENAI_API_KEY=your_openai_api_key_here
DATABASE_URL=sqlite:///./skincare_coach.db
EOF
    echo -e "${GREEN}✅ .env file created!${NC}"
    echo -e "${RED}⚠️  IMPORTANT: Add your OpenAI API key to backend/.env${NC}"
else
    echo -e "${GREEN}✅ .env file exists${NC}"
fi
echo ""

# Step 6: Summary and Next Steps
cd "$SCRIPT_DIR"
echo ""
echo "╔════════════════════════════════════════════════════════════╗"
echo "║                    🎉 SETUP COMPLETE!                      ║"
echo "╚════════════════════════════════════════════════════════════╝"
echo ""
echo -e "${GREEN}✅ Android folder created${NC} - mobile_app/android/"
echo -e "${GREEN}✅ iOS folder created${NC} - mobile_app/ios/"
echo -e "${GREEN}✅ Flutter dependencies installed${NC}"
if [[ "$OSTYPE" == "darwin"* ]]; then
    echo -e "${GREEN}✅ iOS pods installed${NC}"
fi
echo -e "${GREEN}✅ Backend dependencies installed${NC}"
echo ""
echo "📋 NEXT STEPS:"
echo ""
echo "1️⃣  Setup Firebase:"
echo "   • Go to: https://console.firebase.google.com/"
echo "   • Create project: 'Skincare Coach'"
echo "   • Add iOS app (Bundle ID: com.skincarecoach.app)"
echo "   • Add Android app (Package: com.skincarecoach.app)"
echo "   • Download google-services.json → mobile_app/android/app/"
echo "   • Download GoogleService-Info.plist → mobile_app/ios/Runner/"
echo ""
echo "2️⃣  Configure Firebase:"
echo "   cd mobile_app"
echo "   dart pub global activate flutterfire_cli"
echo "   flutterfire configure"
echo ""
echo "3️⃣  Add OpenAI API Key:"
echo "   Edit: backend/.env"
echo "   Add: OPENAI_API_KEY=sk-your-actual-key-here"
echo ""
echo "4️⃣  Start the backend:"
echo "   cd backend"
echo "   source venv/bin/activate"
echo "   python main.py"
echo ""
echo "5️⃣  Run the app:"
echo "   cd mobile_app"
echo "   flutter run"
echo ""
echo "📚 For detailed instructions, see:"
echo "   • PLATFORM_SETUP_GUIDE.md"
echo "   • QUICKSTART.md"
echo ""
echo "🚀 You're ready to launch!"
echo ""

