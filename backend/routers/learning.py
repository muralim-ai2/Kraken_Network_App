from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from backend.database import get_db
from backend.models.user import User
from backend.routers.auth import get_current_user

router = APIRouter(
    prefix="/api/learning",
    tags=["learning"]
)

@router.get("/stats")
async def get_learning_stats(
    current_user: User = Depends(get_current_user)
):
    """
    Get the user's learning stats (momentum, clarity, etc).
    """
    profile = current_user.profile
    
    if not profile:
        return {
            "current_momentum": "neutral",
            "trajectory_clarity": 0,
            "history_length": 0
        }
        
    return {
        "current_momentum": profile.current_momentum,
        "trajectory_clarity": profile.trajectory_clarity,
        "history_length": len(profile.momentum_history) if profile.momentum_history else 0,
        # We could return the last few momentum states for a mini-graph
        "recent_history": [h["momentum"] for h in (profile.momentum_history or [])[-10:]]
    }
