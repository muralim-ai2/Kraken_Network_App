from sqlalchemy.orm import Session
from typing import List, Dict, Any
import random
from backend.models.signal import Signal, SignalType
from backend.models.user import User
from backend.services.embedding_service import embedding_service

class SurfaceService:
    def get_cold_start_surface(self, db: Session, user: User, limit: int = 10) -> List[Dict[str, Any]]:
        """
        Generates the initial surface (feed) for a user (Session 1).
        Logic: 60% High Alignment (Keyword/Semantic), 30% Adjacent, 10% Random.
        For MVP/Cold Start without history, we might rely on recent signals or a basic interest match if available.
        """
        # 1. Fetch all recent signals (in a real app, we'd use vector search)
        # For MVP, we'll fetch a larger pool and re-rank in memory
        candidate_signals = db.query(Signal).order_by(Signal.created_at.desc()).limit(100).all()
        
        if not candidate_signals:
            return []

        # 2. Calculate scores (Mock scoring for now based on simple heuristics or random if no user profile)
        # In a real implementation, we'd compare user's profile embedding with signal embeddings
        scored_signals = []
        for signal in candidate_signals:
            # Mock score: random float between 0 and 1
            # In reality: embedding_service.calculate_similarity(user_embedding, signal_embedding)
            score = random.random() 
            scored_signals.append({"signal": signal, "score": score})
        
        # Sort by score descending
        scored_signals.sort(key=lambda x: x["score"], reverse=True)
        
        # 3. Apply 60/30/10 Distribution
        # Target counts
        count_high = int(limit * 0.6)
        count_adjacent = int(limit * 0.3)
        count_random = limit - count_high - count_adjacent
        
        surface = []
        
        # High Alignment (Top scored)
        high_alignment_pool = scored_signals[:count_high]
        for item in high_alignment_pool:
            item["match_type"] = "high_alignment"
            surface.append(item)
            
        # Adjacent (Next tier)
        # We skip some to simulate "adjacency" rather than just next best
        start_adj = count_high + 2 
        end_adj = start_adj + count_adjacent
        adjacent_pool = scored_signals[start_adj:end_adj]
        for item in adjacent_pool:
            item["match_type"] = "adjacent"
            surface.append(item)
            
        # Random (From the tail)
        if count_random > 0:
            remaining_pool = scored_signals[end_adj:]
            if remaining_pool:
                random_picks = random.sample(remaining_pool, min(len(remaining_pool), count_random))
                for item in random_picks:
                    item["match_type"] = "random"
                    surface.append(item)
        
        # Fallback if we don't have enough signals
        if len(surface) < limit:
            # Fill with whatever is left from the top that isn't already in surface
            existing_ids = {item["signal"].id for item in surface}
            for item in scored_signals:
                if item["signal"].id not in existing_ids:
                    item["match_type"] = "fallback"
                    surface.append(item)
                    if len(surface) >= limit:
                        break
                        
        return surface

    def get_calibrated_surface(self, db: Session, user: User, limit: int = 10) -> List[Dict[str, Any]]:
        """
        Generates the calibrated surface (Session 2).
        Logic: Biases towards signals that match the momentum of previous positive interactions.
        """
        # 1. Analyze User History
        profile = user.profile
        if not profile or not profile.momentum_history:
            return self.get_cold_start_surface(db, user, limit)
            
        # Get recent positive momentum
        recent_momentum = [h["momentum"] for h in profile.momentum_history[-5:]]
        if not recent_momentum:
             return self.get_cold_start_surface(db, user, limit)
             
        from collections import Counter
        most_common_momentum = Counter(recent_momentum).most_common(1)[0][0]
        
        # 2. Fetch Candidates
        candidate_signals = db.query(Signal).order_by(Signal.created_at.desc()).limit(100).all()
        
        # 3. Score with Momentum Bias
        scored_signals = []
        for signal in candidate_signals:
            # Base score (similarity)
            score = random.random() # Placeholder for embedding similarity
            
            # Momentum Boost
            # We detect momentum on the fly if not stored (ideally stored)
            from backend.services.momentum_service import momentum_service
            signal_momentum = momentum_service.detect_momentum(signal.content)
            
            if signal_momentum == most_common_momentum:
                score *= 1.5 # 50% boost for matching momentum
            elif signal_momentum == "neutral":
                score *= 1.0
            else:
                score *= 0.8 # Slight penalty for mismatch
                
            scored_signals.append({"signal": signal, "score": score, "momentum": signal_momentum})
            
        scored_signals.sort(key=lambda x: x["score"], reverse=True)
        
        # 4. Apply Distribution (Same 60/30/10 but on biased scores)
        # ... (Reuse logic or refactor)
        # For brevity, let's just take top N for now, but ideally we keep the distribution
        
        surface = []
        count_high = int(limit * 0.6)
        count_adjacent = int(limit * 0.3)
        count_random = limit - count_high - count_adjacent
        
        # High Alignment
        for item in scored_signals[:count_high]:
            item["match_type"] = "calibrated_high"
            surface.append(item)
            
        # Adjacent
        start_adj = count_high + 2
        end_adj = start_adj + count_adjacent
        for item in scored_signals[start_adj:end_adj]:
            item["match_type"] = "calibrated_adjacent"
            surface.append(item)
            
        # Random
        remaining = scored_signals[end_adj:]
        if remaining:
            random_picks = random.sample(remaining, min(len(remaining), count_random))
            for item in random_picks:
                item["match_type"] = "random"
                surface.append(item)
                
        return surface

    def get_trajectory_surface(self, db: Session, user: User, limit: int = 10) -> List[Dict[str, Any]]:
        """
        Generates the trajectory-aware surface (Session 3).
        Logic: Uses trajectory clarity to find signals that represent the 'next step' or 'destination'.
        """
        profile = user.profile
        if not profile or profile.trajectory_clarity < 30:
             # Fallback to calibrated if trajectory is unclear
             return self.get_calibrated_surface(db, user, limit)
             
        # Determine 'Next Step' Momentum
        # Exploring -> Stuck/Problem Solving
        # Stuck -> Launching/Finishing
        # Launching -> Consulting/Exploring
        
        # Simplified transition logic
        current_momentum = profile.current_momentum
        target_momentum = "neutral"
        
        if current_momentum == "exploring":
            target_momentum = "stuck" # Or problem solving
        elif current_momentum == "stuck":
            target_momentum = "finishing" # Or launching
        elif current_momentum == "finishing":
            target_momentum = "launching"
        elif current_momentum == "launching":
            target_momentum = "exploring" # Cycle back
            
        # 2. Fetch Candidates
        candidate_signals = db.query(Signal).order_by(Signal.created_at.desc()).limit(100).all()
        
        # 3. Score with Trajectory Bias
        scored_signals = []
        for signal in candidate_signals:
            score = random.random() # Base similarity
            
            from backend.services.momentum_service import momentum_service
            signal_momentum = momentum_service.detect_momentum(signal.content)
            
            if signal_momentum == target_momentum:
                score *= 2.0 # Huge boost for trajectory match
            elif signal_momentum == current_momentum:
                score *= 1.2 # Small boost for current state
            else:
                score *= 0.8
                
            scored_signals.append({"signal": signal, "score": score, "momentum": signal_momentum})
            
        scored_signals.sort(key=lambda x: x["score"], reverse=True)
        
        # 4. Apply Distribution (High Clarity = More Focused)
        # If clarity is high (>80), we might show 80% High Alignment
        
        surface = []
        # For MVP, stick to 60/30/10 but with the trajectory-biased scores
        
        count_high = int(limit * 0.6)
        count_adjacent = int(limit * 0.3)
        count_random = limit - count_high - count_adjacent
        
        # High Alignment
        for item in scored_signals[:count_high]:
            item["match_type"] = "trajectory_target"
            surface.append(item)
            
        # Adjacent
        start_adj = count_high + 2
        end_adj = start_adj + count_adjacent
        for item in scored_signals[start_adj:end_adj]:
            item["match_type"] = "trajectory_adjacent"
            surface.append(item)
            
        # Random
        remaining = scored_signals[end_adj:]
        if remaining:
            random_picks = random.sample(remaining, min(len(remaining), count_random))
            for item in random_picks:
                item["match_type"] = "random"
                surface.append(item)
                
        return surface

surface_service = SurfaceService()
