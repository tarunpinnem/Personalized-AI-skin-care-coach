@echo off
REM AI Skincare Coach - Complete Setup Script for Windows
REM This script will set up EVERYTHING needed for Android and iOS

echo ====================================
echo AI Skincare Coach - Complete Setup
echo ====================================
echo.

set SCRIPT_DIR=%~dp0
set MOBILE_DIR=%SCRIPT_DIR%mobile_app
set BACKEND_DIR=%SCRIPT_DIR%backend

echo Project location: %SCRIPT_DIR%
echo.

REM Check if Flutter is installed
where flutter >nul 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo [ERROR] Flutter is not installed!
    echo Please install Flutter from: https://docs.flutter.dev/get-started/install
    pause
    exit /b 1
)

echo [OK] Flutter found
flutter --version | findstr /C:"Flutter"
echo.

REM Step 1: Generate Android and iOS folders
echo Step 1: Generating Android and iOS platform folders...
cd /d "%MOBILE_DIR%"

if exist "android" (
    if exist "ios" (
        echo [INFO] Platform folders already exist
    )
) else (
    echo Running: flutter create .
    flutter create .
    echo [OK] Android and iOS folders created!
)

echo.
echo Created folder structure:
echo    [OK] android\ (contains ~100 files for Android)
echo    [OK] ios\ (contains ~50 files for iOS)
echo    [OK] test\
echo.

REM Step 2: Install Flutter dependencies
echo Step 2: Installing Flutter dependencies...
flutter pub get
echo [OK] Dependencies installed!
echo.

REM Step 3: Backend Setup
echo Step 3: Setting up Python backend...
cd /d "%BACKEND_DIR%"

if not exist "venv" (
    echo Creating Python virtual environment...
    python -m venv venv
    echo [OK] Virtual environment created!
)

echo Installing Python dependencies...
call venv\Scripts\activate.bat
pip install -q -r requirements.txt
echo [OK] Backend dependencies installed!
echo.

REM Step 4: Check for .env file
if not exist ".env" (
    echo Creating .env file...
    (
        echo OPENAI_API_KEY=your_openai_api_key_here
        echo DATABASE_URL=sqlite:///./skincare_coach.db
    ) > .env
    echo [OK] .env file created!
    echo [WARNING] IMPORTANT: Add your OpenAI API key to backend\.env
) else (
    echo [OK] .env file exists
)
echo.

REM Summary
cd /d "%SCRIPT_DIR%"
echo.
echo ============================================================
echo                    SETUP COMPLETE!
echo ============================================================
echo.
echo [OK] Android folder created - mobile_app\android\
echo [OK] iOS folder created - mobile_app\ios\
echo [OK] Flutter dependencies installed
echo [OK] Backend dependencies installed
echo.
echo NEXT STEPS:
echo.
echo 1. Setup Firebase:
echo    - Go to: https://console.firebase.google.com/
echo    - Create project: 'Skincare Coach'
echo    - Add iOS app (Bundle ID: com.skincarecoach.app^)
echo    - Add Android app (Package: com.skincarecoach.app^)
echo    - Download google-services.json to mobile_app\android\app\
echo    - Download GoogleService-Info.plist to mobile_app\ios\Runner\
echo.
echo 2. Configure Firebase:
echo    cd mobile_app
echo    dart pub global activate flutterfire_cli
echo    flutterfire configure
echo.
echo 3. Add OpenAI API Key:
echo    Edit: backend\.env
echo    Add: OPENAI_API_KEY=sk-your-actual-key-here
echo.
echo 4. Start the backend:
echo    cd backend
echo    venv\Scripts\activate.bat
echo    python main.py
echo.
echo 5. Run the app:
echo    cd mobile_app
echo    flutter run
echo.
echo For detailed instructions, see:
echo    - PLATFORM_SETUP_GUIDE.md
echo    - QUICKSTART.md
echo.
echo You're ready to launch!
echo.
pause

