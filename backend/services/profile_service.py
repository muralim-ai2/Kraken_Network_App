from sqlalchemy.orm import Session
from typing import List, Dict, Any
import json
from datetime import datetime

from backend.models.user import User, UserProfile
from backend.models.interaction import Interaction
from backend.models.signal import Signal

class ProfileService:
    def update_behavioral_profile(self, db: Session, user: User, interaction: Interaction):
        """
        Updates the user's behavioral profile based on a new interaction.
        - Updates momentum history
        - Recalculates trajectory clarity
        - Adjusts internal embedding (conceptual position) - Placeholder for now
        """
        profile = user.profile
        if not profile:
            # Create profile if it doesn't exist
            profile = UserProfile(user_id=user.id, momentum_history=[])
            db.add(profile)
            db.commit()
            db.refresh(profile)

        # 1. Update Momentum History
        # We only add to history on significant interactions (e.g., CLICK, SAVE, CONTRIBUTE)
        # For VIEW, we might just update a temporary session state
        if interaction.interaction_type in ["click", "save", "contribute"]:
            # Get the momentum of the signal interacted with
            # For now, we'll re-detect it or assume it was stored. 
            # Let's re-detect for simplicity since we didn't store it on Signal model yet
            from backend.services.momentum_service import momentum_service
            signal_momentum = momentum_service.detect_momentum(interaction.signal.content)
            
            history = list(profile.momentum_history) if profile.momentum_history else []
            history.append({
                "momentum": signal_momentum,
                "timestamp": datetime.utcnow().isoformat(),
                "signal_id": interaction.signal_id
            })
            
            # Keep history manageable (e.g., last 50 items)
            if len(history) > 50:
                history = history[-50:]
                
            profile.momentum_history = history
            
            # Update current momentum to match latest interaction (simplified logic)
            profile.current_momentum = signal_momentum

        # 2. Update Trajectory Clarity
        # Simple heuristic: Consistency in momentum increases clarity
        self._update_trajectory_clarity(profile)
        
        db.commit()
        db.refresh(profile)

    def _update_trajectory_clarity(self, profile: UserProfile):
        """
        Calculates a 0-100 score based on the consistency of recent actions.
        """
        if not profile.momentum_history or len(profile.momentum_history) < 3:
            profile.trajectory_clarity = 10 # Low confidence start
            return

        recent_history = profile.momentum_history[-10:]
        momentums = [h["momentum"] for h in recent_history]
        
        # Count most frequent momentum
        if not momentums:
            return
            
        from collections import Counter
        counts = Counter(momentums)
        most_common = counts.most_common(1)[0]
        
        # Ratio of dominant momentum
        consistency = most_common[1] / len(momentums)
        
        # Map 0.3-1.0 to 10-100
        clarity = int(consistency * 100)
        profile.trajectory_clarity = min(100, max(10, clarity))

profile_service = ProfileService()
