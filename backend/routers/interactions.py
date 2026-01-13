from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from pydantic import BaseModel
from datetime import datetime

from backend.database import get_db
from backend.models.user import User
from backend.models.interaction import Interaction, InteractionType
from backend.routers.auth import get_current_user

router = APIRouter(
    prefix="/api/interactions",
    tags=["interactions"]
)

class InteractionCreate(BaseModel):
    signal_id: int
    interaction_type: InteractionType
    # We could add metadata like dwell_time_ms here later

@router.post("/")
async def record_interaction(
    interaction: InteractionCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Record a user interaction with a signal.
    """
    new_interaction = Interaction(
        user_id=current_user.id,
        signal_id=interaction.signal_id,
        interaction_type=interaction.interaction_type,
        created_at=datetime.utcnow()
    )
    
    db.add(new_interaction)
    db.commit()
    db.refresh(new_interaction) # Refresh to get relationships loaded if needed
    
    # Update User Profile Behavior
    from backend.services.profile_service import profile_service
    # We need to fetch the signal to pass it (or let service fetch it)
    # Since new_interaction.signal might not be loaded yet, let's rely on lazy loading or fetch
    
    # Trigger async update (in real app, use background task)
    try:
        profile_service.update_behavioral_profile(db, current_user, new_interaction)
    except Exception as e:
        print(f"Error updating profile: {e}")
    
    return {"status": "recorded", "id": new_interaction.id}

@router.get("/history")
async def get_user_history(
    limit: int = 50,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Fetch the current user's interaction history.
    """
    from backend.models.signal import Signal
    
    # Join with Signal to get content
    history = db.query(Interaction).join(Signal).filter(
        Interaction.user_id == current_user.id
    ).order_by(Interaction.created_at.desc()).limit(limit).all()
    
    return [
        {
            "id": i.id,
            "type": i.interaction_type,
            "created_at": i.created_at,
            "signal_content": i.signal.content,
            "signal_author": i.signal.author.full_name or i.signal.author.email
        }
        for i in history
    ]
