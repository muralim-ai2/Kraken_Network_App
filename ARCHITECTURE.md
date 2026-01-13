# Kraken Architecture Diagram

## System Architecture Overview

```
┌─────────────────────────────────────────────────────────────────────┐
│                         FRONTEND LAYER                              │
│                      (React 18 + Vite)                              │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐            │
│  │  LoginPage   │  │   HomePage   │  │ AnalyticsPage│            │
│  │              │  │   (Signal    │  │  (Trajectory │            │
│  │ • Auth       │  │   Surface)   │  │   Clarity)   │            │
│  │ • User       │  │ • 60/30/10   │  │ • Sessions   │            │
│  │   Switcher   │  │ • SignalCard │  │ • Metrics    │            │
│  └──────────────┘  └──────────────┘  └──────────────┘            │
│                                                                     │
│  ┌──────────────┐  ┌──────────────────────────────────────────┐  │
│  │ HistoryPage  │  │        Components                        │  │
│  │              │  │  • SignalCard  • Navigation              │  │
│  │ • Interactions│ │  • ContributionForm  • UserSwitcher     │  │
│  │ • Contributions│└──────────────────────────────────────────┘ │
│  └──────────────┘                                                 │
└─────────────────────────────────────────────────────────────────────┘
                              │
                              │ HTTP/REST API
                              │ (JWT Authentication)
                              ▼
┌─────────────────────────────────────────────────────────────────────┐
│                         BACKEND LAYER                               │
│                      (FastAPI + Python 3.11)                        │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  ┌────────────────────────────────────────────────────────────┐   │
│  │                    ROUTERS (API Endpoints)                  │   │
│  ├────────────────────────────────────────────────────────────┤   │
│  │  /api/auth/*        │ Login, Register, User Management     │   │
│  │  /api/signals/*     │ Create, Surface, Get Signal Details  │   │
│  │  /api/interactions/*│ Track Views, Dwells, Contributions   │   │
│  │  /api/contributions/*│ Submit, Get Contributions           │   │
│  │  /api/analytics/*   │ Sessions, Engagement, Trajectory     │   │
│  │  /api/system/*      │ Health, Seed Data                    │   │
│  └────────────────────────────────────────────────────────────┘   │
│                              │                                      │
│                              ▼                                      │
│  ┌────────────────────────────────────────────────────────────┐   │
│  │                    SERVICES (Business Logic)                │   │
│  ├────────────────────────────────────────────────────────────┤   │
│  │  embedding_service.py   │ • Generate embeddings            │   │
│  │                         │ • Calculate similarity           │   │
│  │                         │ • Find nearest signals           │   │
│  ├─────────────────────────┼──────────────────────────────────┤   │
│  │  momentum_service.py    │ • Detect momentum phase          │   │
│  │                         │ • Extract domain keywords        │   │
│  ├─────────────────────────┼──────────────────────────────────┤   │
│  │  surface_service.py     │ • Generate 60/30/10 surface      │   │
│  │                         │ • Cold start / Calibration       │   │
│  │                         │ • Trajectory-aware matching      │   │
│  ├─────────────────────────┼──────────────────────────────────┤   │
│  │  profile_service.py     │ • Update user profiles           │   │
│  │                         │ • Calculate trajectory clarity   │   │
│  │                         │ • Detect persistent explorers    │   │
│  ├─────────────────────────┼──────────────────────────────────┤   │
│  │  analytics_service.py   │ • Track sessions                 │   │
│  │                         │ • Calculate engagement metrics   │   │
│  │                         │ • Generate analytics events      │   │
│  └────────────────────────────────────────────────────────────┘   │
│                              │                                      │
│                              ▼                                      │
│  ┌────────────────────────────────────────────────────────────┐   │
│  │                    MODELS (ORM Layer)                       │   │
│  ├────────────────────────────────────────────────────────────┤   │
│  │  User  │  Signal  │  Interaction  │  UserProfile  │  Session│  │
│  └────────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────────┘
           │                    │                    │
           │                    │                    │
           ▼                    ▼                    ▼
┌──────────────────┐  ┌──────────────────┐  ┌──────────────────┐
│   DATABASE       │  │   ML ENGINE      │  │  ANALYTICS       │
│   LAYER          │  │                  │  │  ENGINE          │
├──────────────────┤  ├──────────────────┤  ├──────────────────┤
│                  │  │                  │  │                  │
│ SQLite/Postgres  │  │ Sentence         │  │ Session          │
│                  │  │ Transformers     │  │ Tracking         │
│ Tables:          │  │                  │  │                  │
│ • users          │  │ Model:           │  │ Metrics:         │
│ • signals        │  │ all-MiniLM-L6-v2 │  │ • Trajectory     │
│ • interactions   │  │                  │  │   Clarity        │
│ • user_profiles  │  │ Output:          │  │ • Engagement     │
│ • sessions       │  │ 384-dim vectors  │  │ • Match Quality  │
│ • contributions  │  │                  │  │ • User Activity  │
│ • responses      │  │ Operations:      │  │                  │
│ • conversations  │  │ • Encode text    │  │ Progression:     │
│ • analytics_     │  │ • Cosine sim     │  │ 32% → 71% → 94%  │
│   events         │  │ • Find nearest   │  │                  │
│                  │  │                  │  │                  │
└──────────────────┘  └──────────────────┘  └──────────────────┘
```

