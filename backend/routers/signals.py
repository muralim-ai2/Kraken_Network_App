from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List, Optional
from pydantic import BaseModel
from datetime import datetime

from backend.database import get_db
from backend.models.user import User
from backend.models.signal import Signal, SignalType
from backend.routers.auth import get_current_user
from backend.services.embedding_service import embedding_service

router = APIRouter(
    prefix="/api/signals",
    tags=["signals"]
)

class SignalCreate(BaseModel):
    content: str
    signal_type: SignalType = SignalType.CORE

class SignalResponse(BaseModel):
    id: int
    author_id: int
    content: str
    author_name: str
    created_at: datetime
    signal_type: str
    momentum: Optional[str] = None

    class Config:
        from_attributes = True

@router.post("/", response_model=SignalResponse)
async def create_signal(
    signal: SignalCreate, 
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Create a new signal.
    Generates embedding automatically.
    """
    try:
        if len(signal.content) < 10:
            raise HTTPException(status_code=400, detail="Signal content too short")
        
        # Generate embedding
        try:
            embedding = embedding_service.encode(signal.content)
            # Convert numpy array to list for JSON storage
            embedding_list = embedding.tolist()
        except Exception as e:
            print(f"Embedding error: {e}")
            # Fallback or error handling
            embedding_list = []

        # Detect momentum
        from backend.services.momentum_service import momentum_service
        detected_momentum = momentum_service.detect_momentum(signal.content)

        new_signal = Signal(
            content=signal.content,
            author_id=current_user.id,
            signal_type=signal.signal_type,
            embedding=embedding_list,
            created_at=datetime.utcnow()
        )
        
        db.add(new_signal)
        db.commit()
        db.refresh(new_signal)
        
        return SignalResponse(
            id=new_signal.id,
            author_id=new_signal.author_id,
            content=new_signal.content,
            author_name=current_user.full_name or current_user.email,
            created_at=new_signal.created_at,
            signal_type=new_signal.signal_type,
            momentum=detected_momentum
        )
    except Exception as e:
        import traceback
        traceback.print_exc()
        raise e

@router.get("/feed", response_model=List[SignalResponse])
async def get_signal_feed(
    session_type: str = "cold_start", # cold_start, calibrated, trajectory
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Get the signal surface (feed).
    Uses SurfaceService to generate a 60/30/10 mix.
    """
    from backend.services.surface_service import surface_service
    
    if session_type == "calibrated":
        surface_items = surface_service.get_calibrated_surface(db, current_user)
    elif session_type == "trajectory":
        surface_items = surface_service.get_trajectory_surface(db, current_user)
    else:
        surface_items = surface_service.get_cold_start_surface(db, current_user)
    
        return [
        SignalResponse(
            id=item["signal"].id,
            author_id=item["signal"].author_id,
            content=item["signal"].content,
            author_name=item["signal"].author.full_name or item["signal"].author.email,
            created_at=item["signal"].created_at,
            signal_type=item["signal"].signal_type
            # We could also return match_type if the frontend needs it
        ) for item in surface_items
    ]
