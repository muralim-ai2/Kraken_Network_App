# Intent Network - Complete Development Specification

## Reference Materials

### Required Documentation
Before beginning development, thoroughly review these reference materials:

1. **Networking App Concept Document** (`networking_app_concept.md`)
   - Core philosophy and fundamental principles
   - The 60/30/10 distribution model
   - Momentum matching mechanics
   - Signal-based positioning approach
   - What makes this NOT a feed
   - Success metrics (internal only)

2. **Pitch Demo Screenshots** (`/screenshots/` folder)
   - Session 1: Cold Start experience
   - Session 2: Calibration with behavioral learning
   - Session 3: Trajectory lock with high-quality matches
   - Learning screens showing system intelligence
   - Conceptual space positioning visualization
   - Trajectory clarity progression (32% → 71% → 94%)
   - Both demo paths: Professor (problem-solving) and Philosopher (exploration)

### Key Principles from Reference Materials

**From Concept Document:**
- No endless scrolling feeds, popularity contests, or viral mechanics
- Bias toward action and concrete collaboration
- Organic connection based on current momentum and trajectory
- Signal-based positioning, not profile-based matching
- Bounded surface (10-15 signals), not infinite feed
- 60% high-alignment, 30% adjacent-possible, 10% serendipity
- System learns through behavior, not declaration

**From Demo:**
- Professor path: stuck → problem-solving → consulting engagements
- Philosopher path: exploring → exploring → exploring (persistent exploration)
- Trajectory clarity increases: 32% → 71% → 94%
- Visual breadcrumbs guide demo path (yellow "DEMO PATH" indicators)
- Confidence metrics show system learning
- Conceptual space shows diagonal movement (vague → precise)

---

## Project Overview

Build a signal-based networking platform that learns user behavioral trajectories through interaction patterns rather than upfront profiling. The system positions users in conceptual space using semantic embeddings and surfaces relevant connections based on momentum phase alignment.

**Critical Constraint:** The system must support both forced progression (problem-solvers moving through phases) AND persistent exploration (researchers staying in discovery mode). Do not force all users through the same journey.

---

## Technology Stack (Optimal for Requirements)

### Backend
- **FastAPI** (Python 3.11+) - Fast, modern, auto-generates API docs, excellent for ML integration
- **SQLite** (development) / **PostgreSQL** (production) - Simple local dev, production-ready migration
- **SQLAlchemy ORM** - Database abstraction, easy migrations
- **Sentence-Transformers** (`all-MiniLM-L6-v2`) - Free, local embeddings, 384-dimensional, CPU-friendly
- **numpy** - Vector operations
- **scikit-learn** - Distance calculations and clustering
- **python-jose** - JWT authentication
- **passlib** - Password hashing

### Frontend
- **React 18** with **Vite** - Fast dev experience, matches prototype
- **TailwindCSS** - Matches existing design system from demo
- **React Router** - Navigation between sessions/views
- **Axios** - API communication
- **Recharts** - Analytics visualizations (trajectory charts, session history)
- **Lucide React** - Icons (consistent with demo)

### ML/Embeddings
- **sentence-transformers** library - Free, runs locally, no API costs
- **Model:** `all-MiniLM-L6-v2` - 384 dimensions, good balance of quality/speed
- Download at build time to avoid runtime delays

### DevOps
- **Docker** + **docker-compose** - One-command local development
- **nginx** - Reverse proxy for production
- **pytest** - Backend testing
- **React Testing Library** - Frontend testing

---

## Database Schema

### Users Table
```sql
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    email VARCHAR(255) UNIQUE NOT NULL,
    hashed_password VARCHAR(255) NOT NULL,
    name VARCHAR(255),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    last_active TIMESTAMP,
    profile_data JSON  -- stores any additional profile info
);
```

### Signals Table
```sql
CREATE TABLE signals (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    signal_text TEXT NOT NULL,
    embedding BLOB NOT NULL,  -- stores numpy array as bytes (384 floats)
    momentum_phase VARCHAR(50),  -- exploring, stuck, launching, finishing
    domain VARCHAR(255),  -- inferred domain/topic
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    expires_at TIMESTAMP,  -- signals can be time-bound
    is_active BOOLEAN DEFAULT TRUE,
    FOREIGN KEY (user_id) REFERENCES users(id)
);

CREATE INDEX idx_signals_user ON signals(user_id);
CREATE INDEX idx_signals_active ON signals(is_active);
CREATE INDEX idx_signals_momentum ON signals(momentum_phase);
```

### Interactions Table
```sql
CREATE TABLE interactions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    signal_id INTEGER NOT NULL,
    interaction_type VARCHAR(50),  -- view, dwell, contribute, ignore
    dwell_time_seconds INTEGER,  -- time spent viewing signal
    contribution_text TEXT,  -- if interaction_type is 'contribute'
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id),
    FOREIGN KEY (signal_id) REFERENCES signals(id)
);

CREATE INDEX idx_interactions_user ON interactions(user_id);
CREATE INDEX idx_interactions_signal ON interactions(signal_id);
```

### Contributions Table
```sql
CREATE TABLE contributions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    signal_id INTEGER NOT NULL,
    contributor_id INTEGER NOT NULL,
    contribution_text TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (signal_id) REFERENCES signals(id),
    FOREIGN KEY (contributor_id) REFERENCES users(id)
);

CREATE INDEX idx_contributions_signal ON contributions(signal_id);
CREATE INDEX idx_contributions_contributor ON contributions(contributor_id);
```

### Responses Table
```sql
CREATE TABLE responses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    contribution_id INTEGER NOT NULL,
    responder_id INTEGER NOT NULL,
    response_text TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (contribution_id) REFERENCES contributions(id),
    FOREIGN KEY (responder_id) REFERENCES users(id)
);

CREATE INDEX idx_responses_contribution ON responses(contribution_id);
```

### Conversations Table
```sql
CREATE TABLE conversations (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user1_id INTEGER NOT NULL,
    user2_id INTEGER NOT NULL,
    origin_signal_id INTEGER,  -- which signal started this conversation
    status VARCHAR(50) DEFAULT 'active',  -- active, dormant, completed
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    last_message_at TIMESTAMP,
    FOREIGN KEY (user1_id) REFERENCES users(id),
    FOREIGN KEY (user2_id) REFERENCES users(id),
    FOREIGN KEY (origin_signal_id) REFERENCES signals(id)
);

CREATE INDEX idx_conversations_users ON conversations(user1_id, user2_id);
```

### User Behavioral Profile Table
```sql
CREATE TABLE user_profiles (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER UNIQUE NOT NULL,
    preferred_momentum_phases JSON,  -- {"exploring": 0.8, "stuck": 0.2}
    topic_clusters JSON,  -- domains user engages with
    contribution_style VARCHAR(100),  -- domain_expertise, technical, collaborative
    response_rate FLOAT,  -- how often they respond to contributions
    trajectory_clarity FLOAT,  -- 0-1 confidence score
    position_embedding BLOB,  -- current position in conceptual space (384 floats)
    session_count INTEGER DEFAULT 0,
    last_updated TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id)
);

CREATE INDEX idx_user_profiles_user ON user_profiles(user_id);
```

