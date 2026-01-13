from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Text
from sqlalchemy.orm import relationship
from datetime import datetime
from backend.database import Base

class Snapshot(Base):
    __tablename__ = "snapshots"

    id = Column(Integer, primary_key=True, index=True)
    signal_id = Column(Integer, ForeignKey("signals.id"), nullable=False)
    asset_id = Column(Integer, ForeignKey("assets.id"), nullable=True) # Optional: link to specific asset
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    message = Column(String, nullable=False)
    file_path = Column(String, nullable=True) # Path to the archived file/zip
    created_at = Column(DateTime, default=datetime.utcnow)
    
    signal = relationship("Signal")
    asset = relationship("Asset")
    user = relationship("User")
