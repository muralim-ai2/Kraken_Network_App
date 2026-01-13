from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel
from typing import Optional, List
from sqlalchemy.orm import Session
from backend.database import get_db
from backend.routers.auth import get_current_user
from backend.models.user import User
from backend.models.agent import AgentSubscription, AgentMatch, AgentStatus, MatchStatus
from datetime import datetime, timedelta

router = APIRouter(
    prefix="/api/agent",
    tags=["agent"]
)

class SubscriptionCreate(BaseModel):
    plan_type: str = "standard"
    preferences: dict = {}

class MatchResponse(BaseModel):
    id: int
    matched_user_name: str
    matched_user_occupation: Optional[str]
    status: str
    location_proposal: Optional[str]
    scheduled_time: Optional[datetime]

@router.get("/status")
async def get_agent_status(
    current_user: User = Depends(get_current_user), 
    db: Session = Depends(get_db)
):
    sub = current_user.agent_subscription
    if not sub:
        return {"status": "inactive"}
    return {
        "status": sub.status,
        "plan_type": sub.plan_type,
        "active_until": sub.active_until
    }

@router.post("/subscribe")
async def subscribe_agent(
    data: SubscriptionCreate,
    current_user: User = Depends(get_current_user), 
    db: Session = Depends(get_db)
):
    sub = current_user.agent_subscription
    if not sub:
        sub = AgentSubscription(user_id=current_user.id)
        db.add(sub)
    
    sub.status = AgentStatus.ACTIVE.value
    sub.plan_type = data.plan_type
    sub.preferences = data.preferences
    sub.active_until = datetime.utcnow() + timedelta(days=30)
    current_user.is_agent_subscribed = True
    
    db.commit()
    db.refresh(sub)
    
    # Trigger initial "matching" (Mock logic for now)
    # Find other users that are not the current user
    # Ideally find users matching preferences
    potential_matches = db.query(User).filter(User.id != current_user.id).limit(3).all()
    
    for other_user in potential_matches:
        # Check if match exists
        existing = db.query(AgentMatch).filter(
            AgentMatch.subscription_id == sub.id,
            AgentMatch.matched_user_id == other_user.id
        ).first()
        
        if not existing:
            match = AgentMatch(
                subscription_id=sub.id,
                matched_user_id=other_user.id,
                status=MatchStatus.PENDING.value,
                notes="AI Agent suggests this connection based on shared interests."
            )
            db.add(match)
            
    db.commit()
    
    return {"status": "subscribed", "subscription": sub}

@router.get("/matches", response_model=List[dict])
async def get_matches(
    current_user: User = Depends(get_current_user), 
    db: Session = Depends(get_db)
):
    sub = current_user.agent_subscription
    if not sub:
        return []
    
    matches = db.query(AgentMatch).filter(AgentMatch.subscription_id == sub.id).all()
    
    result = []
    for m in matches:
        result.append({
            "id": m.id,
            "matched_user": {
                "name": m.matched_user.full_name,
                "occupation": m.matched_user.profile.occupation if m.matched_user.profile else "Unknown",
                "avatar_url": m.matched_user.avatar_url,
                "usp": m.matched_user.profile.usp if m.matched_user.profile else ""
            },
            "status": m.status,
            "location_proposal": m.location_proposal,
            "scheduled_time": m.scheduled_time
        })
    return result

@router.post("/matches/{match_id}/schedule")
async def schedule_meeting(
    match_id: int,
    location: str,
    time: datetime,
    current_user: User = Depends(get_current_user), 
    db: Session = Depends(get_db)
):
    sub = current_user.agent_subscription
    if not sub:
        raise HTTPException(status_code=400, detail="No active subscription")
        
    match = db.query(AgentMatch).filter(AgentMatch.id == match_id, AgentMatch.subscription_id == sub.id).first()
    if not match:
        raise HTTPException(status_code=404, detail="Match not found")
        
    match.status = MatchStatus.SCHEDULED.value
    match.location_proposal = location
    match.scheduled_time = time
    
    db.commit()
    return {"status": "scheduled", "match": match}