### Sessions Table (for analytics)
```sql
CREATE TABLE sessions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    session_number INTEGER,  -- 1, 2, 3, etc.
    started_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    ended_at TIMESTAMP,
    signals_viewed INTEGER DEFAULT 0,
    contributions_made INTEGER DEFAULT 0,
    responses_received INTEGER DEFAULT 0,
    FOREIGN KEY (user_id) REFERENCES users(id)
);

CREATE INDEX idx_sessions_user ON sessions(user_id);
```

### Analytics Events Table
```sql
CREATE TABLE analytics_events (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    event_type VARCHAR(100),  -- signal_view, contribution_send, response_receive, surface_generated, etc.
    event_data JSON,  -- flexible data storage
    session_id INTEGER,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id),
    FOREIGN KEY (session_id) REFERENCES sessions(id)
);

CREATE INDEX idx_analytics_user ON analytics_events(user_id);
CREATE INDEX idx_analytics_type ON analytics_events(event_type);
```

---

## Backend API Structure

### Authentication Endpoints
```
POST   /api/auth/register          - Create new user account
POST   /api/auth/login             - Login and get JWT token
POST   /api/auth/logout            - Invalidate token (optional)
GET    /api/auth/me                - Get current user info
```

### Signal Endpoints
```
POST   /api/signals                - Create new signal
GET    /api/signals/surface        - Get personalized signal surface (60/30/10)
                                     Query params: session_number (int)
GET    /api/signals/{id}           - Get specific signal details
PUT    /api/signals/{id}           - Update user's own signal
DELETE /api/signals/{id}           - Deactivate signal
```

### Interaction Endpoints
```
POST   /api/interactions           - Record interaction (view, dwell, etc)
                                     Body: { signal_id, interaction_type, dwell_time_seconds? }
POST   /api/contributions          - Submit contribution to signal
                                     Body: { signal_id, contribution_text }
GET    /api/contributions/{signal_id} - Get contributions for signal
POST   /api/responses              - Respond to contribution
                                     Body: { contribution_id, response_text }
```

### Profile & Analytics Endpoints
```
GET    /api/profile                - Get user's behavioral profile
GET    /api/profile/trajectory     - Get trajectory clarity and positioning data
GET    /api/profile/conversations  - Get active conversations
GET    /api/analytics/sessions     - Get user's session history
GET    /api/analytics/engagement   - Get engagement metrics
                                     Returns: { total_sessions, total_contributions, 
                                               trajectory_progression[], active_conversations }
```

### System Endpoints (Development/Demo)
```
POST   /api/system/seed            - Seed database with demo data
GET    /api/system/health          - Health check
DELETE /api/system/reset           - Reset database (dev only)
```

---

## Backend Implementation Details

### Project Structure
```
backend/
├── main.py                  # FastAPI application entry point
├── requirements.txt         # Python dependencies
├── Dockerfile
├── models/
│   ├── __init__.py
│   ├── user.py             # User, UserProfile models
│   ├── signal.py           # Signal model
│   ├── interaction.py      # Interaction, Contribution, Response models
│   ├── session.py          # Session, AnalyticsEvent models
│   └── conversation.py     # Conversation model
├── schemas/
│   ├── __init__.py
│   ├── user.py             # Pydantic schemas for requests/responses
│   ├── signal.py
│   └── analytics.py
├── services/
│   ├── __init__.py
│   ├── embedding_service.py      # Sentence-transformers wrapper
│   ├── momentum_service.py       # Momentum phase detection
│   ├── surface_service.py        # 60/30/10 surface generation
│   ├── profile_service.py        # User profile updates
│   └── analytics_service.py      # Analytics tracking and metrics
├── routers/
│   ├── __init__.py
│   ├── auth.py             # Authentication routes
│   ├── signals.py          # Signal routes
│   ├── interactions.py     # Interaction routes
│   ├── profile.py          # Profile routes
│   └── system.py           # System routes
├── database.py             # Database connection and session
├── auth.py                 # JWT auth utilities
├── config.py               # Configuration management
└── tests/
    ├── test_embedding.py
    ├── test_momentum.py
    ├── test_surface.py
    └── test_api.py
```

### Embedding Service Implementation
```python
# services/embedding_service.py

from sentence_transformers import SentenceTransformer
import numpy as np
from typing import List, Tuple
import logging

logger = logging.getLogger(__name__)

class EmbeddingService:
    """Service for generating and working with signal embeddings"""
    
    def __init__(self):
        """Initialize the embedding model (loads once at startup)"""
        logger.info("Loading sentence-transformers model...")
        self.model = SentenceTransformer('all-MiniLM-L6-v2')
        self.dimension = 384
        logger.info(f"Model loaded. Embedding dimension: {self.dimension}")
        
    def encode_signal(self, signal_text: str) -> np.ndarray:
        """
        Convert signal text to embedding vector
        
        Args:
            signal_text: The signal text to encode
            
        Returns:
            numpy array of shape (384,) with float32 dtype
        """
        embedding = self.model.encode(
            signal_text, 
            convert_to_numpy=True,
            show_progress_bar=False
        )
        return embedding.astype(np.float32)
    
    def calculate_similarity(
        self, 
        embedding1: np.ndarray, 
        embedding2: np.ndarray
    ) -> float:
        """
        Calculate cosine similarity between two embeddings
        
        Args:
            embedding1: First embedding vector
            embedding2: Second embedding vector
            
        Returns:
            Similarity score between -1 and 1 (typically 0 to 1)
        """
        from sklearn.metrics.pairwise import cosine_similarity
        return float(cosine_similarity([embedding1], [embedding2])[0][0])
    
    def find_nearest_signals(
        self, 
        user_embedding: np.ndarray, 
        candidate_embeddings: List[Tuple[int, np.ndarray]], 
        k: int = 20
    ) -> List[Tuple[int, float]]:
        """
        Find k nearest signals to user position in conceptual space
        
        Args:
            user_embedding: User's position embedding
            candidate_embeddings: List of (signal_id, embedding) tuples
            k: Number of nearest neighbors to return
            
        Returns:
            List of (signal_id, similarity_score) sorted by similarity (high to low)
        """
        similarities = [
            (signal_id, self.calculate_similarity(user_embedding, embedding))
            for signal_id, embedding in candidate_embeddings
        ]
        return sorted(similarities, key=lambda x: x[1], reverse=True)[:k]
    
    def calculate_centroid(self, embeddings: List[np.ndarray]) -> np.ndarray:
        """
        Calculate centroid of multiple embeddings (for user positioning)
        
        Args:
            embeddings: List of embedding vectors
            
        Returns:
            Centroid embedding vector
        """
        if not embeddings:
            return np.zeros(self.dimension, dtype=np.float32)
        return np.mean(embeddings, axis=0).astype(np.float32)
    
    @staticmethod
    def embedding_to_bytes(embedding: np.ndarray) -> bytes:
        """Convert numpy array to bytes for database storage"""
        return embedding.tobytes()
    
    @staticmethod
    def bytes_to_embedding(data: bytes) -> np.ndarray:
        """Convert bytes back to numpy array"""
        return np.frombuffer(data, dtype=np.float32)
```

