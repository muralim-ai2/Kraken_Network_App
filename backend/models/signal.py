from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Enum, Float, JSON
from sqlalchemy.orm import relationship
from datetime import datetime
from backend.database import Base
import enum

class SignalType(str, enum.Enum):
    CORE = "core"
    ADJACENT = "adjacent"
    RANDOM = "random"

class Signal(Base):
    __tablename__ = "signals"

    id = Column(Integer, primary_key=True, index=True)
    author_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    content = Column(String, nullable=False) # The signal text
    embedding = Column(JSON, nullable=True) # Stored as JSON list for SQLite compatibility
    created_at = Column(DateTime, default=datetime.utcnow)
    active_until = Column(DateTime, nullable=True) # Signals can expire
    
    # Metadata
    signal_type = Column(String, default=SignalType.CORE.value)
    strength = Column(Float, default=1.0)
    
    author = relationship("User", back_populates="signals")
    interactions = relationship("Interaction", back_populates="signal")
    contributions = relationship("Contribution", back_populates="signal")
