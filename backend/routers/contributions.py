from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from pydantic import BaseModel
from datetime import datetime

from backend.database import get_db
from backend.models.user import User
from backend.models.interaction import Contribution, Interaction, InteractionType
from backend.routers.auth import get_current_user

router = APIRouter(
    prefix="/api/contributions",
    tags=["contributions"]
)

class ContributionCreate(BaseModel):
    target_signal_id: int
    content: str

@router.post("/")
async def create_contribution(
    contribution: ContributionCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Create a contribution to a signal.
    Also records an interaction of type 'contribute'.
    """
    if len(contribution.content) < 5:
        raise HTTPException(status_code=400, detail="Contribution too short")

    # 1. Create Contribution
    new_contribution = Contribution(
        user_id=current_user.id,
        target_signal_id=contribution.target_signal_id,
        content=contribution.content,
        created_at=datetime.utcnow()
    )
    db.add(new_contribution)
    
    # 2. Record Interaction (for behavioral tracking)
    # We use the Interaction model to track the event generically
    new_interaction = Interaction(
        user_id=current_user.id,
        signal_id=contribution.target_signal_id,
        interaction_type="contribute", # Custom type or map to enum if updated
        created_at=datetime.utcnow()
    )
    db.add(new_interaction)
    
    db.commit()
    db.refresh(new_contribution)
    
    # Trigger profile update (async in real app)
    try:
        from backend.services.profile_service import profile_service
        profile_service.update_behavioral_profile(db, current_user, new_interaction)
    except Exception as e:
        print(f"Error updating profile: {e}")

    return {"status": "created", "id": new_contribution.id}

@router.get("/incoming")
async def get_incoming_contributions(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Fetch contributions made to the current user's signals.
    """
    from backend.models.signal import Signal
    
    contributions = db.query(Contribution).join(Signal).filter(
        Signal.author_id == current_user.id
    ).order_by(Contribution.created_at.desc()).all()
    
    return [
        {
            "id": c.id,
            "content": c.content,
            "status": c.status,
            "created_at": c.created_at,
            "from_user": c.user.full_name or c.user.email,
            "signal_content": c.signal.content,
            "signal_id": c.signal.id
        }
        for c in contributions
    ]

@router.get("/sent")
async def get_sent_contributions(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Fetch contributions made BY the current user.
    """
    contributions = db.query(Contribution).filter(
        Contribution.user_id == current_user.id
    ).order_by(Contribution.created_at.desc()).all()
    
    return [
        {
            "id": c.id,
            "content": c.content,
            "status": c.status,
            "response_content": c.response_content,
            "created_at": c.created_at,
            "to_user": c.signal.author.full_name or c.signal.author.email,
            "signal_content": c.signal.content,
            "signal_id": c.signal.id
        }
        for c in contributions
    ]

class ContributionResponse(BaseModel):
    status: str # accepted, rejected
    response_content: str = None

@router.post("/{contribution_id}/respond")
async def respond_to_contribution(
    contribution_id: int,
    response: ContributionResponse,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Accept or reject a contribution.
    """
    from backend.models.signal import Signal
    
    # Fetch contribution and verify ownership of the target signal
    contribution = db.query(Contribution).join(Signal).filter(
        Contribution.id == contribution_id,
        Signal.author_id == current_user.id
    ).first()
    
    if not contribution:
        raise HTTPException(status_code=404, detail="Contribution not found or unauthorized")
        
    contribution.status = response.status
    if response.response_content:
        contribution.response_content = response.response_content
        
    db.commit()
    
    return {"status": "updated", "new_status": contribution.status}