## Data Flow Diagrams

### 1. Signal Creation Flow

```
User Input
    │
    ▼
Frontend: Create Signal Form
    │
    │ POST /api/signals
    │ { signal_text: "..." }
    ▼
Backend: signals.router
    │
    ├─► momentum_service.detect_phase()
    │   └─► Returns: "exploring" | "stuck" | "launching" | "finishing"
    │
    ├─► embedding_service.encode_signal()
    │   └─► Returns: 384-dim numpy array
    │
    ├─► Save to Database
    │   └─► signals table (with embedding as BLOB)
    │
    └─► Return Signal Object
        │
        ▼
Frontend: Display confirmation
```

### 2. Surface Generation Flow (Session 3+)

```
User Request
    │
    ▼
Frontend: Load HomePage
    │
    │ GET /api/signals/surface?session_number=3
    ▼
Backend: signals.router
    │
    ▼
surface_service.generate_surface()
    │
    ├─► Get user_profile from DB
    │   └─► position_embedding, trajectory_clarity, session_count
    │
    ├─► Get all active signals (excluding user's own)
    │
    ├─► Analyze interaction history
    │   ├─► Detect momentum preferences
    │   ├─► Extract topic clusters
    │   └─► Check for persistent exploration
    │
    ├─► Calculate trajectory scores for each signal
    │   ├─► embedding_service.calculate_similarity()
    │   ├─► Apply momentum boost (1.3x)
    │   ├─► Apply topic cluster boost
    │   └─► Apply contribution style matching
    │
    ├─► Sort by score
    │
    ├─► Apply 60/30/10 distribution
    │   ├─► Top 6 signals → "trajectory" match
    │   ├─► Next 3 signals → "behavioral" match
    │   └─► Random 1 signal → "random" match
    │
    └─► Return formatted signal list
        │
        ▼
Frontend: Render SignalCards with alignment scores
```

### 3. Interaction Tracking Flow

```
User Views Signal
    │
    ▼
Frontend: SignalCard component
    │
    ├─► Track view time
    │   └─► POST /api/interactions
    │       { signal_id, interaction_type: "view", dwell_time_seconds }
    │
    ├─► User adds contribution
    │   └─► POST /api/contributions
    │       { signal_id, contribution_text }
    │
    ▼
Backend: interactions.router / contributions.router
    │
    ├─► Save interaction to DB
    │
    ├─► Update session metrics
    │   └─► sessions.signals_viewed++
    │
    ├─► Trigger profile update
    │   │
    │   ▼
    │   profile_service.update_from_interaction()
    │       │
    │       ├─► Update momentum preferences
    │       ├─► Update topic clusters
    │       ├─► Recalculate position_embedding
    │       │   └─► Centroid of interacted signal embeddings
    │       │
    │       └─► Recalculate trajectory_clarity
    │           └─► f(session_count, interaction_count)
    │
    └─► Return success
        │
        ▼
Frontend: Update UI, show confirmation
```

### 4. Authentication Flow

```
User Login
    │
    ▼
Frontend: LoginPage
    │
    │ POST /api/auth/login
    │ { email, password }
    ▼
Backend: auth.router
    │
    ├─► Verify credentials
    │   └─► Check hashed_password
    │
    ├─► Generate JWT token
    │   └─► Includes: user_id, email, expiration
    │
    └─► Return { access_token, user }
        │
        ▼
Frontend: AuthContext
    │
    ├─► Store token in localStorage
    ├─► Set Authorization header for all requests
    └─► Redirect to HomePage
```

## Component Interaction Matrix

```
┌─────────────────┬──────────┬──────────┬──────────┬──────────┬──────────┐
│                 │ Frontend │ Routers  │ Services │  Models  │ Database │
├─────────────────┼──────────┼──────────┼──────────┼──────────┼──────────┤
│ User Login      │    ✓     │   auth   │    -     │   User   │   users  │
│ Create Signal   │    ✓     │ signals  │embedding │  Signal  │ signals  │
│                 │          │          │momentum  │          │          │
│ View Surface    │    ✓     │ signals  │ surface  │  Signal  │ signals  │
│                 │          │          │embedding │UserProf. │user_prof.│
│ Track Interact. │    ✓     │interact. │ profile  │Interact. │interact. │
│ Add Contrib.    │    ✓     │contrib.  │analytics │Contrib.  │contrib.  │
│ View Analytics  │    ✓     │analytics │analytics │ Session  │ sessions │
│                 │          │          │          │Analytics │analytics │
└─────────────────┴──────────┴──────────┴──────────┴──────────┴──────────┘
```