### Momentum Detection Service
```python
# services/momentum_service.py

import re
from typing import Dict, List

class MomentumDetector:
    """Service for detecting momentum phase from signal text"""
    
    # Linguistic patterns for each phase
    PHASE_PATTERNS = {
        'exploring': [
            r'\bexploring\b', r'\bresearching\b', r'\blooking into\b',
            r'\bcurious about\b', r'\bwondering\b', r'\binvestigating\b',
            r'\blearning about\b', r'\bstudying\b', r'\bdiscovering\b'
        ],
        'stuck': [
            r'\bstuck\b', r'\bstruggling\b', r'\bneed help\b',
            r'\bcan\'t figure out\b', r'\bhitting a wall\b', r'\bblocked\b',
            r'\bchallenged by\b', r'\bconfused about\b', r'\bneed feedback\b'
        ],
        'launching': [
            r'\blaunching\b', r'\bstarting\b', r'\babout to release\b',
            r'\bgoing live\b', r'\bready to\b', r'\bintroducing\b',
            r'\bkicking off\b', r'\bbeginning\b', r'\brolling out\b'
        ],
        'finishing': [
            r'\bfinishing\b', r'\balmost done\b', r'\bwrapping up\b',
            r'\bfinal stages\b', r'\bcompleting\b', r'\bpolishing\b',
            r'\bnearly complete\b', r'\bclosing out\b', r'\bfinalizing\b'
        ]
    }
    
    def detect_phase(self, signal_text: str) -> str:
        """
        Detect momentum phase from signal text using linguistic patterns
        
        Args:
            signal_text: The signal text to analyze
            
        Returns:
            One of: 'exploring', 'stuck', 'launching', 'finishing'
            Defaults to 'exploring' if ambiguous
        """
        text_lower = signal_text.lower()
        
        # Count pattern matches for each phase
        scores = {phase: 0 for phase in self.PHASE_PATTERNS}
        
        for phase, patterns in self.PHASE_PATTERNS.items():
            for pattern in patterns:
                if re.search(pattern, text_lower):
                    scores[phase] += 1
        
        # Return phase with highest score
        max_phase = max(scores.items(), key=lambda x: x[1])
        
        # Default to exploring if no matches
        return max_phase[0] if max_phase[1] > 0 else 'exploring'
    
    def extract_domain_keywords(self, signal_text: str) -> List[str]:
        """
        Extract key domain-related terms from signal
        (Simplified implementation - can be enhanced with NLP)
        
        Args:
            signal_text: The signal text
            
        Returns:
            List of domain keywords
        """
        # Remove common words and extract meaningful terms
        stopwords = {'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for'}
        words = re.findall(r'\b\w+\b', signal_text.lower())
        keywords = [w for w in words if w not in stopwords and len(w) > 3]
        return keywords[:5]  # Return top 5 keywords
```

