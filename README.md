# Kraken (Intent Network)

A production-grade networking application focused on signal-based connections and behavioral learning.

## 🚀 Getting Started

### Prerequisites
- Python 3.11+
- Node.js 18+
- Docker (optional, for containerized deployment)

### 1. Backend Setup

Navigate to the backend directory:
```bash
cd backend
```

Create and activate a virtual environment:
```bash
# Windows
python -m venv .venv
.venv\Scripts\activate

# Linux/Mac
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:
```bash
pip install -r requirements.txt
```

Start the server:
```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```
The API will be available at `http://localhost:8000`.
Docs are available at `http://localhost:8000/docs`.

### 2. Frontend Setup

Navigate to the frontend directory:
```bash
cd frontend
```

Install dependencies:
```bash
npm install
```

Start the development server:
```bash
npm run dev
```
The app will be available at `http://localhost:3000`.

---

## 🧪 Running Tests

### Backend Tests (pytest)
Run the backend test suite to verify API endpoints and logic.

```bash
cd backend
pytest
```

### Frontend Tests (Vitest)
Run the frontend component tests.

```bash
cd frontend
npm test
```

---

## 🏥 Health Check

The system provides a health check endpoint that verifies the status of critical services (Database, API).

**Endpoint:** `GET /api/system/health`

**Response:**
```json
{
  "status": "healthy",
  "database": "connected",
  "version": "1.0.0"
}
```

## 🛠️ Dev Tools

### Seed Demo Data
Populate the database with mock users and signals for testing.
```bash
python seed_data.py
```

### Dev Mode Login
In the frontend, use the user switcher in the top right corner to switch between mock users (Alice, Bob, Charlie, David) to simulate network interactions.

---

## 📚 Documentation

**📖 [DOCS_INDEX.md](DOCS_INDEX.md)** - Complete documentation navigation guide

### Quick Links

- **[QUICK_START.md](QUICK_START.md)** - Get running in 5 minutes
- **[WIKI.md](WIKI.md)** - Comprehensive documentation including:
  - Architecture & Core Concepts
  - Complete API Reference
  - Database Schema
  - Development Guide
  - Troubleshooting
  - Usage Examples
- **[ARCHITECTURE.md](ARCHITECTURE.md)** - Detailed architecture diagrams and data flows
- **[API_EXAMPLES.md](API_EXAMPLES.md)** - Complete API examples (curl, JavaScript, Python)

---

## 🎯 What is Kraken?

Kraken (Intent Network) is a **signal-based networking platform** that connects people based on behavioral learning and momentum alignment, not static profiles.

### Key Features

- **Signal-Based Connections**: Express what you're working on right now
- **Behavioral Learning**: System learns from your interactions, not declarations
- **60/30/10 Distribution**: 60% aligned matches, 30% adjacent, 10% serendipity
- **Momentum Matching**: Connect based on your current phase (exploring, stuck, launching, finishing)
- **Trajectory Clarity**: Watch the system's understanding grow from 32% → 71% → 94%

### Not Your Typical Social Network

❌ No endless scrolling feeds
❌ No popularity contests
❌ No viral mechanics
✅ Bounded surface (10-15 signals per session)
✅ Action-oriented collaboration
✅ Organic connections based on current momentum