## Technology Stack Layers

```
┌─────────────────────────────────────────────────────────────┐
│                    PRESENTATION LAYER                       │
│  React 18, TailwindCSS, React Router, Lucide Icons         │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│                    APPLICATION LAYER                        │
│  FastAPI, Pydantic, JWT Auth, CORS Middleware              │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│                    BUSINESS LOGIC LAYER                     │
│  Surface Generation, Momentum Detection, Profile Updates   │
│  Trajectory Calculation, Analytics Processing              │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│                    DATA ACCESS LAYER                        │
│  SQLAlchemy ORM, Database Sessions, Query Optimization     │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│                    PERSISTENCE LAYER                        │
│  SQLite (dev) / PostgreSQL (prod)                          │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│                    ML/AI LAYER (Parallel)                   │
│  Sentence Transformers, Numpy, Scikit-learn                │
│  Embedding Generation, Similarity Calculation              │
└─────────────────────────────────────────────────────────────┘
```

## Deployment Architecture

### Development

```
┌──────────────────────────────────────────────────────┐
│              Developer Machine                       │
│                                                      │
│  ┌────────────────┐         ┌────────────────┐     │
│  │   Terminal 1   │         │   Terminal 2   │     │
│  │                │         │                │     │
│  │  Backend       │         │  Frontend      │     │
│  │  :8000         │         │  :5173         │     │
│  │                │         │                │     │
│  │  uvicorn       │         │  npm run dev   │     │
│  │  --reload      │         │  (Vite)        │     │
│  └────────────────┘         └────────────────┘     │
│         │                           │               │
│         └───────────┬───────────────┘               │
│                     │                               │
│              ┌──────▼──────┐                        │
│              │   SQLite    │                        │
│              │  kraken.db  │                        │
│              └─────────────┘                        │
└──────────────────────────────────────────────────────┘
```

### Production (Docker)

```
┌──────────────────────────────────────────────────────────────┐
│                      Docker Host                             │
│                                                              │
│  ┌────────────────────────────────────────────────────────┐ │
│  │                    Nginx Container                     │ │
│  │                      :80, :443                         │ │
│  │              (Reverse Proxy + SSL)                     │ │
│  └────────────────────────────────────────────────────────┘ │
│                            │                                 │
│         ┌──────────────────┴──────────────────┐             │
│         │                                     │             │
│  ┌──────▼──────────┐              ┌──────────▼──────────┐  │
│  │   Frontend      │              │     Backend         │  │
│  │   Container     │              │     Container       │  │
│  │                 │              │                     │  │
│  │  Nginx serving  │              │  FastAPI + Uvicorn  │  │
│  │  static build   │              │  :8000              │  │
│  └─────────────────┘              └─────────────────────┘  │
│                                              │               │
│                                    ┌─────────▼─────────┐    │
│                                    │   PostgreSQL      │    │
│                                    │   Container       │    │
│                                    │   :5432           │    │
│                                    │                   │    │
│                                    │  Persistent       │    │
│                                    │  Volume           │    │
│                                    └───────────────────┘    │
└──────────────────────────────────────────────────────────────┘
```

## Security Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    SECURITY LAYERS                          │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  Layer 1: Transport Security                               │
│  ┌────────────────────────────────────────────────────┐    │
│  │  HTTPS (Production)                                │    │
│  │  CORS Configuration (Whitelist origins)            │    │
│  └────────────────────────────────────────────────────┘    │
│                                                             │
│  Layer 2: Authentication                                   │
│  ┌────────────────────────────────────────────────────┐    │
│  │  JWT Tokens (HS256)                                │    │
│  │  Token Expiration (30 minutes)                     │    │
│  │  Password Hashing (bcrypt via passlib)             │    │
│  └────────────────────────────────────────────────────┘    │
│                                                             │
│  Layer 3: Authorization                                    │
│  ┌────────────────────────────────────────────────────┐    │
│  │  Protected Routes (Depends on get_current_user)    │    │
│  │  User-scoped queries (filter by user_id)           │    │
│  │  Owner-only modifications                          │    │
│  └────────────────────────────────────────────────────┘    │
│                                                             │
│  Layer 4: Data Validation                                  │
│  ┌────────────────────────────────────────────────────┐    │
│  │  Pydantic Schemas (Input validation)               │    │
│  │  SQL Injection Prevention (ORM parameterization)   │    │
│  │  XSS Prevention (React auto-escaping)              │    │
│  └────────────────────────────────────────────────────┘    │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

---

**Legend:**
- `│` : Vertical connection
- `─` : Horizontal connection
- `▼` : Data flow direction
- `┌─┐` : Component boundary
- `├─┤` : Section divider