### Surface Generation Service
```python
# services/surface_service.py

from typing import List, Dict, Optional
import random
import numpy as np
from sqlalchemy.orm import Session
from models.signal import Signal
from models.user import UserProfile
from models.interaction import Interaction
from services.embedding_service import EmbeddingService
import logging

logger = logging.getLogger(__name__)

class SurfaceGenerator:
    """
    Service for generating personalized signal surfaces
    Implements the 60/30/10 distribution model from concept doc
    """
    
    def __init__(self, embedding_service: EmbeddingService):
        self.embedding_service = embedding_service
        
    def generate_surface(
        self, 
        user_id: int,
        session_number: int,
        db: Session
    ) -> List[Dict]:
        """
        Generate 60/30/10 surface for user based on session number
        
        Args:
            user_id: User requesting surface
            session_number: Which session (1, 2, 3+)
            db: Database session
            
        Returns:
            List of signal dictionaries with alignment scores and match types
        """
        logger.info(f"Generating surface for user {user_id}, session {session_number}")
        
        # Get user profile
        user_profile = db.query(UserProfile).filter(
            UserProfile.user_id == user_id
        ).first()
        
        if not user_profile:
            raise ValueError(f"User profile not found for user {user_id}")
        
        # Get all active signals (excluding user's own)
        all_signals = db.query(Signal).filter(
            Signal.user_id != user_id,
            Signal.is_active == True
        ).all()
        
        if not all_signals:
            logger.warning("No active signals available")
            return []
        
        # Get user interactions
        user_interactions = db.query(Interaction).filter(
            Interaction.user_id == user_id
        ).all()
        
        # Route to appropriate generation strategy
        if session_number == 1:
            return self._generate_cold_start_surface(
                all_signals, user_profile, db
            )
        elif session_number == 2:
            return self._generate_calibrated_surface(
                all_signals, user_profile, user_interactions, db
            )
        else:
            return self._generate_trajectory_surface(
                all_signals, user_profile, user_interactions, db
            )
    
    def _generate_cold_start_surface(
        self, 
        signals: List[Signal], 
        user_profile: UserProfile,
        db: Session
    ) -> List[Dict]:
        """
        Session 1: Keyword/semantic similarity only
        Weak matches expected - this is acceptable per concept doc
        """
        logger.info("Generating cold start surface (Session 1)")
        
        user_embedding = self.embedding_service.bytes_to_embedding(
            user_profile.position_embedding
        )
        
        # Calculate similarities for all signals
        signal_scores = []
        for signal in signals:
            signal_embedding = self.embedding_service.bytes_to_embedding(
                signal.embedding
            )
            similarity = self.embedding_service.calculate_similarity(
                user_embedding, signal_embedding
            )
            
            signal_scores.append({
                'signal': signal,
                'alignment': int(similarity * 100),
                'similarity': similarity
            })
        
        # Sort by similarity
        signal_scores.sort(key=lambda x: x['similarity'], reverse=True)
        
        # Apply 60/30/10 distribution
        # 60% = 6 signals, 30% = 3 signals, 10% = 1 signal
        high_alignment = signal_scores[:6]
        adjacent = signal_scores[6:9] if len(signal_scores) > 6 else []
        random_pool = signal_scores[9:] if len(signal_scores) > 9 else []
        random_signals = random.sample(random_pool, min(1, len(random_pool)))
        
        # Tag match types
        for item in high_alignment:
            item['match_type'] = 'keyword'
        for item in adjacent:
            item['match_type'] = 'adjacent'
        for item in random_signals:
            item['match_type'] = 'random'
        
        result = high_alignment + adjacent + random_signals
        
        # Convert to serializable format
        return self._format_surface_results(result)
    
    def _generate_calibrated_surface(
        self, 
        signals: List[Signal], 
        user_profile: UserProfile,
        interactions: List[Interaction],
        db: Session
    ) -> List[Dict]:
        """
        Session 2: Incorporate behavioral patterns
        System has one data point - start calibrating
        """
        logger.info("Generating calibrated surface (Session 2)")
        
        # Analyze interaction patterns
        interacted_signal_ids = {i.signal_id for i in interactions}
        interacted_signals = [s for s in signals if s.id in interacted_signal_ids]
        
        # Extract momentum preferences
        momentum_counts = {}
        for signal in interacted_signals:
            phase = signal.momentum_phase
            momentum_counts[phase] = momentum_counts.get(phase, 0) + 1
        
        preferred_momentum = (
            max(momentum_counts.items(), key=lambda x: x[1])[0] 
            if momentum_counts else None
        )
        
        logger.info(f"Detected momentum preference: {preferred_momentum}")
        
        # Score all signals with behavioral boost
        signal_scores = []
        user_embedding = self.embedding_service.bytes_to_embedding(
            user_profile.position_embedding
        )
        
        for signal in signals:
            signal_embedding = self.embedding_service.bytes_to_embedding(
                signal.embedding
            )
            base_similarity = self.embedding_service.calculate_similarity(
                user_embedding, signal_embedding
            )
            
            # Apply momentum boost
            score = base_similarity
            if preferred_momentum and signal.momentum_phase == preferred_momentum:
                score *= 1.3
            
            signal_scores.append({
                'signal': signal,
                'alignment': int(min(score, 1.0) * 100),
                'score': score
            })
        
        signal_scores.sort(key=lambda x: x['score'], reverse=True)
        
        # Apply 60/30/10
        high = signal_scores[:6]
        adjacent = signal_scores[6:9] if len(signal_scores) > 6 else []
        random_pool = signal_scores[9:] if len(signal_scores) > 9 else []
        random_sigs = random.sample(random_pool, min(1, len(random_pool)))
        
        for item in high:
            item['match_type'] = 'behavioral'
        for item in adjacent:
            item['match_type'] = 'adjacent'
        for item in random_sigs:
            item['match_type'] = 'random'
        
        return self._format_surface_results(high + adjacent + random_sigs)
    
    def _generate_trajectory_surface(
        self, 
        signals: List[Signal], 
        user_profile: UserProfile,
        interactions: List[Interaction],
        db: Session
    ) -> List[Dict]:
        """
        Session 3+: Trajectory-aware matching
        High confidence in user positioning
        """
        logger.info("Generating trajectory surface (Session 3+)")
        
        # CRITICAL: Check if user is persistently exploring
        # Per concept doc: system should support exploration without forcing progression
        momentum_history = self._analyze_momentum_history(interactions, signals)
        is_persistent_explorer = self._detect_persistent_exploration(momentum_history)
        
        logger.info(f"Persistent explorer: {is_persistent_explorer}")
        
        user_embedding = self.embedding_service.bytes_to_embedding(
            user_profile.position_embedding
        )
        
        signal_scores = []
        for signal in signals:
            signal_embedding = self.embedding_service.bytes_to_embedding(
                signal.embedding
            )
            
            # Calculate trajectory-aware score
            score = self._calculate_trajectory_score(
                signal, 
                user_embedding, 
                signal_embedding,
                user_profile,
                interactions,
                is_persistent_explorer
            )
            
            signal_scores.append({
                'signal': signal,
                'alignment': int(min(score, 1.0) * 100),
                'score': score
            })
        
        signal_scores.sort(key=lambda x: x['score'], reverse=True)
        
        high = signal_scores[:6]
        adjacent = signal_scores[6:9] if len(signal_scores) > 6 else []
        random_pool = signal_scores[9:] if len(signal_scores) > 9 else []
        random_sigs = random.sample(random_pool, min(1, len(random_pool)))
        
        for item in high:
            item['match_type'] = 'trajectory'
        for item in adjacent:
            item['match_type'] = 'behavioral'
        for item in random_sigs:
            item['match_type'] = 'random'
        
        return self._format_surface_results(high + adjacent + random_sigs)
    
    def _calculate_trajectory_score(
        self,
        signal: Signal,
        user_embedding: np.ndarray,
        signal_embedding: np.ndarray,
        user_profile: UserProfile,
        interactions: List[Interaction],
        is_persistent_explorer: bool
    ) -> float:
        """Calculate trajectory-aware score with high confidence"""
        base_similarity = self.embedding_service.calculate_similarity(
            user_embedding, signal_embedding
        )
        
        # Boost based on momentum alignment
        momentum_prefs = user_profile.preferred_momentum_phases or {}
        momentum_boost = momentum_prefs.get(signal.momentum_phase, 0)
        
        # If persistent explorer, heavily boost exploring signals
        if is_persistent_explorer and signal.momentum_phase == 'exploring':
            momentum_boost += 0.3
        
        return min(base_similarity + momentum_boost, 1.0)
    
    def _analyze_momentum_history(
        self, 
        interactions: List[Interaction],
        signals: List[Signal]
    ) -> List[str]:
        """Extract momentum phases from interaction history"""
        signal_map = {s.id: s for s in signals}
        momentum_history = []
        
        for interaction in interactions:
            if interaction.signal_id in signal_map:
                signal = signal_map[interaction.signal_id]
                if interaction.interaction_type in ['contribute', 'dwell']:
                    momentum_history.append(signal.momentum_phase)
        
        return momentum_history
    
    def _detect_persistent_exploration(self, momentum_history: List[str]) -> bool:
        """
        Detect if user is intentionally staying in exploration phase
        Per concept doc: this is valid and should be supported
        """
        if len(momentum_history) < 3:
            return False
        
        # If 80%+ interactions are with exploring signals, user prefers exploration
        exploring_count = momentum_history.count('exploring')
        return exploring_count / len(momentum_history) >= 0.8
    
    def _format_surface_results(self, scored_signals: List[Dict]) -> List[Dict]:
        """Convert signal objects to API-friendly format"""
        results = []
        for item in scored_signals:
            signal = item['signal']
            results.append({
                'id': signal.id,
                'text': signal.signal_text,
                'contributor': signal.user.name if signal.user else 'Anonymous',
                'momentum': signal.momentum_phase,
                'domain': signal.domain,
                'alignment': item['alignment'],
                'match_type': item['match_type'],
                'created_at': signal.created_at.isoformat()
            })
        return results
```

