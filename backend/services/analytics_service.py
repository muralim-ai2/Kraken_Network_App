from sqlalchemy.orm import Session
from sqlalchemy import func, distinct
from datetime import datetime, timedelta

from backend.models.user import User
from backend.models.signal import Signal
from backend.models.interaction import Interaction, InteractionType, Contribution

class AnalyticsService:
    def get_network_stats(self, db: Session):
        """
        Aggregates high-level network statistics.
        """
        # Total Signals
        total_signals = db.query(func.count(Signal.id)).scalar()
        
        # Total Interactions
        total_interactions = db.query(func.count(Interaction.id)).scalar()
        
        # Active Users
        total_users = db.query(func.count(User.id)).scalar()
        
        # Signals by Type
        signals_by_type = db.query(
            Signal.signal_type, func.count(Signal.id)
        ).group_by(Signal.signal_type).all()
        
        return {
            "total_signals": total_signals,
            "total_interactions": total_interactions,
            "total_users": total_users,
            "signals_by_type": {t: c for t, c in signals_by_type}
        }

    def get_contribution_stats(self, db: Session):
        """
        Get contribution metrics and breakdown.
        """
        total_contributions = db.query(func.count(Contribution.id)).scalar()
        
        # Contributions by user
        contributions_by_user = db.query(
            User.full_name,
            func.count(Contribution.id).label('count')
        ).join(Contribution, User.id == Contribution.user_id)\
         .group_by(User.id, User.full_name).all()
        
        # Signals with contributions
        signals_with_contributions = db.query(
            func.count(distinct(Contribution.target_signal_id))
        ).scalar()
        
        total_signals = db.query(func.count(Signal.id)).scalar()
        contribution_rate = (signals_with_contributions / total_signals * 100) if total_signals > 0 else 0
        
        return {
            "total_contributions": total_contributions,
            "contribution_rate": round(contribution_rate, 1),
            "signals_with_contributions": signals_with_contributions,
            "top_contributors": [
                {"name": name, "count": count} 
                for name, count in contributions_by_user[:5]
            ]
        }
    
    def get_interaction_breakdown(self, db: Session):
        """
        Analyze interaction types and calculate CTR.
        """
        views = db.query(func.count(Interaction.id))\
            .filter(Interaction.interaction_type == InteractionType.VIEW).scalar()
        
        clicks = db.query(func.count(Interaction.id))\
            .filter(Interaction.interaction_type == InteractionType.CLICK).scalar()
        
        ctr = (clicks / views * 100) if views > 0 else 0
        
        return {
            "views": views,
            "clicks": clicks,
            "click_through_rate": round(ctr, 1)
        }
    
    def get_surface_quality_metrics(self, db: Session, user_id: int):
        """
        Calculate surface quality based on 60/30/10 distribution.
        This is a simplified version - in production, track actual match types.
        """
        # For MVP, we'll simulate based on interaction patterns
        total_interactions = db.query(func.count(Interaction.id))\
            .filter(Interaction.user_id == user_id).scalar()
        
        # Simulate trajectory clarity progression
        # In real app, this would be calculated from profile data
        sessions = min(3, max(1, total_interactions // 5))
        trajectory_clarity = {
            1: 32,
            2: 71,
            3: 94
        }.get(sessions, 94)
        
        return {
            "current_session": sessions,
            "trajectory_clarity": trajectory_clarity,
            "distribution": {
                "aligned": 60,
                "adjacent": 30,
                "serendipity": 10
            }
        }
    
    def get_momentum_progression(self, db: Session, user_id: int):
        """
        Track user's momentum and trajectory clarity over time.
        """
        # Get user's interaction history
        interactions = db.query(Interaction)\
            .filter(Interaction.user_id == user_id)\
            .order_by(Interaction.created_at).all()
        
        if not interactions:
            return {"sessions": []}
        
        # Group into sessions (every 5 interactions = 1 session)
        sessions = []
        for i in range(0, len(interactions), 5):
            session_interactions = interactions[i:i+5]
            session_num = (i // 5) + 1
            
            # Calculate trajectory clarity based on session
            clarity = min(94, 32 + (session_num - 1) * 39)
            
            sessions.append({
                "session": session_num,
                "trajectory_clarity": clarity,
                "interactions": len(session_interactions),
                "timestamp": session_interactions[0].created_at.isoformat()
            })
        
        return {"sessions": sessions[:10]}  # Last 10 sessions

    def get_momentum_distribution(self, db: Session):
        """
        Analyzes the distribution of momentum states across all signals.
        """
        recent_signals = db.query(Signal).order_by(Signal.created_at.desc()).limit(100).all()
        
        from backend.services.momentum_service import momentum_service
        
        distribution = {
            "exploring": 0,
            "stuck": 0,
            "launching": 0,
            "finishing": 0,
            "neutral": 0
        }
        
        for signal in recent_signals:
            momentum = momentum_service.detect_momentum(signal.content)
            distribution[momentum] += 1
            
        return distribution

analytics_service = AnalyticsService()
