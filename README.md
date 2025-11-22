# AI Skincare Coach

A comprehensive mobile application that provides personalized skincare coaching using AI, OCR technology, and intelligent product analysis.

## 🌟 Features

### Core Features
- **Personalized Skin Coaching**: AI-powered recommendations based on your unique skin profile
- **OCR Product Scanning**: Instantly scan ingredient lists and get safety analysis
- **Daily Skin Logging**: Track your skin condition and see progress over time
- **Pattern Detection**: AI identifies correlations between products and skin changes
- **Routine Builder**: Get personalized routine recommendations based on goals and budget
- **Stacking Safety Score**: Analyzes your complete routine for conflicts and safety
- **Real-time Chat**: Ask questions and get expert skincare advice anytime

### Advanced Capabilities
- Ingredient database with comedogenicity ratings
- Medical prescription scanning and tracking
- Progress visualization and trend analysis
- Multi-product conflict detection
- Budget-conscious product recommendations
- Allergy and sensitivity tracking

## 🛠 Tech Stack

### Mobile App (Flutter)
- **Framework**: Flutter 3.0+
- **State Management**: Provider
- **Firebase**: Auth, Firestore, Cloud Functions, Analytics
- **Google ML Kit**: Text Recognition, Face Detection
- **Camera**: Camera & Image Picker plugins
- **HTTP Client**: Dio

### Backend (Python)
- **Framework**: FastAPI
- **Database**: SQLAlchemy with SQLite (can use PostgreSQL in production)
- **AI**: OpenAI GPT-4 Turbo
- **OCR**: Pytesseract (server-side backup)
- **Authentication**: Firebase Admin SDK

## 📁 Project Structure

```
skincare-coach/
├── mobile_app/                 # Flutter mobile application
│   ├── lib/
│   │   ├── main.dart
│   │   ├── screens/           # UI screens
│   │   │   ├── splash_screen.dart
│   │   │   ├── onboarding_screen.dart
│   │   │   ├── profile_setup_screen.dart
│   │   │   ├── home_screen.dart
│   │   │   ├── chat_screen.dart
│   │   │   ├── scan_screen.dart
│   │   │   ├── log_screen.dart
│   │   │   └── routine_screen.dart
│   │   └── services/          # Business logic
│   │       ├── auth_service.dart
│   │       ├── profile_service.dart
│   │       ├── ocr_service.dart
│   │       ├── ai_service.dart
│   │       └── log_service.dart
│   └── pubspec.yaml
│
└── backend/                   # Python FastAPI backend
    ├── main.py               # API endpoints
    ├── models.py             # Database models
    ├── database.py           # Database configuration
    ├── ai_coach.py           # AI integration
    ├── ocr_processor.py      # OCR processing
    ├── ingredient_database.py # Ingredient knowledge base
    └── requirements.txt
```

## 🚀 Getting Started

### Prerequisites

#### For Mobile App:
- Flutter SDK 3.0 or higher
- Android Studio / Xcode
- Firebase account
- Google ML Kit enabled

#### For Backend:
- Python 3.9+
- OpenAI API key
- Tesseract OCR (optional)

### Installation

#### 1. Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
cp .env.example .env
# Add your OpenAI API key to .env

# Run the server
python main.py
```

The API will be available at `http://localhost:8000`

#### 2. Mobile App Setup

```bash
cd mobile_app

# Install dependencies
flutter pub get

# Run on emulator/device
flutter run
```

### Firebase Setup

