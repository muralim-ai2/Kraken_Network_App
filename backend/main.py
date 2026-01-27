from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from sqlalchemy import text
import os

# Database imports
from backend.database import engine, Base, get_db
from backend.models import user, signal, interaction, analytics

# Router imports
from backend.routers import auth, signals, interactions, contributions, learning, analytics, chat, tasks, storage, versions, hosting, profile, agent

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Kraken Intent Network")

# CORS Configuration
allowed_origins_env = os.getenv("ALLOWED_ORIGINS", "").split(",")
origins = []
if not allowed_origins_env or allowed_origins_env == [""]:
    origins = [
        "http://localhost:3000",
        "http://127.0.0.1:3000",
        "http://165.22.150.89",
        "http://165.22.150.89:3000",
        "http://kraken-alpha.165.22.150.89.sslip.io",
        "http://123.45.67.89", # Example placeholder
    ]
else:
    origins.extend([o.strip() for o in allowed_origins_env if o.strip()])


app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include Routers
app.include_router(auth.router)
app.include_router(signals.router)
app.include_router(interactions.router)
app.include_router(contributions.router)
app.include_router(learning.router)
app.include_router(analytics.router)
app.include_router(chat.router)
app.include_router(tasks.router)
app.include_router(storage.router)
app.include_router(versions.router)
app.include_router(hosting.router)
app.include_router(profile.router)
app.include_router(agent.router)

@app.get("/api/system/health")
async def health_check(db: Session = Depends(get_db)):
    """
    Checks the health of the system and critical dependencies.
    """
    health_status = {
        "status": "healthy",
        "database": "unknown",
        "environment": os.getenv("ENVIRONMENT", "development")
    }
    
    try:
        # Test database connection
        db.execute(text("SELECT 1"))
        health_status["database"] = "connected"
    except Exception as e:
        health_status["status"] = "unhealthy"
        health_status["database"] = f"disconnected: {str(e)}"
        
    return health_status

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
