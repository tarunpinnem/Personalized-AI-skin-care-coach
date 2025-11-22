# Quick Start Guide

## Get Your Skincare Coach Running in Minutes!

### Step 1: Backend Setup (5 minutes)

```bash
# Navigate to backend
cd backend

# Install Python dependencies
pip install -r requirements.txt

# Create your environment file
echo "OPENAI_API_KEY=your_key_here" > .env
echo "DATABASE_URL=sqlite:///./skincare_coach.db" >> .env

# Start the server
python main.py
```

✅ Backend running at `http://localhost:8000`

### Step 2: Firebase Setup (10 minutes)

1. Go to [Firebase Console](https://console.firebase.google.com/)
2. Click "Add Project"
3. Name it "Skincare Coach"
4. Enable Google Analytics (optional)
5. Once created, go to:
   - **Authentication** → Enable "Email/Password"
   - **Firestore Database** → Create database (start in test mode)
   - **Storage** → Get started

6. Add your mobile apps:
   - Click gear icon → Project Settings
   - Under "Your apps", add iOS and Android apps
   - Download config files:
     - `google-services.json` for Android
     - `GoogleService-Info.plist` for iOS

### Step 3: Mobile App Setup (5 minutes)

```bash
# Navigate to mobile app
cd mobile_app

# Install Flutter dependencies
flutter pub get

# Generate Firebase config
flutterfire configure

# Run the app
flutter run
```

### Step 4: Get Your OpenAI API Key (2 minutes)

1. Go to [OpenAI Platform](https://platform.openai.com/api-keys)
2. Create account / Sign in
3. Click "Create new secret key"
4. Copy the key
5. Paste it in `backend/.env`:
   ```
   OPENAI_API_KEY=sk-your-actual-key-here
   ```

## Testing the App

### Create Your First User

1. Open the app
2. Go through onboarding
3. Click "Sign Up"
4. Enter:
   - Username: testuser
   - Email: test@example.com
   - Password: test123

5. Complete profile setup:
   - Skin Type: Choose yours
   - Concerns: Select all that apply
   - Goals: What you want to achieve
   - Allergies: Any known sensitivities

### Try Key Features

#### Scan a Product
1. Tap "Scan" button
2. Take photo of any skincare product ingredient list
3. Get instant AI analysis!

#### Chat with Coach
1. Tap "Coach" in bottom nav
2. Ask: "What's the best routine for oily skin?"
3. Get personalized advice!

#### Log Your Skin
1. Tap "Log Today" floating button
2. Describe your skin condition
3. Set metrics (redness, dryness, etc.)
4. Save!

#### Build a Routine
1. Tap "My Routine"
2. Click "Build Personalized Routine"
3. Choose budget
4. Get AI-recommended products!

## Troubleshooting

### Backend Issues

**Error: "OpenAI API key not found"**
- Check that `.env` file exists in `backend/` folder
- Verify API key is correct (starts with `sk-`)
- Restart the backend server

**Error: "Module not found"**
```bash
pip install -r requirements.txt
```

### Mobile App Issues

**Error: "Firebase not configured"**
```bash
# Run this in mobile_app directory
flutterfire configure
```

**Error: "Google Services not found"**
- Make sure `google-services.json` is in `android/app/`
- Make sure `GoogleService-Info.plist` is in `ios/Runner/`

**Error: "ML Kit not working"**
- For iOS: Update Podfile minimum version to 12.0
- Run: `cd ios && pod install`

### Firebase Rules Setup

If you get permission errors, update Firestore rules:

```javascript
rules_version = '2';
service cloud.firestore {
  match /databases/{database}/documents {
    // User profiles
    match /user_profiles/{userId} {
      allow read, write: if request.auth != null && request.auth.uid == userId;
    }
    
    // Skin logs
    match /skin_logs/{logId} {
      allow read, write: if request.auth != null && resource.data.userId == request.auth.uid;
    }
    
    // Products
    match /products/{productId} {
      allow read, write: if request.auth != null && resource.data.userId == request.auth.uid;
    }
    
    // Routines
    match /routines/{routineId} {
      allow read, write: if request.auth != null && resource.data.userId == request.auth.uid;
    }
  }
}
```

## Production Deployment

### Backend (Heroku/Railway/Render)

1. Add `Procfile`:
```
web: uvicorn main:app --host 0.0.0.0 --port $PORT
```

2. Set environment variables in hosting platform

3. Deploy!

### Mobile App

#### iOS (TestFlight/App Store)
```bash
cd ios
pod install
cd ..
flutter build ios --release
```

#### Android (Play Store)
```bash
flutter build appbundle --release
```

## Cost Estimate

### Free Tier (Development)
- Firebase: Free tier generous for testing
- OpenAI: ~$5-10/month for moderate testing
- **Total: ~$10/month**

### Production (1000 active users)
- Firebase: ~$25/month
- OpenAI: ~$100-200/month (depends on usage)
- Hosting: ~$10-20/month
- **Total: ~$150-250/month**

## Next Steps

1. **Customize the AI**: Edit `backend/ai_coach.py` to adjust personality
2. **Add More Ingredients**: Expand `backend/ingredient_database.py`
3. **Improve UI**: Customize colors in `mobile_app/lib/main.dart`
4. **Add Features**: Follow the roadmap in README.md

## Need Help?

- Check the main README.md for detailed documentation
- Review Firebase documentation: https://firebase.google.com/docs
- Flutter documentation: https://docs.flutter.dev
- OpenAI API docs: https://platform.openai.com/docs

**Happy Skincare Coaching! 🧴✨**

