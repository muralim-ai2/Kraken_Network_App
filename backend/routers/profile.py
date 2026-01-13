from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel
from typing import Optional
from sqlalchemy.orm import Session
from backend.database import get_db
from backend.routers.auth import get_current_user
from backend.models.user import User, UserProfile
import requests
from bs4 import BeautifulSoup

router = APIRouter(
    prefix="/api/profile",
    tags=["profile"]
)

class ProfileUpdate(BaseModel):
    headline: Optional[str] = None
    bio: Optional[str] = None
    occupation: Optional[str] = None
    organization: Optional[str] = None
    usp: Optional[str] = None
    looking_for: Optional[str] = None
    expertise: Optional[str] = None
    location_label: Optional[str] = None
    linkedin_url: Optional[str] = None
    is_location_shared: Optional[bool] = None

class LocationUpdate(BaseModel):
    lat: float
    lng: float

class UrlParseRequest(BaseModel):
    url: str

@router.get("/", response_model=dict)
async def get_my_profile(
    current_user: User = Depends(get_current_user), 
    db: Session = Depends(get_db)
):
    # Ensure profile exists
    if not current_user.profile:
        new_profile = UserProfile(user_id=current_user.id)
        db.add(new_profile)
        db.commit()
        db.refresh(current_user)
    
    return {
        "user": {
            "name": current_user.full_name,
            "email": current_user.email,
            "avatar_url": current_user.profile.avatar_url or current_user.avatar_url
        },
        "profile": current_user.profile
    }

@router.put("/")
async def update_profile(
    profile_data: ProfileUpdate, 
    current_user: User = Depends(get_current_user), 
    db: Session = Depends(get_db)
):
    profile = current_user.profile
    if not profile:
        profile = UserProfile(user_id=current_user.id)
        db.add(profile)
    
    # Update fields
    for field, value in profile_data.model_dump(exclude_unset=True).items():
        setattr(profile, field, value)
        
    db.commit()
    db.refresh(profile)
    return profile

@router.post("/parse-url")
async def parse_url_for_profile(request: UrlParseRequest):
    try:
        # Basic scraper using BeautifulSoup
        headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'}
        response = requests.get(request.url, headers=headers, timeout=10)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.text, 'html.parser')
        
        data = {}
        
        # Try to find OpenGraph tags
        og_title = soup.find("meta", property="og:title")
        og_desc = soup.find("meta", property="og:description")
        
        # Try to find standard meta tags
        meta_desc = soup.find("meta", attrs={"name": "description"})
        
        title = soup.title.string if soup.title else ""
        
        # Heuristics
        if og_title:
            data['headline'] = og_title['content']
        else:
            data['headline'] = title
            
        if og_desc:
            data['bio'] = og_desc['content']
        elif meta_desc:
            data['bio'] = meta_desc['content']
            
        # If it's a LinkedIn public profile, sometimes title has "Name - Title | LinkedIn"
        if "linkedin.com/in/" in request.url:
            parts = title.split("-")
            if len(parts) > 1:
                data['headline'] = parts[1].strip()
        
        return data
        
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Failed to parse URL: {str(e)}")

@router.post("/location")
async def update_location(
    location: LocationUpdate,
    current_user: User = Depends(get_current_user), 
    db: Session = Depends(get_db)
):
    if not current_user.profile:
        current_user.profile = UserProfile(user_id=current_user.id)
        
    current_user.profile.location_lat = str(location.lat)
    current_user.profile.location_lng = str(location.lng)
    current_user.profile.is_location_shared = True
    
    db.commit()
    return {"status": "updated", "lat": location.lat, "lng": location.lng}
