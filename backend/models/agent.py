from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Enum, JSON, Boolean, Text
from sqlalchemy.orm import relationship
from datetime import datetime
from backend.database import Base
import enum

class AgentStatus(str, enum.Enum):
    ACTIVE = "active"
    PAUSED = "paused"
    INACTIVE = "inactive"

class MatchStatus(str, enum.Enum):
    PENDING = "pending"
    CONTACTED = "contacted"
    INTERESTED = "interested"
    SCHEDULED = "scheduled"
    REJECTED = "rejected"

class AgentSubscription(Base):
    __tablename__ = "agent_subscriptions"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), unique=True, nullable=False)
    status = Column(String, default=AgentStatus.INACTIVE.value)
    plan_type = Column(String, default="standard")
    preferences = Column(JSON, default=dict) # e.g. {"target_roles": [], "locations": []}
    created_at = Column(DateTime, default=datetime.utcnow)
    active_until = Column(DateTime, nullable=True)
    
    # Relationships
    user = relationship("User", back_populates="agent_subscription")
    matches = relationship("AgentMatch", back_populates="subscription")

class AgentMatch(Base):
    __tablename__ = "agent_matches"

    id = Column(Integer, primary_key=True, index=True)
    subscription_id = Column(Integer, ForeignKey("agent_subscriptions.id"), nullable=False)
    matched_user_id = Column(Integer, ForeignKey("users.id"), nullable=False) # The user found
    status = Column(String, default=MatchStatus.PENDING.value)
    notes = Column(Text, nullable=True)
    scheduled_time = Column(DateTime, nullable=True)
    location_proposal = Column(String, nullable=True) # "Blue Bottle Cafe, SF"
    created_at = Column(DateTime, default=datetime.utcnow)
    
    subscription = relationship("AgentSubscription", back_populates="matches")
    matched_user = relationship("User", foreign_keys=[matched_user_id])
