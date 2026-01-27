from fastapi import APIRouter, Depends, HTTPException, status, Header
from pydantic import BaseModel
from typing import Optional, List
from sqlalchemy.orm import Session
from backend.database import get_db
import os
# from google.oauth2 import id_token
# from google.auth.transport import requests
from backend.models.user import User as UserModel, UserRole
from passlib.context import CryptContext

# Password hashing
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def verify_password(plain_password, hashed_password):
    if not hashed_password:
        return False
    return pwd_context.verify(plain_password, hashed_password)

def get_password_hash(password):
    return pwd_context.hash(password)

GOOGLE_CLIENT_ID = os.getenv("GOOGLE_CLIENT_ID", "your-google-client-id")

router = APIRouter(
    prefix="/api/auth",
    tags=["auth"]
)

class User(BaseModel):
    id: int
    email: str
    name: str
    role: str = "user"
    avatar_color: str = "blue" # For UI differentiation

# Mock user data
MOCK_USERS = [
    User(id=1, email="alice@kraken.network", name="Alice (Explorer)", role="user", avatar_color="blue"),
    User(id=2, email="bob@kraken.network", name="Bob (Builder)", role="user", avatar_color="green"),
    User(id=3, email="charlie@kraken.network", name="Charlie (Connector)", role="user", avatar_color="purple"),
    User(id=4, email="david@kraken.network", name="David (New)", role="user", avatar_color="yellow"),
]

async def get_current_user(
    x_mock_user_id: Optional[str] = Header(None),
    db: Session = Depends(get_db)
):
    """
    Mock dependency that returns a user based on the X-Mock-User-Id header.
    Defaults to the first user if header is missing.
    RETURNS A DB MODEL INSTANCE.
    """
    user_id = 1
    if x_mock_user_id:
        try:
            user_id = int(x_mock_user_id)
        except ValueError:
            pass
            
    # Fetch from DB
    user = db.query(UserModel).filter(UserModel.id == user_id).first()
    if not user:
        # Fallback to creating/fetching the mock user from the list if not in DB yet (edge case)
        # But normally seed should have run.
        # Let's just try to find the mock def and insert it if missing, or error.
        mock_def = next((u for u in MOCK_USERS if u.id == user_id), MOCK_USERS[0])
        user = UserModel(
            id=mock_def.id,
            email=mock_def.email,
            full_name=mock_def.name,
            role=mock_def.role
        )
        db.add(user)
        db.commit()
        db.refresh(user)
        
    return user

    return user

class LoginRequest(BaseModel):
    user_id: Optional[int] = None
    email: Optional[str] = None
    password: Optional[str] = None

class SignupRequest(BaseModel):
    email: str
    password: str
    name: str

# class GoogleLoginRequest(BaseModel):
#     credential: str

# @router.post("/google")
# async def google_login(request: GoogleLoginRequest, db: Session = Depends(get_db)):
#     try:
#         # Verify the token
#         # Note: In a real environment, you must provide your Google Client ID
#         idinfo = id_token.verify_oauth2_token(
#             request.credential, 
#             requests.Request(), 
#             GOOGLE_CLIENT_ID,
#             clock_skew_in_seconds=10
#         )
#
#         google_id = idinfo['sub']
#         email = idinfo['email']
#         name = idinfo.get('name')
#         
#         # Check if user exists
#         user = db.query(UserModel).filter((UserModel.google_id == google_id) | (UserModel.email == email)).first()
#         
#         if not user:
#             # Create new user
#             user = UserModel(
#                 email=email,
#                 full_name=name,
#                 google_id=google_id,
#                 role=UserRole.USER.value,
#                 avatar_url=idinfo.get('picture')
#             )
#             db.add(user)
#             db.commit()
#             db.refresh(user)
#         elif not user.google_id:
#             # Link existing email account to Google
#             user.google_id = google_id
#             if not user.avatar_url:
#                 user.avatar_url = idinfo.get('picture')
#             db.commit()
#             db.refresh(user)
#             
#         return {
#             "access_token": str(user.id), # Still using user ID as token for now
#             "token_type": "bearer",
#             "user": {
#                 "id": user.id,
#                 "email": user.email,
#                 "name": user.full_name,
#                 "role": user.role,
#                 "avatar_url": user.profile.avatar_url if user.profile else None
#             }
#         }
#     except ValueError as e:
#         # Invalid token
#         raise HTTPException(status_code=401, detail=f"Invalid Google token: {str(e)}")
#     except Exception as e:
#         raise HTTPException(status_code=500, detail=str(e))