### Profile Update Service
```python
# services/profile_service.py

from typing import List
import numpy as np
from sqlalchemy.orm import Session
from models.user import UserProfile
from models.interaction import Interaction
from models.signal import Signal
from services.embedding_service import EmbeddingService
import logging

logger = logging.getLogger(__name__)

class ProfileService:
    """Service for updating user behavioral profiles"""
    
    def __init__(self, embedding_service: EmbeddingService):
        self.embedding_service = embedding_service
    
    def update_profile_after_session(
        self,
        user_id: int,
        session_number: int,
        db: Session
    ):
        """
        Update user profile based on session behavior
        Called at end of each session
        """
        logger.info(f"Updating profile for user {user_id} after session {session_number}")
        
        profile = db.query(UserProfile).filter(
            UserProfile.user_id == user_id
        ).first()
        
        if not profile:
            raise ValueError(f"Profile not found for user {user_id}")
        
        # Get all user interactions
        interactions = db.query(Interaction).filter(
            Interaction.user_id == user_id
        ).all()
        
        # Update momentum preferences
        self._update_momentum_preferences(profile, interactions, db)
        
        # Update position embedding
        self._update_position_embedding(profile, interactions, db)
        
        # Update trajectory clarity
        self._update_trajectory_clarity(profile, interactions, session_number)
        
        # Increment session count
        profile.session_count = session_number
        
        db.commit()
        logger.info(f"Profile updated. Trajectory clarity: {profile.trajectory_clarity:.2f}")
    
    def _update_momentum_preferences(
        self,
        profile: UserProfile,
        interactions: List[Interaction],
        db: Session
    ):
        """Calculate momentum phase preferences from interactions"""
        # Get signals user engaged with
        engaged_signal_ids = [
            i.signal_id for i in interactions 
            if i.interaction_type in ['contribute', 'dwell']
        ]
        
        engaged_signals = db.query(Signal).filter(
            Signal.id.in_(engaged_signal_ids)
        ).all()
        
        # Count momentum phases
        momentum_counts = {}
        total = 0
        for signal in engaged_signals:
            phase = signal.momentum_phase
            momentum_counts[phase] = momentum_counts.get(phase, 0) + 1
            total += 1
        
        # Convert to preferences (normalized weights)
        if total > 0:
            preferences = {
                phase: count / total 
                for phase, count in momentum_counts.items()
            }
            profile.preferred_momentum_phases = preferences
    
    def _update_position_embedding(
        self,
        profile: UserProfile,
        interactions: List[Interaction],
        db: Session
    ):
        """
        Update user's position in conceptual space
        Position = centroid of signals they engaged with
        """
        # Get signals with strong engagement (contribute or long dwell)
        strong_engagement_ids = [
            i.signal_id for i in interactions
            if i.interaction_type == 'contribute' or 
               (i.interaction_type == 'dwell' and i.dwell_time_seconds > 30)
        ]
        
        engaged_signals = db.query(Signal).filter(
            Signal.id.in_(strong_engagement_ids)
        ).all()
        
        if engaged_signals:
            embeddings = [
                self.embedding_service.bytes_to_embedding(s.embedding)
                for s in engaged_signals
            ]
            
            # Calculate centroid
            centroid = self.embedding_service.calculate_centroid(embeddings)
            
            # Update profile
            profile.position_embedding = self.embedding_service.embedding_to_bytes(
                centroid
            )
    
    def _update_trajectory_clarity(
        self,
        profile: UserProfile,
        interactions: List[Interaction],
        session_number: int
    ):
        """
        Calculate trajectory clarity (confidence score)
        Increases with consistent behavior patterns
        """
        if session_number == 1:
            # Cold start - low clarity
            profile.trajectory_clarity = 0.32
        elif session_number == 2:
            # One session of behavior - moderate clarity
            # Check consistency of interactions
            interaction_types = [i.interaction_type for i in interactions]
            consistency = len(set(interaction_types)) / len(interaction_types) if interactions else 0
            profile.trajectory_clarity = 0.6 + (consistency * 0.15)
        else:
            # Multiple sessions - high clarity if consistent
            # Simplified: would analyze consistency across sessions
            profile.trajectory_clarity = min(0.85 + (session_number * 0.03), 0.99)
```

### Analytics Service
```python
# services/analytics_service.py

from typing import Dict, List
from datetime import datetime
from sqlalchemy.orm import Session
from models.analytics import AnalyticsEvent, SessionModel
from models.interaction import Interaction
from models.conversation import Conversation
import json
import logging

logger = logging.getLogger(__name__)

class AnalyticsService:
    """Service for tracking and analyzing user behavior"""
    
    def __init__(self, db: Session):
        self.db = db
    
    def track_event(
        self, 
        user_id: int, 
        event_type: str, 
        event_data: Dict,
        session_id: int = None
    ):
        """
        Track analytics event
        Non-blocking - should not fail main request flow
        """
        try:
            event = AnalyticsEvent(
                user_id=user_id,
                event_type=event_type,
                event_data=json.dumps(event_data),
                session_id=session_id,
                created_at=datetime.utcnow()
            )
            self.db.add(event)
            self.db.commit()
        except Exception as e:
            logger.error(f"Failed to track event: {e}")
            self.db.rollback()
    
    def start_session(self, user_id: int, session_number: int) -> int:
        """Start a new session for user"""
        session = SessionModel(
            user_id=user_id,
            session_number=session_number,
            started_at=datetime.utcnow()
        )
        self.db.add(session)
        self.db.commit()
        return session.id
    
    def end_session(self, session_id: int):
        """Mark session as ended"""
        session = self.db.query(SessionModel).filter(
            SessionModel.id == session_id
        ).first()
        if session:
            session.ended_at = datetime.utcnow()
            self.db.commit()
    
    def get_user_engagement_metrics(self, user_id: int) -> Dict:
        """
        Calculate comprehensive engagement metrics
        Used for analytics dashboard
        """
        sessions = self.db.query(SessionModel).filter(
            SessionModel.user_id == user_id
        ).all()
        
        total_sessions = len(sessions)
        total_contributions = sum(s.contributions_made for s in sessions)
        total_signals_viewed = sum(s.signals_viewed for s in sessions)
        avg_signals_per_session = (
            total_signals_viewed / total_sessions if total_sessions > 0 else 0
        )
        
        # Get trajectory progression
        trajectory_data = self._get_trajectory_progression(user_id)
        
        # Get active conversations
        active_conversations = self._count_active_conversations(user_id)
        
        return {
            'total_sessions': total_sessions,
            'total_contributions': total_contributions,
            'total_signals_viewed': total_signals_viewed,
            'avg_signals_per_session': round(avg_signals_per_session, 1),
            'trajectory_progression': trajectory_data,
            'active_conversations': active_conversations,
            'response_rate': self._calculate_response_rate(user_id)
        }
    
    def _get_trajectory_progression(self, user_id: int) -> List[float]:
        """Get trajectory clarity over time"""
        # Would query user_profiles history or calculate from sessions
        # Simplified implementation
        return [0.32, 0.71, 0.94]
    
    def _count_active_conversations(self, user_id: int) -> int:
        """Count active conversations for user"""
        count = self.db.query(Conversation).filter(
            (Conversation.user1_id == user_id) | (Conversation.user2_id == user_id),
            Conversation.status == 'active'
        ).count()
        return count
    
    def _calculate_response_rate(self, user_id: int) -> float:
        """Calculate how often user responds to contributions"""
        # Simplified - would track contribution responses
        return 0.0
```

---

## Frontend Structure

```
frontend/
├── public/
├── src/
│   ├── components/
│   │   ├── auth/
│   │   │   ├── LoginForm.jsx
│   │   │   └── RegisterForm.jsx
│   │   ├── signals/
│   │   │   ├── SignalInput.jsx
│   │   │   ├── SignalCard.jsx
│   │   │   ├── SignalSurface.jsx
│   │   │   └── ContributionModal.jsx
│   │   ├── analytics/
│   │   │   ├── TrajectoryChart.jsx
│   │   │   ├── SessionHistory.jsx
│   │   │   └── EngagementMetrics.jsx
│   │   ├── learning/
│   │   │   ├── LearningScreen.jsx
│   │   │   ├── ConceptualSpaceViz.jsx
│   │   │   └── BehavioralInsights.jsx
│   │   └── common/
│   │       ├── SessionIndicator.jsx
│   │       ├── Button.jsx
│   │       └── LoadingSpinner.jsx
│   ├── services/
│   │   ├── api.js              # Axios instance and API calls
│   │   ├── auth.js             # Auth helpers (JWT management)
│   │   └── analytics.js        # Client-side analytics tracking
│   ├── hooks/
│   │   ├── useSignals.js       # Custom hook for signal operations
│   │   ├── useProfile.js       # Profile data management
│   │   ├── useAnalytics.js     # Analytics data
│   │   └── useAuth.js          # Authentication state
│   ├── pages/
│   │   ├── Landing.jsx         # Landing/login page
│   │   ├── SignalInput.jsx     # Initial signal creation
│   │   ├── SignalSurface.jsx   # Main surface view
│   │   ├── ContributionView.jsx# Contribution screen
│   │   ├── ResponseView.jsx    # Response received screen
│   │   ├── LearningView.jsx    # System learning screen
│   │   └── ProfileDashboard.jsx# User analytics dashboard
│   ├── utils/
│   │   ├── formatting.js       # Date, text formatting
│   │   └── constants.js        # App constants
│   ├── App.jsx
│   ├── main.jsx
│   └── index.css
├── package.json
├── vite.config.js
├── tailwind.config.js
└── Dockerfile
```

