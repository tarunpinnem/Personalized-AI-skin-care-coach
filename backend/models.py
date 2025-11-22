from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, Float, JSON
from sqlalchemy.orm import relationship
from datetime import datetime
from database import Base

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    email = Column(String, unique=True, index=True, nullable=True)
    firebase_uid = Column(String, unique=True, index=True, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    profile = relationship("UserProfile", back_populates="user", uselist=False)
    logs = relationship("SkinLog", back_populates="user")
    products = relationship("Product", back_populates="user")
    routines = relationship("Routine", back_populates="user")

class UserProfile(Base):
    __tablename__ = "user_profiles"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), unique=True)
    
    skin_type = Column(String, nullable=True)
    skin_concerns = Column(JSON, nullable=True)
    allergies = Column(JSON, nullable=True)
    skin_goals = Column(JSON, nullable=True)
    medical_conditions = Column(JSON, nullable=True)
    medications = Column(JSON, nullable=True)
    lifestyle_factors = Column(JSON, nullable=True)
    notes = Column(Text, nullable=True)
    
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    user = relationship("User", back_populates="profile")

class SkinLog(Base):
    __tablename__ = "skin_logs"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    
    log_date = Column(DateTime, default=datetime.utcnow)
    condition_description = Column(Text)
    mood = Column(String, nullable=True)
    photos = Column(JSON, nullable=True)
    
    redness_level = Column(Integer, nullable=True)
    breakout_count = Column(Integer, nullable=True)
    dryness_level = Column(Integer, nullable=True)
    irritation_level = Column(Integer, nullable=True)
    
    products_used = Column(JSON, nullable=True)
    
    created_at = Column(DateTime, default=datetime.utcnow)
    
    user = relationship("User", back_populates="logs")

class Product(Base):
    __tablename__ = "products"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    
    name = Column(String)
    brand = Column(String, nullable=True)
    category = Column(String, nullable=True)
    ingredients = Column(JSON)
    
    safety_score = Column(Float, nullable=True)
    comedogenic_rating = Column(Integer, nullable=True)
    beneficial_ingredients = Column(JSON, nullable=True)
    harmful_ingredients = Column(JSON, nullable=True)
    neutral_ingredients = Column(JSON, nullable=True)
    
    notes = Column(Text, nullable=True)
    image_path = Column(String, nullable=True)
    
    created_at = Column(DateTime, default=datetime.utcnow)
    
    user = relationship("User", back_populates="products")

class Routine(Base):
    __tablename__ = "routines"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    
    name = Column(String)
    routine_type = Column(String)
    steps = Column(JSON)
    
    stacking_score = Column(Float, nullable=True)
    stacking_analysis = Column(JSON, nullable=True)
    
    is_active = Column(Integer, default=1)
    
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    user = relationship("User", back_populates="routines")

class Conversation(Base):
    __tablename__ = "conversations"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    
    role = Column(String)
    content = Column(Text)
    timestamp = Column(DateTime, default=datetime.utcnow)
    
    metadata = Column(JSON, nullable=True)

