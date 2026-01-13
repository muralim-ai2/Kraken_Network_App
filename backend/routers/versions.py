from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
from pydantic import BaseModel
from datetime import datetime

from backend.database import get_db
from backend.models.user import User
from backend.models.snapshot import Snapshot
from backend.routers.auth import get_current_user

router = APIRouter(
    prefix="/api/versions",
    tags=["versions"]
)

class SnapshotCreate(BaseModel):
    signal_id: int
    message: str
    asset_id: Optional[int] = None

class SnapshotResponse(BaseModel):
    id: int
    signal_id: int
    message: str
    user_name: str
    created_at: datetime
    asset_name: Optional[str] = None

@router.get("/{signal_id}", response_model=List[SnapshotResponse])
async def get_snapshots(
    signal_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    snapshots = db.query(Snapshot).filter(Snapshot.signal_id == signal_id).order_by(Snapshot.created_at.desc()).all()
    
    return [
        SnapshotResponse(
            id=s.id,
            signal_id=s.signal_id,
            message=s.message,
            user_name=s.user.full_name or s.user.email,
            created_at=s.created_at,
            asset_name=s.asset.name if s.asset else None
        )
        for s in snapshots
    ]

@router.post("/", response_model=SnapshotResponse)
async def create_snapshot(
    snapshot: SnapshotCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    # In a real app, this would copy files/assets to a versioned storage
    # For MVP, we just record the metadata
    
    new_snapshot = Snapshot(
        signal_id=snapshot.signal_id,
        user_id=current_user.id,
        message=snapshot.message,
        asset_id=snapshot.asset_id,
        created_at=datetime.utcnow()
    )
    db.add(new_snapshot)
    db.commit()
    db.refresh(new_snapshot)
    
    return SnapshotResponse(
        id=new_snapshot.id,
        signal_id=new_snapshot.signal_id,
        message=new_snapshot.message,
        user_name=current_user.full_name or current_user.email,
        created_at=new_snapshot.created_at,
        asset_name=new_snapshot.asset.name if new_snapshot.asset else None
    )
