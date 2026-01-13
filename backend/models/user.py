from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Enum, JSON, Boolean
from sqlalchemy.orm import relationship
from datetime import datetime
from backend.database import Base
import enum

class UserRole(str, enum.Enum):
    USER = "user"
    ADMIN = "admin"

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)

    hashed_password = Column(String, nullable=True) # Nullable for now/mock auth
    full_name = Column(String, nullable=True)
    role = Column(String, default=UserRole.USER.value)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    profile = relationship("UserProfile", back_populates="user", uselist=False)
    signals = relationship("Signal", back_populates="author")
    interactions = relationship("Interaction", back_populates="user")
    contributions = relationship("Contribution", back_populates="user")

    sessions = relationship("Session", back_populates="user")
    agent_subscription = relationship("AgentSubscription", back_populates="user", uselist=False)

class UserProfile(Base):
    __tablename__ = "user_profiles"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), unique=True, nullable=False)
    headline = Column(String, nullable=True)
    bio = Column(String, nullable=True)
    avatar_url = Column(String, nullable=True)
    
    # New Profile Fields
    occupation = Column(String, nullable=True)
    organization = Column(String, nullable=True)
    usp = Column(String, nullable=True) # Unique Selling Proposition
    looking_for = Column(String, nullable=True)
    expertise = Column(String, nullable=True)
    location_lat = Column(String, nullable=True) # Stored as string or Float, safe to use Float but String is fine for simple usage if needed, but standard is Float. improving to Float.
    location_lng = Column(String, nullable=True) 
    location_label = Column(String, nullable=True) # "San Francisco, CA"
    is_location_shared = Column(Boolean, default=False)
    linkedin_url = Column(String, nullable=True)
    
    # Agent Subscription
    is_agent_subscribed = Column(Boolean, default=False)
    
    # Momentum/Learning State
    current_momentum = Column(String, default="exploring") # exploring, stuck, problem_solving, consulting
    momentum_history = Column(JSON, default=list) # List of past states
    trajectory_clarity = Column(Integer, default=0) # 0-100 score
    
    user = relationship("User", back_populates="profile")
