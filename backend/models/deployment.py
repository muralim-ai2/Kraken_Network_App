from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Enum
from sqlalchemy.orm import relationship
from datetime import datetime
from backend.database import Base
import enum

class DeploymentStatus(str, enum.Enum):
    BUILDING = "building"
    LIVE = "live"
    FAILED = "failed"
    STOPPED = "stopped"

class Deployment(Base):
    __tablename__ = "deployments"

    id = Column(Integer, primary_key=True, index=True)
    signal_id = Column(Integer, ForeignKey("signals.id"), nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    url = Column(String, nullable=True)
    status = Column(String, default=DeploymentStatus.BUILDING.value)
    version = Column(String, nullable=True) # e.g., "v1.0" or commit hash
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow)
    
    signal = relationship("Signal")
    user = relationship("User")