### API Service Implementation
```javascript
// src/services/api.js

import axios from 'axios';

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000/api';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Add auth token to requests
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

// Handle auth errors
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      localStorage.removeItem('token');
      window.location.href = '/login';
    }
    return Promise.reject(error);
  }
);

// Auth APIs
export const authAPI = {
  login: (email, password) => 
    api.post('/auth/login', { email, password }),
  register: (email, password, name) => 
    api.post('/auth/register', { email, password, name }),
  getCurrentUser: () => 
    api.get('/auth/me'),
};

// Signal APIs
export const signalAPI = {
  createSignal: (signalText) => 
    api.post('/signals', { signal_text: signalText }),
  getSurface: (sessionNumber) => 
    api.get('/signals/surface', { params: { session_number: sessionNumber } }),
  getSignalDetails: (signalId) => 
    api.get(`/signals/${signalId}`),
};

// Interaction APIs
export const interactionAPI = {
  trackInteraction: (signalId, interactionType, dwellTime = null) => 
    api.post('/interactions', { 
      signal_id: signalId, 
      interaction_type: interactionType,
      dwell_time_seconds: dwellTime
    }),
  submitContribution: (signalId, contributionText) =>
    api.post('/contributions', { 
      signal_id: signalId, 
      contribution_text: contributionText 
    }),
  getContributions: (signalId) =>
    api.get(`/contributions/${signalId}`),
  submitResponse: (contributionId, responseText) =>
    api.post('/responses', { 
      contribution_id: contributionId, 
      response_text: responseText 
    }),
};

// Analytics APIs
export const analyticsAPI = {
  getProfile: () => 
    api.get('/profile'),
  getTrajectory: () => 
    api.get('/profile/trajectory'),
  getSessionHistory: () => 
    api.get('/analytics/sessions'),
  getEngagementMetrics: () => 
    api.get('/analytics/engagement'),
};

// System APIs (dev only)
export const systemAPI = {
  seedDatabase: () => 
    api.post('/system/seed'),
  healthCheck: () => 
    api.get('/system/health'),
};

export default api;
```

### Custom Hooks Example
```javascript
// src/hooks/useSignals.js

import { useState, useEffect } from 'react';
import { signalAPI } from '../services/api';

export function useSignals(sessionNumber) {
  const [signals, setSignals] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    async function fetchSignals() {
      try {
        setLoading(true);
        const response = await signalAPI.getSurface(sessionNumber);
        setSignals(response.data);
      } catch (err) {
        setError(err.message);
      } finally {
        setLoading(false);
      }
    }

    fetchSignals();
  }, [sessionNumber]);

  return { signals, loading, error };
}
```

---

## Docker Configuration

### docker-compose.yml
```yaml
version: '3.8'

services:
  backend:
    build: 
      context: ./backend
      dockerfile: Dockerfile
    container_name: intent_network_backend
    ports:
      - "8000:8000"
    environment:
      - DATABASE_URL=sqlite:///./data/intent_network.db
      - SECRET_KEY=${SECRET_KEY:-dev-secret-key-change-in-production}
      - ENVIRONMENT=development
      - JWT_EXPIRATION_HOURS=24
    volumes:
      - ./backend:/app
      - backend_data:/app/data
    command: uvicorn main:app --host 0.0.0.0 --port 8000 --reload
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8000/api/system/health"]
      interval: 30s
      timeout: 10s
      retries: 3

  frontend:
    build:
      context: ./frontend
      dockerfile: Dockerfile
    container_name: intent_network_frontend
    ports:
      - "3000:3000"
    environment:
      - VITE_API_URL=http://localhost:8000/api
    volumes:
      - ./frontend:/app
      - /app/node_modules
    command: npm run dev -- --host
    depends_on:
      - backend

volumes:
  backend_data:
```

### Backend Dockerfile
```dockerfile
FROM python:3.11-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    g++ \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements and install Python packages
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Download sentence-transformers model at build time
# This avoids downloading on every container start
RUN python -c "from sentence_transformers import SentenceTransformer; SentenceTransformer('all-MiniLM-L6-v2')"

# Copy application code
COPY . .

# Create data directory for SQLite
RUN mkdir -p /app/data

EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### Frontend Dockerfile
```dockerfile
FROM node:18-alpine

WORKDIR /app

# Copy package files
COPY package*.json ./

# Install dependencies
RUN npm install

# Copy application code
COPY . .

EXPOSE 3000

CMD ["npm", "run", "dev", "--", "--host", "0.0.0.0"]
```

---

## Environment Configuration

### .env.example
```bash
# Backend Configuration
SECRET_KEY=your-secret-key-here-change-in-production
DATABASE_URL=sqlite:///./data/intent_network.db
ENVIRONMENT=development
JWT_EXPIRATION_HOURS=24

# Frontend Configuration
VITE_API_URL=http://localhost:8000/api
```

---

## Requirements Files

### backend/requirements.txt
```
# Web Framework
fastapi==0.104.1
uvicorn[standard]==0.24.0

# Database
sqlalchemy==2.0.23
alembic==1.12.1

# Data Validation
pydantic==2.5.0
pydantic-settings==2.1.0

# Authentication
python-jose[cryptography]==3.3.0
passlib[bcrypt]==1.7.4
python-multipart==0.0.6

# Machine Learning / Embeddings
sentence-transformers==2.2.2
numpy==1.24.3
scikit-learn==1.3.2
torch==2.1.0

