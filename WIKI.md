# Kraken (Intent Network) - Wiki

> **📚 Documentation Navigation**
> - **[QUICK_START.md](QUICK_START.md)** - Get running in 5 minutes
> - **[ARCHITECTURE.md](ARCHITECTURE.md)** - Detailed architecture diagrams and data flows
> - **[API_EXAMPLES.md](API_EXAMPLES.md)** - Complete API examples (curl, JavaScript, Python)
> - **[README.md](README.md)** - Basic setup and overview

---

## 📖 Table of Contents

1. [Overview](#overview)
2. [Core Concepts](#core-concepts)
3. [Architecture](#architecture)
4. [Features](#features)
5. [Technology Stack](#technology-stack)
6. [Database Schema](#database-schema)
7. [API Reference](#api-reference)
8. [Frontend Structure](#frontend-structure)
9. [Key Algorithms](#key-algorithms)
10. [Setup & Deployment](#setup--deployment)
11. [Usage Guide](#usage-guide)
12. [Development](#development)
13. [Testing](#testing)
14. [Troubleshooting](#troubleshooting)

---

## Overview

**Kraken** (also known as **Intent Network**) is a production-grade, signal-based networking application that facilitates connections based on behavioral learning and momentum alignment rather than traditional profile-based matching.

### What Makes Kraken Different?

- **No Endless Feeds**: Bounded surface of 10-15 signals per session, not infinite scrolling
- **Signal-Based Positioning**: Users are positioned in conceptual space based on their signals, not static profiles
- **Behavioral Learning**: The system learns through user interactions, not declarations
- **Momentum Matching**: Connects people based on their current trajectory and phase (exploring, stuck, launching, finishing)
- **60/30/10 Distribution**: 60% high-alignment matches, 30% adjacent-possible, 10% serendipity
- **Trajectory Clarity**: System confidence increases over sessions (32% → 71% → 94%)

### Key Principles

1. **Bias toward action and concrete collaboration**
2. **Organic connections based on current momentum**
3. **No popularity contests or viral mechanics**
4. **Support for both problem-solvers AND persistent explorers**
5. **System learns through behavior, not declaration**

---

## Core Concepts

### Signals

**Signals** are the fundamental unit of expression in Kraken. Unlike traditional posts or profiles, signals represent:

- Current momentum and trajectory
- Active interests or challenges
- Concrete problems or explorations
- Time-bound intentions

Each signal contains:
- Text content
- Semantic embedding (384-dimensional vector)
- Momentum phase (exploring, stuck, launching, finishing)
- Domain/topic classification
- Expiration timestamp

### Momentum Phases

The system recognizes four momentum phases:

1. **Exploring**: Researching, investigating, learning about new topics
2. **Stuck**: Struggling with a problem, needing help or feedback
3. **Launching**: Starting a new project, going live with something
4. **Finishing**: Completing work, polishing, wrapping up

### Conceptual Space

Users and signals are positioned in a 384-dimensional semantic space using sentence embeddings. This allows:

- Semantic similarity matching
- Trajectory tracking over time
- Movement from vague to precise positioning
- Behavioral clustering

### The 60/30/10 Distribution

Every signal surface contains:

- **60% High-Alignment**: Signals closely matching user's trajectory
- **30% Adjacent-Possible**: Related but slightly different domains
- **10% Serendipity**: Random signals for discovery

### Session Progression

The system evolves through three stages:

**Session 1 - Cold Start**
- Keyword/semantic similarity only
- Weak matches expected (this is acceptable)
- Trajectory clarity: ~32%

**Session 2 - Calibration**
- Incorporates behavioral patterns from Session 1
- Momentum preference detection
- Trajectory clarity: ~71%

**Session 3+ - Trajectory Lock**
- High-confidence trajectory matching
- Persistent explorer detection
- Trajectory clarity: ~94%

---

## Architecture

### System Overview

```
┌─────────────────┐
│   Frontend      │
│   (React)       │
└────────┬────────┘
         │ HTTP/REST
         ▼
┌─────────────────┐
│   FastAPI       │
│   Backend       │
└────────┬────────┘
         │
    ┌────┴────┬──────────────┐
    ▼         ▼              ▼
┌────────┐ ┌──────────┐ ┌──────────┐
│SQLite/ │ │Sentence  │ │Analytics │
│Postgres│ │Transform.│ │Service   │
└────────┘ └──────────┘ └──────────┘
```

### Backend Architecture

```
backend/
├── main.py                 # FastAPI app entry point
├── database.py             # Database connection & session
├── models/                 # SQLAlchemy ORM models
│   ├── user.py
│   ├── signal.py
│   ├── interaction.py
│   └── analytics.py
├── routers/                # API endpoints
│   ├── auth.py
│   ├── signals.py
│   ├── interactions.py
│   ├── contributions.py
│   ├── learning.py
│   └── analytics.py
└── services/               # Business logic
    ├── embedding_service.py
    ├── momentum_service.py
    ├── surface_service.py
    ├── profile_service.py
    └── analytics_service.py
```

### Frontend Architecture

```
frontend/src/
├── App.jsx                 # Main app component
├── main.jsx                # Entry point
├── context/
│   └── AuthContext.jsx     # Authentication state
├── pages/
│   ├── LoginPage.jsx       # Login/user selection
│   ├── HomePage.jsx        # Signal surface view
│   ├── AnalyticsPage.jsx   # User analytics
│   └── HistoryPage.jsx     # Interaction history
├── components/
│   ├── SignalCard.jsx      # Individual signal display
│   ├── Navigation.jsx      # Top navigation
│   └── ...
└── services/
    └── api.js              # API client
```

---

## Features

### 🎯 Core Features

1. **Signal Creation & Management**
   - Create signals with automatic embedding generation
   - Momentum phase detection
   - Signal expiration and deactivation

2. **Personalized Signal Surface**
   - Session-aware surface generation
   - 60/30/10 distribution
   - Progressive learning (cold start → trajectory lock)

3. **Interaction Tracking**
   - View tracking
   - Dwell time measurement
   - Contribution recording
   - Response handling

4. **Behavioral Learning**
   - Momentum preference detection
   - Topic clustering
   - Trajectory clarity calculation
   - Persistent explorer detection

5. **Analytics & Insights**
   - Session history
   - Trajectory progression
   - Engagement metrics
   - Active conversations tracking

### 🔐 Authentication

- JWT-based authentication
- Dev mode user switching (Alice, Bob, Charlie, David)
- Session management

### 📊 Analytics

- **User Metrics**
  - Total sessions
  - Total contributions
  - Response rate
  - Trajectory clarity progression

- **System Metrics**
  - Active users
  - Signal distribution
  - Match quality
  - Engagement patterns

---

## Technology Stack

### Backend

| Technology | Purpose | Version |
|------------|---------|---------|
| **FastAPI** | Web framework | Latest |
| **Python** | Runtime | 3.11+ |
| **SQLAlchemy** | ORM | Latest |
| **SQLite/PostgreSQL** | Database | - |
| **Sentence-Transformers** | Embeddings | Latest |
| **numpy** | Vector operations | Latest |
| **scikit-learn** | ML utilities | Latest |
| **python-jose** | JWT auth | Latest |
| **passlib** | Password hashing | Latest |

**Embedding Model**: `all-MiniLM-L6-v2` (384 dimensions, CPU-friendly)

### Frontend

| Technology | Purpose | Version |
|------------|---------|---------|
| **React** | UI framework | 18 |
| **Vite** | Build tool | Latest |
| **TailwindCSS** | Styling | Latest |
| **React Router** | Navigation | Latest |
| **Axios** | HTTP client | Latest |
| **Lucide React** | Icons | Latest |

### DevOps

- **Docker** + **docker-compose**: Containerization
- **pytest**: Backend testing
- **Vitest**: Frontend testing

---

## Database Schema

### Core Tables

#### Users
```sql
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    email VARCHAR(255) UNIQUE NOT NULL,
    hashed_password VARCHAR(255) NOT NULL,
    name VARCHAR(255),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    last_active TIMESTAMP,
    profile_data JSON
);
```

#### Signals
```sql
CREATE TABLE signals (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    signal_text TEXT NOT NULL,
    embedding BLOB NOT NULL,           -- 384-dimensional vector
    momentum_phase VARCHAR(50),        -- exploring, stuck, launching, finishing
    domain VARCHAR(255),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    expires_at TIMESTAMP,
    is_active BOOLEAN DEFAULT TRUE,
    FOREIGN KEY (user_id) REFERENCES users(id)
);
```

#### Interactions
```sql
CREATE TABLE interactions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    signal_id INTEGER NOT NULL,
    interaction_type VARCHAR(50),      -- view, dwell, contribute, ignore
    dwell_time_seconds INTEGER,
    contribution_text TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id),
    FOREIGN KEY (signal_id) REFERENCES signals(id)
);
```

#### User Profiles
```sql
CREATE TABLE user_profiles (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER UNIQUE NOT NULL,
    preferred_momentum_phases JSON,
    topic_clusters JSON,
    contribution_style VARCHAR(100),
    response_rate FLOAT,
    trajectory_clarity FLOAT,          -- 0-1 confidence score
    position_embedding BLOB,           -- Current position in conceptual space
    session_count INTEGER DEFAULT 0,
    last_updated TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id)
);
```

#### Sessions
```sql
CREATE TABLE sessions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    session_number INTEGER,
    started_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    ended_at TIMESTAMP,
    signals_viewed INTEGER DEFAULT 0,
    contributions_made INTEGER DEFAULT 0,
    responses_received INTEGER DEFAULT 0,
    FOREIGN KEY (user_id) REFERENCES users(id)
);
```

### Supporting Tables

- **contributions**: User contributions to signals
- **responses**: Responses to contributions
- **conversations**: Direct conversations between users
- **analytics_events**: Detailed event tracking

---

## API Reference

### Authentication Endpoints

#### POST `/api/auth/register`
Register a new user account.

**Request Body:**
```json
{
  "email": "user@example.com",
  "password": "securepassword",
  "name": "John Doe"
}
```

**Response:**
```json
{
  "id": 1,
  "email": "user@example.com",
  "name": "John Doe",
  "created_at": "2025-11-22T18:00:00Z"
}
```

#### POST `/api/auth/login`
Login and receive JWT token.

**Request Body:**
```json
{
  "email": "user@example.com",
  "password": "securepassword"
}
```

**Response:**
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIs...",
  "token_type": "bearer",
  "user": {
    "id": 1,
    "email": "user@example.com",
    "name": "John Doe"
  }
}
```

#### GET `/api/auth/me`
Get current user information.

**Headers:** `Authorization: Bearer <token>`

**Response:**
```json
{
  "id": 1,
  "email": "user@example.com",
  "name": "John Doe",
  "created_at": "2025-11-22T18:00:00Z"
}
```

### Signal Endpoints

#### POST `/api/signals`
Create a new signal.

**Headers:** `Authorization: Bearer <token>`

**Request Body:**
```json
{
  "signal_text": "Exploring machine learning applications in healthcare",
  "expires_at": "2025-12-22T18:00:00Z"
}
```

**Response:**
```json
{
  "id": 42,
  "user_id": 1,
  "signal_text": "Exploring machine learning applications in healthcare",
  "momentum_phase": "exploring",
  "domain": "machine learning, healthcare",
  "created_at": "2025-11-22T18:00:00Z",
  "is_active": true
}
```

#### GET `/api/signals/surface`
Get personalized signal surface (60/30/10 distribution).

**Headers:** `Authorization: Bearer <token>`

**Query Parameters:**
- `session_number` (optional): Session number for progressive learning

**Response:**
```json
{
  "signals": [
    {
      "id": 42,
      "author_id": 2,
      "author_name": "Alice",
      "signal_text": "Building a recommendation system...",
      "momentum_phase": "stuck",
      "alignment": 87,
      "match_type": "trajectory",
      "created_at": "2025-11-22T17:00:00Z"
    },
    // ... more signals
  ],
  "total_count": 10,
  "distribution": {
    "high_alignment": 6,
    "adjacent": 3,
    "serendipity": 1
  }
}
```

#### GET `/api/signals/{id}`
Get specific signal details with contributions.

**Headers:** `Authorization: Bearer <token>`

**Response:**
```json
{
  "id": 42,
  "author_id": 2,
  "author_name": "Alice",
  "signal_text": "Building a recommendation system...",
  "momentum_phase": "stuck",
  "domain": "machine learning",
  "created_at": "2025-11-22T17:00:00Z",
  "contributions": [
    {
      "id": 10,
      "contributor_id": 1,
      "contributor_name": "John",
      "contribution_text": "Have you considered collaborative filtering?",
      "created_at": "2025-11-22T17:30:00Z"
    }
  ]
}
```

### Interaction Endpoints

#### POST `/api/interactions`
Record an interaction with a signal.

**Headers:** `Authorization: Bearer <token>`

**Request Body:**
```json
{
  "signal_id": 42,
  "interaction_type": "view",
  "dwell_time_seconds": 45
}
```

**Response:**
```json
{
  "id": 100,
  "user_id": 1,
  "signal_id": 42,
  "interaction_type": "view",
  "dwell_time_seconds": 45,
  "created_at": "2025-11-22T18:00:00Z"
}
```

#### POST `/api/contributions`
Submit a contribution to a signal.

**Headers:** `Authorization: Bearer <token>`

**Request Body:**
```json
{
  "signal_id": 42,
  "contribution_text": "I've worked on similar problems. Happy to share my approach."
}
```

**Response:**
```json
{
  "id": 10,
  "signal_id": 42,
  "contributor_id": 1,
  "contribution_text": "I've worked on similar problems...",
  "created_at": "2025-11-22T18:00:00Z"
}
```

### Analytics Endpoints

#### GET `/api/analytics/sessions`
Get user's session history.

**Headers:** `Authorization: Bearer <token>`

**Response:**
```json
{
  "sessions": [
    {
      "session_number": 1,
      "started_at": "2025-11-20T10:00:00Z",
      "signals_viewed": 12,
      "contributions_made": 3,
      "trajectory_clarity": 32
    },
    {
      "session_number": 2,
      "started_at": "2025-11-21T14:00:00Z",
      "signals_viewed": 15,
      "contributions_made": 5,
      "trajectory_clarity": 71
    }
  ]
}
```

#### GET `/api/analytics/engagement`
Get engagement metrics.

**Headers:** `Authorization: Bearer <token>`

**Response:**
```json
{
  "total_sessions": 3,
  "total_contributions": 12,
  "total_responses": 8,
  "response_rate": 0.67,
  "trajectory_clarity": 94,
  "active_conversations": 4,
  "trajectory_progression": [32, 71, 94]
}
```

### System Endpoints

#### GET `/api/system/health`
Health check endpoint.

**Response:**
```json
{
  "status": "healthy",
  "database": "connected",
  "environment": "development"
}
```

---

## Frontend Structure

### Pages

#### LoginPage
- User authentication
- Dev mode user switcher (Alice, Bob, Charlie, David)
- Automatic JWT token management

#### HomePage
- Main signal surface display
- 60/30/10 distribution visualization
- Signal cards with alignment scores
- Match type indicators (trajectory, behavioral, keyword, random)
- Contribution interface

#### AnalyticsPage
- User metrics dashboard
- Trajectory clarity progression chart
- Session history
- Engagement statistics

#### HistoryPage
- Interaction history
- Contribution tracking
- Response notifications
- Conversation threads

### Components

#### SignalCard
Displays individual signals with:
- Author information
- Signal text
- Momentum phase badge
- Alignment score
- Match type indicator
- Contribution count
- Interaction buttons

#### Navigation
Top navigation bar with:
- User profile display
- Page links (Home, Analytics, History)
- User switcher (dev mode)
- Logout button

---

## Key Algorithms

### Embedding Generation

Uses `sentence-transformers` library with `all-MiniLM-L6-v2` model:

```python
from sentence_transformers import SentenceTransformer

model = SentenceTransformer('all-MiniLM-L6-v2')
embedding = model.encode(signal_text, convert_to_numpy=True)
# Returns: 384-dimensional float32 array
```

### Momentum Phase Detection

Pattern-based detection using linguistic markers:

```python
PHASE_PATTERNS = {
    'exploring': ['exploring', 'researching', 'looking into', 'curious about'],
    'stuck': ['stuck', 'struggling', 'need help', 'hitting a wall'],
    'launching': ['launching', 'starting', 'going live', 'ready to'],
    'finishing': ['finishing', 'almost done', 'wrapping up', 'final stages']
}
```

### Surface Generation Algorithm

**Session 1 - Cold Start:**
1. Calculate cosine similarity between user position and all signals
2. Sort by similarity
3. Select top 6 (60%), next 3 (30%), random 1 (10%)

**Session 2 - Calibration:**
1. Analyze Session 1 interactions
2. Detect momentum preference
3. Apply 1.3x boost to matching momentum signals
4. Generate 60/30/10 distribution

**Session 3+ - Trajectory Lock:**
1. Detect persistent exploration pattern
2. Calculate trajectory-aware scores
3. Consider momentum history, topic clusters, contribution style
4. Generate optimized 60/30/10 distribution

### Trajectory Clarity Calculation

```python
trajectory_clarity = min(
    (session_count * 0.3) + (interaction_count * 0.05),
    1.0
)
# Typical progression: 0.32 → 0.71 → 0.94
```

### Persistent Explorer Detection

```python
def detect_persistent_exploration(momentum_history):
    exploring_ratio = momentum_history.count('exploring') / len(momentum_history)
    return exploring_ratio > 0.7  # 70% threshold
```

---

## Setup & Deployment

### Prerequisites

- Python 3.11+
- Node.js 18+
- Docker (optional)

### Local Development Setup

#### 1. Clone Repository
```bash
git clone <repository-url>
cd Kraken_linkedinaday
```

#### 2. Backend Setup

```bash
# Create virtual environment
python -m venv .venv

# Activate virtual environment
# Windows:
.venv\Scripts\activate
# Linux/Mac:
source .venv/bin/activate

# Install dependencies
cd backend
pip install -r requirements.txt

# Run migrations (automatic on startup)
# Start server
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Backend will be available at: `http://localhost:8000`
API docs at: `http://localhost:8000/docs`

#### 3. Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

Frontend will be available at: `http://localhost:5173`

#### 4. Seed Demo Data

```bash
# From project root
python seed_data.py
```

This creates demo users:
- Alice (alice@test.com)
- Bob (bob@test.com)
- Charlie (charlie@test.com)
- David (david@test.com)

All with password: `password`

### Docker Deployment

#### Development
```bash
docker-compose up
```

#### Production
```bash
docker-compose -f docker-compose.prod.yml up -d
```

### Environment Variables

Create `.env` file:

```env
# Database
DATABASE_URL=sqlite:///./kraken.db
# For production: postgresql://user:pass@host:5432/kraken

# JWT
SECRET_KEY=your-secret-key-here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# Environment
ENVIRONMENT=development
```

---

## Usage Guide

### For End Users

#### 1. Login
- Navigate to `http://localhost:5173/login`
- In dev mode, select a user (Alice, Bob, Charlie, or David)
- Click "Switch User"

#### 2. View Signal Surface
- Home page displays personalized signal surface
- Signals are color-coded by match type:
  - **Trajectory** (purple): High-confidence matches
  - **Behavioral** (blue): Based on your interaction patterns
  - **Keyword** (green): Semantic similarity
  - **Random** (gray): Serendipity picks

#### 3. Interact with Signals
- Click on a signal to view details
- View time is automatically tracked
- Add contributions to signals you find interesting
- Check alignment scores (0-100%)

#### 4. Create Your Own Signal
- Click "Create Signal" button
- Enter your signal text
- System automatically detects momentum phase
- Signal appears in others' surfaces

#### 5. Track Progress
- **Analytics Page**: View trajectory clarity progression
- **History Page**: See all your interactions and contributions
- Watch your trajectory clarity increase over sessions

### For Developers

#### Running Tests

**Backend:**
```bash
cd backend
pytest
```

**Frontend:**
```bash
cd frontend
npm test
```

#### API Documentation

FastAPI auto-generates interactive API docs:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

#### Database Inspection

```bash
# SQLite
sqlite3 kraken.db
.tables
.schema signals
SELECT * FROM users;
```

#### Debugging

Enable debug logging:
```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

---

## Development

### Adding New Features

#### 1. Add New Endpoint

**Backend:**
```python
# backend/routers/my_feature.py
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from backend.database import get_db

router = APIRouter(prefix="/api/my-feature", tags=["my-feature"])

@router.get("/")
async def get_data(db: Session = Depends(get_db)):
    return {"message": "Hello"}
```

**Register in main.py:**
```python
from backend.routers import my_feature
app.include_router(my_feature.router)
```

#### 2. Add New Model

**Backend:**
```python
# backend/models/my_model.py
from sqlalchemy import Column, Integer, String
from backend.database import Base

class MyModel(Base):
    __tablename__ = "my_table"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
```

#### 3. Add New Frontend Page

**Frontend:**
```jsx
// frontend/src/pages/MyPage.jsx
import React from 'react';

function MyPage() {
    return (
        <div className="min-h-screen bg-gray-950 text-white">
            <h1>My Page</h1>
        </div>
    );
}

export default MyPage;
```

**Register in App.jsx:**
```jsx
import MyPage from './pages/MyPage';

<Route path="/my-page" element={
    <ProtectedRoute>
        <MyPage />
    </ProtectedRoute>
} />
```

### Code Style

**Python:**
- Follow PEP 8
- Use type hints
- Document functions with docstrings

**JavaScript:**
- Use ES6+ features
- Functional components with hooks
- PropTypes or TypeScript for type safety

---

## Testing

### Backend Tests

Located in `backend/tests/`:

```python
# test_signals.py
def test_create_signal(client, auth_headers):
    response = client.post(
        "/api/signals",
        json={"signal_text": "Test signal"},
        headers=auth_headers
    )
    assert response.status_code == 200
    assert "momentum_phase" in response.json()
```

Run with:
```bash
pytest -v
pytest --cov=backend tests/
```

### Frontend Tests

Located in `frontend/src/`:

```jsx
// SignalCard.test.jsx
import { render, screen } from '@testing-library/react';
import SignalCard from './SignalCard';

test('renders signal text', () => {
    render(<SignalCard signal={{signal_text: "Test"}} />);
    expect(screen.getByText("Test")).toBeInTheDocument();
});
```

Run with:
```bash
npm test
npm run test:coverage
```

### Integration Tests

Test full user flows:
1. Login
2. View surface
3. Interact with signal
4. Create signal
5. Check analytics

---

## Troubleshooting

### Common Issues

#### Backend won't start

**Error:** `ModuleNotFoundError: No module named 'sentence_transformers'`

**Solution:**
```bash
pip install sentence-transformers
```

**Error:** `Database connection failed`

**Solution:**
Check `DATABASE_URL` in environment variables. For SQLite, ensure directory exists.

#### Frontend won't start

**Error:** `Cannot find module 'react'`

**Solution:**
```bash
cd frontend
rm -rf node_modules package-lock.json
npm install
```

#### Signals not appearing

**Issue:** Empty signal surface

**Solution:**
1. Check if signals exist: `SELECT * FROM signals WHERE is_active = 1;`
2. Run seed script: `python seed_data.py`
3. Check user profile exists: `SELECT * FROM user_profiles WHERE user_id = 1;`

#### Embeddings not working

**Issue:** `Model not found` error

**Solution:**
The model downloads automatically on first run. Ensure internet connection and sufficient disk space (~100MB).

#### CORS errors

**Issue:** Frontend can't connect to backend

**Solution:**
Check CORS configuration in `backend/main.py`:
```python
origins = [
    "http://localhost:3000",
    "http://localhost:5173",  # Vite default
]
```

### Performance Issues

#### Slow embedding generation

**Solution:**
- Embeddings are cached in database
- Only generated once per signal
- Use GPU if available (install `torch` with CUDA)

#### Slow surface generation

**Solution:**
- Add database indexes (already configured)
- Limit candidate signals
- Cache user profiles

### Database Issues

#### Reset database

```bash
# Delete database file
rm kraken.db

# Restart backend (tables auto-create)
uvicorn backend.main:app --reload
```

#### Migrate to PostgreSQL

1. Update `DATABASE_URL` in `.env`
2. Install PostgreSQL driver: `pip install psycopg2-binary`
3. Restart backend

---

## Contributing

### Development Workflow

1. Create feature branch: `git checkout -b feature/my-feature`
2. Make changes
3. Run tests: `pytest && npm test`
4. Commit: `git commit -m "Add my feature"`
5. Push: `git push origin feature/my-feature`
6. Create pull request

### Code Review Checklist

- [ ] Tests pass
- [ ] Code follows style guide
- [ ] Documentation updated
- [ ] No console errors
- [ ] Performance acceptable
- [ ] Security considerations addressed

---

## License

[Add license information]

---

## Contact & Support

- **Documentation**: This wiki
- **API Docs**: `http://localhost:8000/docs`
- **Issues**: [GitHub Issues]
- **Discussions**: [GitHub Discussions]

---

## Appendix

### Glossary

- **Signal**: A time-bound expression of intent, problem, or exploration
- **Momentum Phase**: Current state of user's trajectory (exploring, stuck, launching, finishing)
- **Conceptual Space**: 384-dimensional semantic embedding space
- **Trajectory Clarity**: System confidence in understanding user's direction (0-100%)
- **Surface**: Personalized set of 10-15 signals shown to user
- **60/30/10**: Distribution model (60% aligned, 30% adjacent, 10% random)

### References

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Sentence Transformers](https://www.sbert.net/)
- [React Documentation](https://react.dev/)
- [TailwindCSS](https://tailwindcss.com/)

### Version History

- **v1.0.0** (2025-11-22): Initial release
  - Core signal-based networking
  - 60/30/10 surface generation
  - Behavioral learning
  - Analytics dashboard

---

**Last Updated**: November 22, 2025
**Maintained By**: Kraken Development Team
