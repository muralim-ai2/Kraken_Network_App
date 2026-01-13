from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from sqlalchemy.orm import Session
from typing import List, Optional
from pydantic import BaseModel
from datetime import datetime
import os
import shutil

from backend.database import get_db
from backend.models.user import User
from backend.models.asset import Asset, AssetType
from backend.routers.auth import get_current_user

router = APIRouter(
    prefix="/api/storage",
    tags=["storage"]
)

# Ensure storage directory exists
STORAGE_DIR = "data/storage"
os.makedirs(STORAGE_DIR, exist_ok=True)

class AssetResponse(BaseModel):
    id: int
    name: str
    type: str
    path: Optional[str]
    metadata_json: Optional[str]
    created_at: datetime

@router.get("/{signal_id}", response_model=List[AssetResponse])
async def get_assets(
    signal_id: int,
    type: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    query = db.query(Asset).filter(Asset.signal_id == signal_id)
    if type:
        query = query.filter(Asset.type == type)
    
    return [
        AssetResponse(
            id=a.id,
            name=a.name,
            type=a.type,
            path=a.path,
            metadata_json=a.metadata_json,
            created_at=a.created_at
        )
        for a in query.all()
    ]

@router.post("/{signal_id}/upload")
async def upload_file(
    signal_id: int,
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    # Create signal directory
    signal_dir = os.path.join(STORAGE_DIR, str(signal_id))
    os.makedirs(signal_dir, exist_ok=True)
    
    file_path = os.path.join(signal_dir, file.filename)
    
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
        
    # Create asset record
    new_asset = Asset(
        signal_id=signal_id,
        name=file.filename,
        type=AssetType.FILE.value,
        path=file_path,
        created_at=datetime.utcnow()
    )
    db.add(new_asset)
    db.commit()
    db.refresh(new_asset)
    
    return AssetResponse(
        id=new_asset.id,
        name=new_asset.name,
        type=new_asset.type,
        path=new_asset.path,
        metadata_json=None,
        created_at=new_asset.created_at
    )

# Mock endpoint to create a "database table" asset
@router.post("/{signal_id}/create_table")
async def create_table_asset(
    signal_id: int,
    table_name: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    new_asset = Asset(
        signal_id=signal_id,
        name=table_name,
        type=AssetType.DATABASE.value,
        path=table_name, # In real app, this would be the table name in DB
        metadata_json='{"rows": 0, "columns": []}',
        created_at=datetime.utcnow()
    )
    db.add(new_asset)
    db.commit()
    db.refresh(new_asset)
    
    return AssetResponse(
        id=new_asset.id,
        name=new_asset.name,
        type=new_asset.type,
        path=new_asset.path,
        metadata_json=new_asset.metadata_json,
        created_at=new_asset.created_at
    )