# Testing
pytest==7.4.3
pytest-asyncio==0.21.1
httpx==0.25.2
```

### frontend/package.json
```json
{
  "name": "intent-network-frontend",
  "version": "1.0.0",
  "type": "module",
  "scripts": {
    "dev": "vite",
    "build": "vite build",
    "preview": "vite preview",
    "test": "vitest"
  },
  "dependencies": {
    "react": "^18.2.0",
    "react-dom": "^18.2.0",
    "react-router-dom": "^6.20.0",
    "axios": "^1.6.2",
    "recharts": "^2.10.3",
    "lucide-react": "^0.294.0"
  },
  "devDependencies": {
    "@types/react": "^18.2.43",
    "@types/react-dom": "^18.2.17",
    "@vitejs/plugin-react": "^4.2.1",
    "autoprefixer": "^10.4.16",
    "postcss": "^8.4.32",
    "tailwindcss": "^3.3.6",
    "vite": "^5.0.8",
    "vitest": "^1.0.4",
    "@testing-library/react": "^14.1.2"
  }
}
```

---

## Implementation Roadmap

### Phase 1: Foundation (Week 1)
**Goal:** Core infrastructure and authentication

1. Set up project structure (backend + frontend)
2. Configure Docker environment
3. Create database models with SQLAlchemy
4. Implement authentication system (register, login, JWT)
5. Build basic API endpoints for users
6. Set up embedding service (download model, test encoding)
7. Create frontend routing and auth flow

**Deliverables:**
- User can register and login
- JWT tokens issued and validated
- Embedding service operational
- Docker containers running

### Phase 2: Signal System (Week 2)
**Goal:** Signal creation, storage, and basic surface

1. Implement signal creation endpoint
2. Add momentum detection service
3. Build signal storage with embeddings
4. Create cold-start surface generation (Session 1)
5. Implement interaction tracking
6. Build frontend signal input UI
7. Create signal card components
8. Display 10-signal surface

**Deliverables:**
- User can create signal with detected momentum
- Surface shows 10 signals (60/30/10 distribution)
- Signals stored with embeddings
- Basic interaction tracking working

### Phase 3: Behavioral Learning (Week 3)
**Goal:** Multi-session progression and adaptation

1. Implement user profile behavioral tracking
2. Build calibrated surface generation (Session 2)
3. Create trajectory-aware matching (Session 3)
4. Add contribution system (UI + backend)
5. Implement response mechanism
6. Build learning visualization screens
7. Create conceptual space positioning chart
8. Add trajectory clarity calculations

**Deliverables:**
- Surface adapts across 3 sessions
- User can contribute to signals
- Learning screen shows behavioral insights
- Trajectory clarity increases (32% → 71% → 94%)
- Conceptual space visualization functional

### Phase 4: Analytics & Polish (Week 4)
**Goal:** Complete analytics and refined UX

1. Build comprehensive analytics tracking
2. Create engagement metrics dashboard
3. Implement session history views
4. Add conversation tracking
5. Polish UI based on demo screenshots
6. Add loading states and error handling
7. Implement dwell time tracking
8. Create profile dashboard

**Deliverables:**
- Analytics dashboard with all metrics
- Session history visible
- Smooth UX matching demo quality
- Error handling throughout app

### Phase 5: Testing & Deployment (Week 5)
**Goal:** Production-ready deployment

1. Write backend tests (pytest)
2. Write frontend tests (React Testing Library)
3. Create production Docker configs
4. Set up environment-based configuration
5. Implement database migration scripts
6. Add logging and monitoring
7. Write deployment documentation
8. Seed database with demo data
9. Conduct end-to-end testing
10. Prepare for cloud deployment (optional)

**Deliverables:**
- All tests passing
- Production Docker configuration
- Deployment documentation
- Seeded demo data
- Ready for cloud deployment

---

## Key Implementation Notes

### Critical: Embedding Storage & Retrieval

**Storage:**
```python
# Convert numpy array to bytes for database storage
embedding_bytes = embedding.tobytes()

# Store in database
signal.embedding = embedding_bytes
```

**Retrieval:**
```python
# Convert bytes back to numpy array
embedding = np.frombuffer(signal.embedding, dtype=np.float32)

# Reshape if needed (not necessary for 1D arrays)
embedding = embedding.reshape(384)
```

**Important:** Always use `float32` dtype for consistency and memory efficiency.

### Critical: 60/30/10 Distribution

From concept doc: "Bounded Surface (not infinite feed) shows:
- 60%: High-alignment signals (6 signals)
- 30%: Adjacent-possible (3 signals)
- 10%: True randomness (1 signal)

Surface refreshes based on user state, not time. 10-15 signals total. Clear endpoint."

**Implementation:**
```python
high_alignment = scored_signals[:6]
adjacent = scored_signals[6:9]
random_signals = random.sample(scored_signals[9:], 1)

total = high_alignment + adjacent + random_signals  # Always 10 signals
```

### Critical: Momentum Detection

Use linguistic patterns to detect phase from signal text. Default to "exploring" when ambiguous.

**Don't force progression:** Per concept doc, users like the philosopher should stay in "exploring" if that's their intent. System should detect and support this.

### Critical: Trajectory Clarity Progression

Match the demo: 32% → 71% → 94%

**Session 1:** Low clarity (32%) - only semantic similarity available
**Session 2:** Moderate clarity (71%) - one behavioral data point
**Session 3+:** High clarity (94%) - clear trajectory established

Calculate based on:
- Consistency of momentum preferences
- Consistency of domain engagement
- Response patterns

### Critical: Surface Generation

**Do not cache surfaces.** Generate fresh on every request based on:
- Current user profile embedding
- All active signals
- User interaction history
- Session number

**Filter out:**
- User's own signals
- Expired signals
- Inactive signals

### Critical: Behavioral Tracking

Track every interaction:
- `view` - Signal appeared on surface
- `dwell` - User spent time viewing (>5 seconds)
- `contribute` - User contributed
- `ignore` - Signal viewed but not engaged

Update `user_profiles` table after each session with:
- Momentum preferences (which phases they engage with)
- Position embedding (centroid of engaged signals)
- Trajectory clarity (confidence score)

### Critical: Demo Data Seeding

Create seed data matching both demo paths:
1. **Professor path** - Signals about synthesis, data infrastructure, validation
2. **Philosopher path** - Signals about 15th century art, persecution, philosophy

Include:
- 50+ diverse signals across domains
- 2-3 demo users
- Interaction history for demo users
- Realistic momentum distribution

---

## Testing Strategy

### Backend Testing

```python
# tests/test_embedding_service.py
def test_encode_signal():
    service = EmbeddingService()
    embedding = service.encode_signal("Testing signal encoding")
    assert embedding.shape == (384,)
    assert embedding.dtype == np.float32

def test_calculate_similarity():
    service = EmbeddingService()
    emb1 = service.encode_signal("Machine learning in healthcare")
    emb2 = service.encode_signal("AI applications in medicine")
    similarity = service.calculate_similarity(emb1, emb2)
    assert 0.5 < similarity < 1.0  # Should be similar

# tests/test_momentum_detection.py
def test_detect_exploring_phase():
    detector = MomentumDetector()
    text = "Exploring new approaches to data visualization"
    assert detector.detect_phase(text) == "exploring"

def test_detect_stuck_phase():
    detector = MomentumDetector()
    text = "Stuck on integrating these two systems"
    assert detector.detect_phase(text) == "stuck"

# tests/test_surface_generation.py
def test_cold_start_distribution():
    # Verify 60/30/10 distribution
    surface = generator.generate_surface(user_id=1, session_number=1, db=db)
    
    high = [s for s in surface if s['match_type'] == 'keyword']
    adjacent = [s for s in surface if s['match_type'] == 'adjacent']
    random_sigs = [s for s in surface if s['match_type'] == 'random']
    
    assert len(high) == 6
    assert len(adjacent) == 3
    assert len(random_sigs) == 1

# tests/test_api.py
def test_create_signal():
    response = client.post('/api/signals', 
        json={'signal_text': 'Test signal'},
        headers={'Authorization': f'Bearer {token}'}
    )
    assert response.status_code == 200
    data = response.json()
    assert 'id' in data
    assert data['momentum_phase'] in ['exploring', 'stuck', 'launching', 'finishing']
```

### Frontend Testing

```javascript
// __tests__/SignalCard.test.jsx
import { render, screen, fireEvent } from '@testing-library/react';
import SignalCard from '../components/signals/SignalCard';

