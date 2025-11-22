from fastapi import FastAPI, Depends, HTTPException, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List, Optional
from pydantic import BaseModel
from datetime import datetime, timedelta
import json

from database import get_db, engine, Base
from models import User, UserProfile, SkinLog, Product, Routine, Conversation
from ai_coach import AICoach
from ocr_processor import OCRProcessor
from ingredient_database import assess_ingredient_safety, get_ingredient_info

# Create database tables
Base.metadata.create_all(bind=engine)

# Initialize FastAPI app
app = FastAPI(title="Skincare Coach AI API", version="1.0.0")

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize services
ai_coach = AICoach()
ocr_processor = OCRProcessor()

# Pydantic models for API
class UserCreate(BaseModel):
    username: str
    email: Optional[str] = None
    firebase_uid: Optional[str] = None

class UserProfileUpdate(BaseModel):
    skin_type: Optional[str] = None
    skin_concerns: Optional[List[str]] = None
    allergies: Optional[List[str]] = None
    skin_goals: Optional[List[str]] = None
    medical_conditions: Optional[List[str]] = None
    medications: Optional[List[str]] = None
    lifestyle_factors: Optional[dict] = None
    notes: Optional[str] = None

class SkinLogCreate(BaseModel):
    condition_description: str
    mood: Optional[str] = None
    redness_level: Optional[int] = None
    breakout_count: Optional[int] = None
    dryness_level: Optional[int] = None
    irritation_level: Optional[int] = None
    products_used: Optional[List[str]] = None

class ProductCreate(BaseModel):
    name: str
    brand: Optional[str] = None
    category: Optional[str] = None
    ingredients: List[str]
    notes: Optional[str] = None

class ChatMessage(BaseModel):
    message: str
    firebase_uid: str

class RoutineCreate(BaseModel):
    name: str
    routine_type: str
    steps: List[dict]

# ============= ENDPOINTS =============

@app.get("/")
def root():
    return {"message": "Skincare Coach AI API", "version": "1.0.0", "status": "running"}

@app.get("/health")
def health_check():
    return {"status": "healthy", "timestamp": datetime.utcnow().isoformat()}

