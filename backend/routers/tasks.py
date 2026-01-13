from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
from pydantic import BaseModel
from datetime import datetime

from backend.database import get_db
from backend.models.user import User
from backend.models.task import Task, TaskStatus
from backend.routers.auth import get_current_user

router = APIRouter(
    prefix="/api/tasks",
    tags=["tasks"]
)

class TaskCreate(BaseModel):
    title: str
    description: Optional[str] = None
    signal_id: int
    assignee_id: Optional[int] = None

class TaskUpdate(BaseModel):
    status: Optional[str] = None
    title: Optional[str] = None
    description: Optional[str] = None
    assignee_id: Optional[int] = None

class TaskResponse(BaseModel):
    id: int
    title: str
    description: Optional[str]
    status: str
    signal_id: int
    assignee_id: Optional[int]
    assignee_name: Optional[str]
    created_at: datetime

@router.get("/{signal_id}", response_model=List[TaskResponse])
async def get_tasks(
    signal_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    tasks = db.query(Task).filter(Task.signal_id == signal_id).all()
    
    return [
        TaskResponse(
            id=t.id,
            title=t.title,
            description=t.description,
            status=t.status,
            signal_id=t.signal_id,
            assignee_id=t.assignee_id,
            assignee_name=t.assignee.full_name if t.assignee else None,
            created_at=t.created_at
        )
        for t in tasks
    ]

@router.post("/", response_model=TaskResponse)
async def create_task(
    task: TaskCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    new_task = Task(
        title=task.title,
        description=task.description,
        signal_id=task.signal_id,
        assignee_id=task.assignee_id,
        status=TaskStatus.TODO.value,
        created_at=datetime.utcnow()
    )
    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    
    return TaskResponse(
        id=new_task.id,
        title=new_task.title,
        description=new_task.description,
        status=new_task.status,
        signal_id=new_task.signal_id,
        assignee_id=new_task.assignee_id,
        assignee_name=new_task.assignee.full_name if new_task.assignee else None,
        created_at=new_task.created_at
    )

@router.put("/{task_id}", response_model=TaskResponse)
async def update_task(
    task_id: int,
    update: TaskUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    task = db.query(Task).filter(Task.id == task_id).first()
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
        
    if update.status:
        task.status = update.status
    if update.title:
        task.title = update.title
    if update.description:
        task.description = update.description
    if update.assignee_id is not None:
        task.assignee_id = update.assignee_id
        
    db.commit()
    db.refresh(task)
    
    return TaskResponse(
        id=task.id,
        title=task.title,
        description=task.description,
        status=task.status,
        signal_id=task.signal_id,
        assignee_id=task.assignee_id,
        assignee_name=task.assignee.full_name if task.assignee else None,
        created_at=task.created_at
    )