@router.post("/signup")
async def signup(request: SignupRequest, db: Session = Depends(get_db)):
    # Check if user exists
    existing_user = db.query(UserModel).filter(UserModel.email == request.email).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    # Create new user
    new_user = UserModel(
        email=request.email,
        full_name=request.name,
        hashed_password=get_password_hash(request.password),
        role=UserRole.USER.value,
        avatar_color="blue" # Default
    )
    
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    
    # Create profile for new user
    from backend.models.user import UserProfile
    new_profile = UserProfile(user_id=new_user.id)
    db.add(new_profile)
    db.commit()
    
    return {
        "access_token": str(new_user.id),
        "token_type": "bearer",
        "user": {
            "id": new_user.id,
            "email": new_user.email,
            "name": new_user.full_name,
            "role": new_user.role
        }
    }

@router.post("/login")
async def login(request: LoginRequest, db: Session = Depends(get_db)):
    """
    Login endpoint. Supports both mock login (via user_id) and real login (via email/password).
    """
    # 1. Mock Login (Legacy/Dev)
    if request.user_id:
        user = next((u for u in MOCK_USERS if u.id == request.user_id), None)
        # Also check DB for mock user
        if not user:
             user = db.query(UserModel).filter(UserModel.id == request.user_id).first()
             
        if not user:
             # Fallback to MOCK_USERS[0] only if strictly needed, but let's be safer
             user = MOCK_USERS[0]
             
        return {
            "access_token": str(user.id), 
            "token_type": "bearer", 
            "user": user
        }
    
    # 2. Real Login
    if request.email and request.password:
        user = db.query(UserModel).filter(UserModel.email == request.email).first()
        if not user:
            raise HTTPException(status_code=401, detail="Invalid email or password")
            
        if not verify_password(request.password, user.hashed_password):
            # For now, allow login without password if hashed_password is null (legacy mock users)
            # BUT only if it is a mock user? No, that's insecure.
            # Let's assume new users have passwords.
            # If user has NO password set, maybe we should block or allow?
            # For this context, standard mock users (1-4) might not have passwords in DB if not updated.
            # But they use user_id login. 
            # So email/pass is only for NEW users or updated users.
            if user.hashed_password is None:
                 raise HTTPException(status_code=401, detail="User has no password set. Please use mock login.")
            
            raise HTTPException(status_code=401, detail="Invalid email or password")
            
        return {
            "access_token": str(user.id), 
            "token_type": "bearer", 
            "user": {
                "id": user.id,
                "email": user.email,
                "name": user.full_name,
                "role": user.role
            }
        }
        
    raise HTTPException(status_code=400, detail="Must provide email/password or user_id")

@router.get("/users", response_model=List[User])
async def get_all_users():
    """
    List all available mock users for the dev switcher.
    """
    return MOCK_USERS

@router.get("/me", response_model=User)
async def read_users_me(current_user: User = Depends(get_current_user)):
    return current_user

@router.post("/seed")
async def seed_users(db: Session = Depends(get_db)):
    """
    Seed the database with mock users.
    """
    from backend.models.user import User as UserModel
    
    for mock_user in MOCK_USERS:
        # Check if user exists
        db_user = db.query(UserModel).filter(UserModel.id == mock_user.id).first()
        if not db_user:
            new_user = UserModel(
                id=mock_user.id,
                email=mock_user.email,
                full_name=mock_user.name,
                role=mock_user.role
            )
            db.add(new_user)
            db.commit()
            db.refresh(new_user)
            
            # Seed profile for mock user
            from backend.models.user import UserProfile
            if not new_user.profile:
                new_profile = UserProfile(user_id=new_user.id)
                db.add(new_profile)
    
    try:
        db.commit()
        return {"status": "seeded"}
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=str(e))