# User Management
@app.post("/users/")
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    """Create a new user"""
    existing_user = db.query(User).filter(
        (User.username == user.username) | 
        (User.firebase_uid == user.firebase_uid)
    ).first()
    
    if existing_user:
        return existing_user
    
    new_user = User(
        username=user.username,
        email=user.email,
        firebase_uid=user.firebase_uid
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    
    # Create empty profile
    profile = UserProfile(user_id=new_user.id)
    db.add(profile)
    db.commit()
    
    return new_user

@app.get("/users/firebase/{firebase_uid}")
def get_user_by_firebase_uid(firebase_uid: str, db: Session = Depends(get_db)):
    """Get user by Firebase UID"""
    user = db.query(User).filter(User.firebase_uid == firebase_uid).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

# Profile Management
@app.get("/users/firebase/{firebase_uid}/profile")
def get_profile_by_firebase_uid(firebase_uid: str, db: Session = Depends(get_db)):
    """Get user's skin profile"""
    user = db.query(User).filter(User.firebase_uid == firebase_uid).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    profile = db.query(UserProfile).filter(UserProfile.user_id == user.id).first()
    if not profile:
        raise HTTPException(status_code=404, detail="Profile not found")
    return profile

@app.put("/users/firebase/{firebase_uid}/profile")
def update_profile_by_firebase_uid(firebase_uid: str, profile_update: UserProfileUpdate, db: Session = Depends(get_db)):
    """Update user's skin profile"""
    user = db.query(User).filter(User.firebase_uid == firebase_uid).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    profile = db.query(UserProfile).filter(UserProfile.user_id == user.id).first()
    if not profile:
        raise HTTPException(status_code=404, detail="Profile not found")
    
    update_data = profile_update.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(profile, field, value)
    
    profile.updated_at = datetime.utcnow()
    db.commit()
    db.refresh(profile)
    
    return profile

# Skin Logs
@app.post("/users/firebase/{firebase_uid}/logs")
def create_log(firebase_uid: str, log: SkinLogCreate, db: Session = Depends(get_db)):
    """Create a daily skin log"""
    user = db.query(User).filter(User.firebase_uid == firebase_uid).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    new_log = SkinLog(user_id=user.id, **log.dict())
    db.add(new_log)
    db.commit()
    db.refresh(new_log)
    
    return new_log

@app.get("/users/firebase/{firebase_uid}/logs")
def get_logs(firebase_uid: str, days: int = 30, db: Session = Depends(get_db)):
    """Get user's skin logs"""
    user = db.query(User).filter(User.firebase_uid == firebase_uid).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    since_date = datetime.utcnow() - timedelta(days=days)
    logs = db.query(SkinLog).filter(
        SkinLog.user_id == user.id,
        SkinLog.log_date >= since_date
    ).order_by(SkinLog.log_date.desc()).all()
    
    return logs

@app.get("/users/firebase/{firebase_uid}/logs/analysis")
def analyze_logs(firebase_uid: str, db: Session = Depends(get_db)):
    """Get AI analysis of user's progress"""
    user = db.query(User).filter(User.firebase_uid == firebase_uid).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    logs = db.query(SkinLog).filter(SkinLog.user_id == user.id).order_by(SkinLog.log_date.desc()).limit(14).all()
    
    if not logs:
        return {"message": "No logs to analyze yet. Start logging your skin condition daily!"}
    
    profile = db.query(UserProfile).filter(UserProfile.user_id == user.id).first()
    profile_dict = {
        "skin_type": profile.skin_type,
        "skin_concerns": profile.skin_concerns or [],
        "skin_goals": profile.skin_goals or []
    }
    
    log_data = [
        {"date": log.log_date.strftime("%Y-%m-%d"), "description": log.condition_description}
        for log in reversed(logs)
    ]
    
    analysis = ai_coach.analyze_progress(log_data, profile_dict)
    
    return {"analysis": analysis, "logs_analyzed": len(logs)}

# Products
@app.post("/users/firebase/{firebase_uid}/products")
def add_product(firebase_uid: str, product: ProductCreate, db: Session = Depends(get_db)):
    """Add a product and get safety analysis"""
    user = db.query(User).filter(User.firebase_uid == firebase_uid).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    profile = db.query(UserProfile).filter(UserProfile.user_id == user.id).first()
    profile_dict = {
        "skin_type": profile.skin_type,
        "skin_concerns": profile.skin_concerns or [],
        "skin_goals": profile.skin_goals or [],
        "allergies": profile.allergies or []
    }
    
    ingredient_analysis = []
    for ingredient in product.ingredients:
        assessment = assess_ingredient_safety(ingredient, profile_dict)
        ingredient_analysis.append({
            "ingredient": ingredient,
            "status": assessment["status"],
            "reasons": assessment["reasons"]
        })
    
    ai_analysis = ai_coach.analyze_ingredient_list(product.ingredients, profile_dict, product.name)
    
    new_product = Product(
        user_id=user.id,
        name=product.name,
        brand=product.brand,
        category=product.category,
        ingredients=product.ingredients,
        notes=product.notes
    )
    db.add(new_product)
    db.commit()
    db.refresh(new_product)
    
    return {
        "product": new_product,
        "ingredient_analysis": ingredient_analysis,
        "ai_analysis": ai_analysis
    }

@app.get("/users/firebase/{firebase_uid}/products")
def get_products(firebase_uid: str, db: Session = Depends(get_db)):
    """Get user's products"""
    user = db.query(User).filter(User.firebase_uid == firebase_uid).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    products = db.query(Product).filter(Product.user_id == user.id).all()
    return products

# Routines
@app.post("/users/firebase/{firebase_uid}/routines")
def create_routine(firebase_uid: str, routine: RoutineCreate, db: Session = Depends(get_db)):
    """Create a routine and calculate stacking safety score"""
    user = db.query(User).filter(User.firebase_uid == firebase_uid).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    profile = db.query(UserProfile).filter(UserProfile.user_id == user.id).first()
    profile_dict = {
        "skin_type": profile.skin_type,
        "skin_concerns": profile.skin_concerns or []
    }
    
    stacking_analysis = ai_coach.calculate_stacking_score(routine.steps, profile_dict)
    
    new_routine = Routine(
        user_id=user.id,
        name=routine.name,
        routine_type=routine.routine_type,
        steps=routine.steps,
        stacking_score=stacking_analysis.get("score"),
        stacking_analysis=stacking_analysis
    )
    db.add(new_routine)
    db.commit()
    db.refresh(new_routine)
    
    return {
        "routine": new_routine,
        "stacking_analysis": stacking_analysis
    }

@app.post("/users/firebase/{firebase_uid}/routines/build")
def build_routine(firebase_uid: str, budget: str = "moderate", preferences: dict = {}, db: Session = Depends(get_db)):
    """Build a personalized routine"""
    user = db.query(User).filter(User.firebase_uid == firebase_uid).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    profile = db.query(UserProfile).filter(UserProfile.user_id == user.id).first()
    profile_dict = {
        "skin_type": profile.skin_type,
        "skin_concerns": profile.skin_concerns or [],
        "skin_goals": profile.skin_goals or []
    }
    
    routine_plan = ai_coach.build_personalized_routine(profile_dict, budget, preferences)
    
    return {"routine_plan": routine_plan}

# Chat Interface
@app.post("/chat")
def chat(message: ChatMessage, db: Session = Depends(get_db)):
    """Chat with the AI coach"""
    user = db.query(User).filter(User.firebase_uid == message.firebase_uid).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    history = db.query(Conversation).filter(
        Conversation.user_id == user.id
    ).order_by(Conversation.timestamp.desc()).limit(20).all()
    
    conversation_history = [
        {"role": msg.role, "content": msg.content}
        for msg in reversed(history)
    ]
    
    profile = db.query(UserProfile).filter(UserProfile.user_id == user.id).first()
    profile_dict = {
        "skin_type": profile.skin_type,
        "skin_concerns": profile.skin_concerns or [],
        "skin_goals": profile.skin_goals or [],
        "allergies": profile.allergies or [],
        "medications": profile.medications or []
    }
    
    recent_logs = db.query(SkinLog).filter(
        SkinLog.user_id == user.id
    ).order_by(SkinLog.log_date.desc()).limit(5).all()
    
    log_data = [
        {"date": log.log_date.strftime("%Y-%m-%d"), "description": log.condition_description}
        for log in recent_logs
    ]
    
    products = db.query(Product).filter(Product.user_id == user.id).all()
    product_data = [{"name": p.name, "category": p.category} for p in products]
    
    context = {
        "recent_logs": log_data,
        "current_products": product_data
    }
    
    response = ai_coach.get_response(message.message, conversation_history, profile_dict, context)
    
    user_msg = Conversation(user_id=user.id, role="user", content=message.message)
    assistant_msg = Conversation(user_id=user.id, role="assistant", content=response)
    db.add(user_msg)
    db.add(assistant_msg)
    db.commit()
    
    return {"response": response}

# OCR Processing
@app.post("/ocr/process")
async def process_image_ocr(firebase_uid: str = Form(...), file: UploadFile = File(...), db: Session = Depends(get_db)):
    """Process an image with OCR"""
    user = db.query(User).filter(User.firebase_uid == firebase_uid).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    image_data = await file.read()
    result = ocr_processor.process_image(image_data)
    
    if result.get("ingredients"):
        profile = db.query(UserProfile).filter(UserProfile.user_id == user.id).first()
        profile_dict = {
            "skin_type": profile.skin_type,
            "skin_concerns": profile.skin_concerns or [],
            "skin_goals": profile.skin_goals or [],
            "allergies": profile.allergies or []
        }
        
        analysis = ai_coach.analyze_ingredient_list(result["ingredients"], profile_dict, "this product")
        result["ai_analysis"] = analysis
    
    return result

# Ingredient lookup
@app.get("/ingredients/{ingredient_name}")
def lookup_ingredient(ingredient_name: str):
    """Look up information about an ingredient"""
    info = get_ingredient_info(ingredient_name)
    return {"ingredient": ingredient_name, "info": info}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

