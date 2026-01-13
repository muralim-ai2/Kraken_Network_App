from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from backend.database import get_db
from backend.routers.auth import get_current_user
from backend.models.user import User
from backend.services.analytics_service import analytics_service

router = APIRouter(
    prefix="/api/analytics",
    tags=["analytics"]
)

@router.get("/dashboard")
async def get_dashboard(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Get comprehensive analytics dashboard data.
    """
    stats = analytics_service.get_network_stats(db)
    momentum_distribution = analytics_service.get_momentum_distribution(db)
    contribution_stats = analytics_service.get_contribution_stats(db)
    interaction_breakdown = analytics_service.get_interaction_breakdown(db)
    surface_quality = analytics_service.get_surface_quality_metrics(db, current_user.id)
    momentum_progression = analytics_service.get_momentum_progression(db, current_user.id)
    
    return {
        "stats": stats,
        "momentum_distribution": momentum_distribution,
        "contribution_stats": contribution_stats,
        "interaction_breakdown": interaction_breakdown,
        "surface_quality": surface_quality,
        "momentum_progression": momentum_progression
    }
