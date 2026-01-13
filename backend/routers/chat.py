from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from pydantic import BaseModel
from datetime import datetime

from backend.database import get_db
from backend.models.user import User
from backend.models.interaction import Message, Conversation
from backend.models.signal import Signal
from backend.routers.auth import get_current_user

router = APIRouter(
    prefix="/api/chat",
    tags=["chat"]
)

class MessageCreate(BaseModel):
    content: str
    signal_id: int

class MessageResponse(BaseModel):
    id: int
    content: str
    sender_id: int
    sender_name: str
    created_at: datetime

@router.get("/{signal_id}", response_model=List[MessageResponse])
async def get_messages(
    signal_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Get messages for a specific signal context.
    For MVP, we treat the signal_id as the conversation context.
    """
    # Verify access (optional: check if user has contributed or is author)
    
    # Find or create conversation for this signal
    # Simplified: We just query messages linked to this signal via a conversation
    # But wait, the model has Conversation -> Signal.
    
    conversation = db.query(Conversation).filter(Conversation.signal_id == signal_id).first()
    
    if not conversation:
        return []
        
    messages = db.query(Message).filter(
        Message.conversation_id == conversation.id
    ).order_by(Message.created_at.asc()).all()
    
    return [
        MessageResponse(
            id=m.id,
            content=m.content,
            sender_id=m.sender_id,
            sender_name=m.sender.full_name or m.sender.email,
            created_at=m.created_at
        )
        for m in messages
    ]

@router.post("/", response_model=MessageResponse)
async def send_message(
    message: MessageCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Send a message to a signal's chat.
    """
    # 1. Find or Create Conversation
    conversation = db.query(Conversation).filter(Conversation.signal_id == message.signal_id).first()
    
    if not conversation:
        # Get signal author to set as recipient (default)
        signal = db.query(Signal).filter(Signal.id == message.signal_id).first()
        if not signal:
            raise HTTPException(status_code=404, detail="Signal not found")
            
        conversation = Conversation(
            initiator_id=current_user.id,
            recipient_id=signal.author_id, # Default recipient
            signal_id=message.signal_id,
            created_at=datetime.utcnow()
        )
        db.add(conversation)
        db.commit()
        db.refresh(conversation)
    
    # 2. Create Message
    new_message = Message(
        conversation_id=conversation.id,
        sender_id=current_user.id,
        content=message.content,
        created_at=datetime.utcnow()
    )
    db.add(new_message)
    db.commit()
    db.refresh(new_message)
    
    return MessageResponse(
        id=new_message.id,
        content=new_message.content,
        sender_id=new_message.sender_id,
        sender_name=current_user.full_name or current_user.email,
        created_at=new_message.created_at
    )