1. Create a new Firebase project at [Firebase Console](https://console.firebase.google.com/)
2. Enable Authentication (Email/Password)
3. Enable Firestore Database
4. Enable Cloud Storage
5. Add your iOS/Android apps to the project
6. Download `google-services.json` (Android) and `GoogleService-Info.plist` (iOS)
7. Place configuration files in the appropriate directories:
   - Android: `android/app/google-services.json`
   - iOS: `ios/Runner/GoogleService-Info.plist`

8. Run FlutterFire CLI to generate Firebase options:
```bash
flutterfire configure
```

### Google ML Kit Setup

Google ML Kit is included in the dependencies. For iOS, you may need to update your Podfile:

```ruby
platform :ios, '12.0'
```

## 🔑 API Keys & Credentials

### Required Credentials:

| Service | Purpose | How to Get |
|---------|---------|------------|
| OpenAI API Key | AI coach responses | [OpenAI Platform](https://platform.openai.com/) |
| Firebase Project | Auth, Database, Storage | [Firebase Console](https://console.firebase.google.com/) |
| Google ML Kit | OCR on device | Included with Firebase |
| Apple Developer | iOS deployment | [Apple Developer](https://developer.apple.com/) ($99/year) |
| Google Play | Android deployment | [Google Play Console](https://play.google.com/console) ($25 one-time) |

## 📱 App Features Walkthrough

### 1. Onboarding & Profile Setup
- Beautiful onboarding screens explaining features
- Step-by-step profile creation
- Skin type, concerns, goals, and allergies collection

### 2. Home Dashboard
- Quick stats and recent logs
- Quick actions (Scan, Chat, Routine, Progress)
- Personalized welcome message

### 3. OCR Scanning
- Camera integration for real-time scanning
- Ingredient list extraction
- Instant AI analysis with safety ratings
- Product saving for future reference

### 4. AI Chat Coach
- Natural language conversation
- Context-aware responses based on user profile
- Educational and supportive tone
- Pattern recognition and recommendations

### 5. Daily Logging
- Track skin condition daily
- Mood tracking
- Metric sliders (redness, dryness, irritation)
- Photo attachment support

### 6. Routine Builder
- Stacking safety score calculation
- AI-powered routine recommendations
- Budget-based suggestions
- Step-by-step routine management

## 🏗 Architecture

### Mobile App Architecture
```
┌─────────────────┐
│   Flutter UI    │
└────────┬────────┘
         │
┌────────▼────────────────────┐
│   Services Layer            │
│  - Auth                     │
│  - Profile Management       │
│  - OCR (Google ML Kit)      │
│  - AI Communication         │
│  - Logging                  │
└────────┬────────────────────┘
         │
┌────────▼────────┐
│   Firebase      │
│  - Auth         │
│  - Firestore    │
│  - Storage      │
└─────────────────┘
```

### Backend Architecture
```
┌──────────────┐
│  FastAPI     │
│  Endpoints   │
└──────┬───────┘
       │
┌──────▼────────────────────┐
│   Business Logic          │
│  - AI Coach (GPT-4)       │
│  - Ingredient Analysis    │
│  - Pattern Detection      │
│  - OCR Processing         │
└──────┬────────────────────┘
       │
┌──────▼───────┐
│  SQLAlchemy  │
│  Database    │
└──────────────┘
```

## 🔒 Security & Privacy

- All user data encrypted in transit (HTTPS)
- Firebase Authentication for secure login
- Firestore security rules for data protection
- No medical diagnoses provided - educational only
- Clear disclaimers for medical consultation
- User data kept private and never shared

## 🎨 Design Philosophy

- **Supportive**: Encouraging and non-judgmental tone
- **Educational**: Clear explanations of ingredients and concepts
- **Accessible**: Simple language, avoiding jargon
- **Beautiful**: Modern, clean UI with smooth animations
- **Trustworthy**: Evidence-based recommendations with sources

## 📊 Firestore Data Structure

```
users/
  {userId}/
    - username
    - email
    - createdAt

user_profiles/
  {userId}/
    - skinType
    - skinConcerns[]
    - skinGoals[]
    - allergies[]
    - medications[]
    - lifestyleFactors{}

skin_logs/
  {logId}/
    - userId
    - logDate
    - conditionDescription
    - mood
    - rednessLevel
    - breakoutCount
    - drynessLevel
    - irritationLevel
    - productsUsed[]

products/
  {productId}/
    - userId
    - name
    - brand
    - category
    - ingredients[]
    - safetyAnalysis{}

routines/
  {routineId}/
    - userId
    - name
    - routineType (AM/PM)
    - steps[]
    - stackingScore
```

## 🚦 Development Roadmap

### MVP (Current)
- ✅ User authentication
- ✅ Profile management
- ✅ OCR scanning
- ✅ AI chat
- ✅ Daily logging
- ✅ Routine builder

### V1.1 (Planned)
- Photo-based skin analysis
- Progress charts and trends
- Product database integration
- Push notifications
- Offline mode

### V1.2 (Future)
- Voice chat support
- Community features
- Dermatologist directory
- Advanced pattern AI
- Wearable integration

## 🧪 Testing

```bash
# Backend tests
cd backend
pytest

# Flutter tests
cd mobile_app
flutter test
```

## 📝 Environment Variables

### Backend `.env`
```
OPENAI_API_KEY=your_openai_key
DATABASE_URL=sqlite:///./skincare_coach.db
```

### Mobile App
Configure through Firebase and FlutterFire CLI

## 🤝 Contributing

This is a personal project, but suggestions and feedback are welcome!

## 📄 License

All rights reserved.

## ⚠️ Disclaimer

This app is for educational and informational purposes only. It does not provide medical advice, diagnosis, or treatment. Always consult with a qualified dermatologist for medical concerns.

## 📧 Support

For questions or issues, please create an issue in the repository.

## 🙏 Acknowledgments

- OpenAI for GPT-4 API
- Google for ML Kit and Firebase
- Flutter team for the amazing framework
- Dermatology and cosmetic chemistry research communities

---

**Built with ❤️ for healthier skin**

# Personalized-AI-skin-care-coach
