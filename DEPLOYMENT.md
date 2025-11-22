# Deployment Guide

## Backend Deployment Options

### Option 1: Railway (Recommended - Easy & Free Tier)

1. **Sign up**: Go to [Railway.app](https://railway.app)

2. **Deploy from GitHub**:
   - Connect your GitHub repository
   - Select the `backend` folder
   - Add environment variables:
     ```
     OPENAI_API_KEY=your_key_here
     DATABASE_URL=postgresql://...  # Railway provides this
     ```

3. **Configure Start Command**:
   ```
   uvicorn main:app --host 0.0.0.0 --port $PORT
   ```

4. **Done!** Railway gives you a URL like: `https://your-app.railway.app`

---

### Option 2: Render

1. Create account at [Render.com](https://render.com)
2. New → Web Service
3. Connect repo, select `backend` directory
4. Configure:
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `uvicorn main:app --host 0.0.0.0 --port $PORT`
5. Add environment variables
6. Deploy!

---

### Option 3: Heroku

1. Install [Heroku CLI](https://devcenter.heroku.com/articles/heroku-cli)

2. Create `Procfile` in backend/:
   ```
   web: uvicorn main:app --host 0.0.0.0 --port $PORT
   ```

3. Deploy:
   ```bash
   heroku login
   heroku create skincare-coach-api
   git subtree push --prefix backend heroku main
   heroku config:set OPENAI_API_KEY=your_key_here
   ```

---

### Option 4: Google Cloud Run (Serverless)

1. Create `Dockerfile` in backend/:
   ```dockerfile
   FROM python:3.9-slim
   WORKDIR /app
   COPY requirements.txt .
   RUN pip install -r requirements.txt
   COPY . .
   CMD uvicorn main:app --host 0.0.0.0 --port $PORT
   ```

2. Deploy:
   ```bash
   gcloud run deploy skincare-coach \
     --source . \
     --platform managed \
     --region us-central1 \
     --allow-unauthenticated
   ```

---

## Mobile App Deployment

### iOS Deployment (App Store)

#### Prerequisites:
- Apple Developer Account ($99/year)
- Mac with Xcode installed

#### Steps:

1. **Update Version**:
   Edit `pubspec.yaml`:
   ```yaml
   version: 1.0.0+1
   ```

2. **Update Bundle ID**:
   - Open `ios/Runner.xcworkspace` in Xcode
   - Select Runner → General
   - Change Bundle Identifier: `com.yourcompany.skincarecoach`

3. **Setup Signing**:
   - Xcode → Signing & Capabilities
   - Team: Select your Apple Developer team
   - Automatically manage signing: ✓

4. **Build Archive**:
   ```bash
   flutter build ios --release
   ```
   
   Or in Xcode:
   - Product → Archive
   - Wait for build to complete

5. **Upload to App Store Connect**:
   - Window → Organizer
   - Select your archive
   - Click "Distribute App"
   - Follow the wizard

6. **Submit for Review**:
   - Go to [App Store Connect](https://appstoreconnect.apple.com)
   - Fill in app information
   - Submit for review
   - Wait 1-3 days for approval

---

### Android Deployment (Google Play Store)

#### Prerequisites:
- Google Play Developer Account ($25 one-time)

#### Steps:

1. **Generate Signing Key**:
   ```bash
   keytool -genkey -v -keystore ~/upload-keystore.jks \
     -keyalg RSA -keysize 2048 -validity 10000 \
     -alias upload
   ```

2. **Configure Signing**:
   Create `android/key.properties`:
   ```properties
   storePassword=<password>
   keyPassword=<password>
   keyAlias=upload
   storeFile=<path-to-your-keystore>
   ```

3. **Update `android/app/build.gradle`**:
   ```gradle
   def keystoreProperties = new Properties()
   def keystorePropertiesFile = rootProject.file('key.properties')
   if (keystorePropertiesFile.exists()) {
       keystoreProperties.load(new FileInputStream(keystorePropertiesFile))
   }

   android {
       ...
       signingConfigs {
           release {
               keyAlias keystoreProperties['keyAlias']
               keyPassword keystoreProperties['keyPassword']
               storeFile keystoreProperties['storeFile'] ? file(keystoreProperties['storeFile']) : null
               storePassword keystoreProperties['storePassword']
           }
       }
       buildTypes {
           release {
               signingConfig signingConfigs.release
           }
       }
   }
   ```

4. **Build App Bundle**:
   ```bash
   flutter build appbundle --release
   ```
   
   Output: `build/app/outputs/bundle/release/app-release.aab`

5. **Upload to Play Console**:
   - Go to [Google Play Console](https://play.google.com/console)
   - Create new app
   - Fill in app details
   - Upload AAB file
   - Complete content rating questionnaire
   - Submit for review
   - Wait 3-7 days for approval

---

## Firebase Production Setup

### Security Rules

#### Firestore:
```javascript
rules_version = '2';
service cloud.firestore {
  match /databases/{database}/documents {
    // Helper functions
    function isSignedIn() {
      return request.auth != null;
    }
    
    function isOwner(userId) {
      return isSignedIn() && request.auth.uid == userId;
    }
    
    // User profiles
    match /user_profiles/{userId} {
      allow read, write: if isOwner(userId);
    }
    
    // Skin logs
    match /skin_logs/{logId} {
      allow read, write: if isSignedIn() && 
        resource.data.userId == request.auth.uid;
    }
    
    // Products
    match /products/{productId} {
      allow read, write: if isSignedIn() && 
        resource.data.userId == request.auth.uid;
    }
    
    // Routines
    match /routines/{routineId} {
      allow read, write: if isSignedIn() && 
        resource.data.userId == request.auth.uid;
    }
  }
}
```

#### Storage:
```javascript
rules_version = '2';
service firebase.storage {
  match /b/{bucket}/o {
    match /users/{userId}/{allPaths=**} {
      allow read, write: if request.auth != null && 
        request.auth.uid == userId;
    }
  }
}
```

---

## Environment Configuration

### Update API Base URL

In `mobile_app/lib/services/ai_service.dart`:

```dart
// Development
AIService({this.baseUrl = 'http://localhost:8000'})

// Production
AIService({this.baseUrl = 'https://your-api.railway.app'})
```

Or use environment-based configuration:

```dart
final String baseUrl = const String.fromEnvironment(
  'API_URL',
  defaultValue: 'http://localhost:8000'
);
```

Then build with:
```bash
flutter build appbundle --dart-define=API_URL=https://your-api.railway.app
```

---

## Monitoring & Analytics

### Firebase Analytics

Already integrated! View in Firebase Console:
- User engagement
- Screen views
- Custom events

### Backend Monitoring

Add Sentry for error tracking:

```python
# requirements.txt
sentry-sdk[fastapi]

# main.py
import sentry_sdk
sentry_sdk.init(dsn="your-sentry-dsn")
```

---

## Cost Optimization

### Backend:
- Use Railway/Render free tier (enough for MVP)
- Upgrade only when needed
- Cache OpenAI responses to reduce costs

### Firebase:
- Start with Spark (free) plan
- Monitor usage in Firebase Console
- Upgrade to Blaze (pay-as-you-go) only when needed

### OpenAI:
- Set monthly billing limits
- Cache common queries
- Use GPT-3.5-turbo for simpler queries

---

## Pre-Launch Checklist

### Backend:
- [ ] Environment variables configured
- [ ] Database migrations run
- [ ] Health check endpoint working
- [ ] HTTPS enabled
- [ ] CORS configured correctly
- [ ] Error monitoring setup

### Mobile App:
- [ ] API URL updated to production
- [ ] Firebase production config
- [ ] App icons and splash screens
- [ ] Privacy policy link added
- [ ] Terms of service added
- [ ] App Store screenshots prepared
- [ ] Testing on real devices

### Legal:
- [ ] Privacy policy written
- [ ] Terms of service written
- [ ] Medical disclaimer prominent
- [ ] GDPR compliance (if EU users)

---

## Post-Launch

1. **Monitor**:
   - Firebase Analytics
   - Error rates in Sentry
   - OpenAI API costs
   - User feedback

2. **Iterate**:
   - Fix critical bugs within 24 hours
   - Release updates every 2 weeks
   - Respond to user reviews

3. **Scale**:
   - Upgrade backend when needed
   - Optimize slow queries
   - Add caching layer

---

## Support

- **Backend Issues**: Check Railway/Render logs
- **Mobile Issues**: Check Firebase Crashlytics
- **API Issues**: Monitor OpenAI usage dashboard

**Good luck with your launch! 🚀**