test('renders signal correctly', () => {
  const signal = {
    text: 'Test signal text',
    contributor: 'Test User',
    alignment: 85,
    match_type: 'behavioral'
  };
  
  render(<SignalCard signal={signal} />);
  
  expect(screen.getByText('Test signal text')).toBeInTheDocument();
  expect(screen.getByText('Test User')).toBeInTheDocument();
  expect(screen.getByText('85% alignment')).toBeInTheDocument();
});

test('shows demo path indicator', () => {
  const signal = { text: 'Test', alignment: 90, match_type: 'keyword' };
  render(<SignalCard signal={signal} isRecommended={true} />);
  
  expect(screen.getByText('DEMO PATH')).toBeInTheDocument();
});
```

---

## Running the Application

### Development (Local)

**Backend:**
```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt

# Run migrations
alembic upgrade head

# Start server
uvicorn main:app --reload --port 8000
```

**Frontend:**
```bash
cd frontend
npm install
npm run dev
```

Access:
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API Documentation: http://localhost:8000/docs

### Docker (Recommended)

```bash
# Create .env file
cp .env.example .env

# Edit .env with your settings
nano .env

# Build and start all services
docker-compose up --build

# Run in background
docker-compose up -d

# View logs
docker-compose logs -f

# Stop services
docker-compose down
```

Access same URLs as above.

### First Run Setup

```bash
# Seed database with demo data
curl -X POST http://localhost:8000/api/system/seed

# Create first user (or use seeded demo users)
curl -X POST http://localhost:8000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","password":"test123","name":"Test User"}'
```

---

## Success Criteria

Before considering MVP complete, verify:

✅ **Authentication**
- User can register with email/password
- User can login and receive JWT token
- Protected routes reject unauthenticated requests

✅ **Signal System**
- User can create signal (stored with embedding)
- Momentum phase detected automatically
- Signal surface shows exactly 10 signals
- Surface has correct 60/30/10 distribution

✅ **Multi-Session Journey**
- Session 1 shows keyword-based matches (weaker)
- Session 2 shows behavioral calibration (stronger)
- Session 3 shows trajectory-aware matches (strongest)
- Surfaces adapt based on user behavior

✅ **Interactions**
- View interactions tracked
- Dwell time recorded
- Contributions can be submitted
- Responses can be sent to contributions

✅ **Learning Visualization**
- Learning screens show observed behavior
- Learning screens show inferred trajectory
- Conceptual space chart displays position progression
- Trajectory clarity bar shows 32% → 71% → 94%

✅ **Analytics**
- Session history visible
- Engagement metrics calculated
- Active conversations counted
- All metrics accessible via API and dashboard

✅ **Demo Paths**
- Professor path works (problem-solving progression)
- Philosopher path works (persistent exploration)
- Yellow "DEMO PATH" indicators guide users
- Both paths demonstrate value in 3 sessions

✅ **Technical**
- All backend tests pass
- All frontend tests pass
- Docker deployment works with one command
- Embeddings generate correctly (384 dimensions)
- Database migrations work
- No console errors in browser

---

## Next Steps After MVP

### Near-term Enhancements
1. **Real-time notifications** (WebSockets for responses)
2. **Conversation threading** (full message history)
3. **Signal expiration logic** (time-bound signals)
4. **Advanced analytics** (time-to-first-connection, conversion rates)
5. **Admin dashboard** (system monitoring, user management)

### Medium-term Features
1. **PostgreSQL migration** (for production scale)
2. **Rate limiting** (prevent abuse)
3. **Email notifications** (response alerts)
4. **Search functionality** (find past signals/conversations)
5. **Profile customization** (user preferences)

### Long-term Enhancements
1. **Mobile applications** (iOS/Android)
2. **Advanced matching algorithms** (collaborative filtering)
3. **A/B testing framework** (optimize 60/30/10 ratios)
4. **Multi-language support** (i18n)
5. **Integration APIs** (for third-party platforms)

### Infrastructure
1. **CI/CD pipeline** (automated testing and deployment)
2. **Cloud deployment** (AWS/GCP/Azure with autoscaling)
3. **Monitoring and logging** (Prometheus, Grafana, Sentry)
4. **Backup and recovery** (automated database backups)
5. **CDN for static assets** (improve global performance)

---

## Estimated Timeline

**Solo Developer:** 4-5 weeks (full-time)
**Small Team (2-3 devs):** 2-3 weeks

### Week-by-Week Breakdown

**Week 1:** Foundation + Basic Signal System
- Days 1-2: Project setup, Docker, database
- Days 3-4: Authentication, embedding service
- Days 5-7: Signal creation, basic surface

**Week 2:** Multi-Session Logic + Interactions
- Days 1-3: Behavioral tracking, calibrated surfaces
- Days 4-5: Contribution system
- Days 6-7: Response mechanism, learning screens

**Week 3:** Analytics + UI Polish
- Days 1-3: Analytics dashboard, metrics
- Days 4-5: UI refinement, match demo design
- Days 6-7: Testing, bug fixes

**Week 4:** Testing + Documentation + Deployment
- Days 1-2: Comprehensive testing
- Days 3-4: Production configuration
- Days 5-7: Documentation, final polish, deployment

---

## Critical Reminders

1. **Reference the concept document frequently** - The philosophy matters as much as the code
2. **Match the demo visually** - Use screenshots as design reference
3. **Don't force phase progression** - Support persistent exploration (philosopher path)
4. **60/30/10 is sacred** - Always maintain this distribution
5. **Trajectory clarity must progress** - 32% → 71% → 94% across sessions
6. **No infinite scrolling** - Bounded surface with clear endpoint
7. **Embeddings are expensive** - Download model once, cache in Docker
8. **Test with real signal text** - Generic test data won't reveal edge cases
9. **Analytics are not shown to users** - Internal metrics only
10. **The system learns through patience** - Cold start weakness is acceptable

---

## Support & Resources

### Documentation
- FastAPI: https://fastapi.tiangolo.com
- SQLAlchemy: https://docs.sqlalchemy.org
- Sentence-Transformers: https://www.sbert.net
- React: https://react.dev
- TailwindCSS: https://tailwindcss.com

### Key Concepts
- Cosine Similarity: https://en.wikipedia.org/wiki/Cosine_similarity
- Semantic Search: https://www.sbert.net/examples/applications/semantic-search/README.html
- JWT Authentication: https://jwt.io/introduction

### Troubleshooting
- Embedding model not downloading: Check internet connection, may need to manually download
- SQLite locking issues: Ensure only one write at a time, consider WAL mode
- Frontend CORS errors: Verify VITE_API_URL matches backend URL
- Slow embedding generation: First run is slow (model loading), subsequent runs fast

---

## Final Notes

This specification provides everything needed for a production-ready MVP. The system is designed to be:

- **Philosophically aligned** with the concept document
- **Visually consistent** with the demo screenshots
- **Technically robust** with proper architecture
- **Locally developable** with Docker
- **Production deployable** with minimal changes

Follow the implementation roadmap, reference the concept document frequently, and maintain the core principles. The goal is not just to build a networking platform, but to create a **fundamentally different** way for people to discover meaningful collaborations through behavioral trajectory rather than static profiles.

Good luck! 🚀