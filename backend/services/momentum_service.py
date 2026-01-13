import re
from typing import Dict, List

class MomentumService:
    def __init__(self):
        # Keywords/Patterns for each momentum state
        self.patterns = {
            "exploring": [
                r"looking for", r"curious about", r"researching", r"learning", 
                r"exploring", r"wondering if", r"has anyone", r"thoughts on",
                r"investigating", r"reading about"
            ],
            "stuck": [
                r"stuck on", r"blocked by", r"help with", r"issue with", 
                r"error", r"failing to", r"can't figure out", r"struggling",
                r"bug", r"problem"
            ],
            "launching": [
                r"launching", r"releasing", r"shipping", r"announced", 
                r"published", r"live now", r"check out", r"built a",
                r"created a", r"just shipped"
            ],
            "finishing": [
                r"wrapping up", r"almost done", r"polishing", r"refactoring",
                r"optimizing", r"finalizing", r"cleaning up", r"last steps"
            ]
        }

    def detect_momentum(self, text: str) -> str:
        """
        Analyzes text to determine the momentum state.
        Returns: 'exploring', 'stuck', 'launching', 'finishing', or 'neutral'
        """
        text_lower = text.lower()
        scores = {k: 0 for k in self.patterns.keys()}
        
        for state, patterns in self.patterns.items():
            for pattern in patterns:
                if re.search(pattern, text_lower):
                    scores[state] += 1
        
        # Get state with max score
        max_score = 0
        detected_state = "neutral"
        
        for state, score in scores.items():
            if score > max_score:
                max_score = score
                detected_state = state
        
        # If tie or 0, default to neutral (or exploring if we want a default bias)
        return detected_state

    def get_momentum_color(self, momentum: str) -> str:
        """Returns a color code for the momentum state."""
        colors = {
            "exploring": "blue",
            "stuck": "red",
            "launching": "green",
            "finishing": "yellow",
            "neutral": "gray"
        }
        return colors.get(momentum, "gray")

momentum_service = MomentumService()
