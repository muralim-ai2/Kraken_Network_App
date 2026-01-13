from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Enum, Text
from sqlalchemy.orm import relationship
from datetime import datetime
from backend.database import Base
import enum

class AssetType(str, enum.Enum):
    FILE = "file"
    DATABASE = "database"
    MODEL = "model"

class Asset(Base):
    __tablename__ = "assets"

    id = Column(Integer, primary_key=True, index=True)
    signal_id = Column(Integer, ForeignKey("signals.id"), nullable=False)
    name = Column(String, nullable=False)
    type = Column(String, default=AssetType.FILE.value)
    path = Column(String, nullable=True) # Path to file or table name
    metadata_json = Column(Text, nullable=True) # Extra info like size, rows, accuracy
    created_at = Column(DateTime, default=datetime.utcnow)
    
    signal = relationship("Signal")
