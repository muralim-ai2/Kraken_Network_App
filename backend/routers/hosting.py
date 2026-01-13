from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
from pydantic import BaseModel
from datetime import datetime
import asyncio
import random

from backend.database import get_db
from backend.models.user import User
from backend.models.deployment import Deployment, DeploymentStatus
from backend.routers.auth import get_current_user

router = APIRouter(
    prefix="/api/hosting",
    tags=["hosting"]
)

class DeploymentCreate(BaseModel):
    signal_id: int
    version: Optional[str] = "latest"

class DeploymentResponse(BaseModel):
    id: int
    signal_id: int
    url: Optional[str]
    status: str
    version: Optional[str]
    created_at: datetime

@router.get("/{signal_id}", response_model=List[DeploymentResponse])
async def get_deployments(
    signal_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    deployments = db.query(Deployment).filter(Deployment.signal_id == signal_id).order_by(Deployment.created_at.desc()).all()
    
    return [
        DeploymentResponse(
            id=d.id,
            signal_id=d.signal_id,
            url=d.url,
            status=d.status,
            version=d.version,
            created_at=d.created_at
        )
        for d in deployments
    ]

@router.post("/deploy", response_model=DeploymentResponse)
async def create_deployment(
    deployment: DeploymentCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    # Simulate a deployment process
    new_deployment = Deployment(
        signal_id=deployment.signal_id,
        user_id=current_user.id,
        status=DeploymentStatus.BUILDING.value,
        version=deployment.version,
        created_at=datetime.utcnow()
    )
    db.add(new_deployment)
    db.commit()
    db.refresh(new_deployment)
    
    # Simulate async build (mocking it here, in real app would be a background task)
    # We'll just set it to LIVE immediately for the demo, or maybe after a delay if we had background tasks
    # For now, let's just mock the URL and set to LIVE
    
    new_deployment.status = DeploymentStatus.LIVE.value
    new_deployment.url = f"https://kraken-app-{new_deployment.signal_id}-{random.randint(1000, 9999)}.vercel.app"
    db.commit()
    db.refresh(new_deployment)
    
    return DeploymentResponse(
        id=new_deployment.id,
        signal_id=new_deployment.signal_id,
        url=new_deployment.url,
        status=new_deployment.status,
        version=new_deployment.version,
        created_at=new_deployment.created_at
    )
