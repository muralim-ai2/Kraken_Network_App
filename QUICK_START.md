# Kraken - Quick Start Guide

## 🚀 Get Running in 5 Minutes

### 1. Start Backend (Terminal 1)

```bash
cd c:\Users\mural\Documents\LLM_Apps\Kraken_linkedinaday
.venv\Scripts\activate
.venv\Scripts\python -m uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000
```

✅ Backend running at: `http://localhost:8000`
📚 API docs at: `http://localhost:8000/docs`

### 2. Start Frontend (Terminal 2)

```bash
cd c:\Users\mural\Documents\LLM_Apps\Kraken_linkedinaday\frontend
npm run dev
```

✅ Frontend running at: `http://localhost:5173`

### 3. Seed Demo Data (Terminal 3)

```bash
cd c:\Users\mural\Documents\LLM_Apps\Kraken_linkedinaday
.venv\Scripts\python seed_data.py
```

✅ Creates demo users: Alice, Bob, Charlie, David (password: `password`)

### 4. Login & Explore

1. Open `http://localhost:5173/login`
2. Select a user (e.g., Alice)
3. Click "Switch User"
4. Explore the signal surface!

---

## 📖 Key Concepts (30 Second Version)

**Signals** = What you're working on/exploring right now
**Momentum** = Your current phase (exploring, stuck, launching, finishing)
**Surface** = 10-15 personalized signals shown to you
**60/30/10** = 60% aligned, 30% adjacent, 10% random

---

## 🎯 Common Tasks

### Create a Signal
1. Click "Create Signal" on home page
2. Type what you're working on
3. System auto-detects your momentum phase

### Interact with Signals
- Click a signal to view details
- Add contributions to help others
- System learns from your interactions

### Track Your Progress
- **Analytics**: See trajectory clarity increase (32% → 71% → 94%)
- **History**: View all your interactions

---

## 🔧 Troubleshooting

**Backend won't start?**
```bash
pip install -r backend/requirements.txt
```

**Frontend won't start?**
```bash
cd frontend
npm install
```

**No signals showing?**
```bash
python seed_data.py
```

**CORS errors?**
Check that both backend (8000) and frontend (5173) are running.

---

## 📚 Full Documentation

See **WIKI.md** for complete documentation including:
- Architecture details
- API reference
- Database schema
- Development guide
- Advanced features

---

## 🎮 Demo Users

| User | Email | Persona |
|------|-------|---------|
| Alice | alice@test.com | Problem-solver (stuck → launching) |
| Bob | bob@test.com | Persistent explorer |
| Charlie | charlie@test.com | Finisher |
| David | david@test.com | Launcher |

All passwords: `password`

---

## 🏗️ Project Structure

```
Kraken_linkedinaday/
├── backend/           # FastAPI backend
│   ├── main.py       # Entry point
│   ├── routers/      # API endpoints
│   ├── services/     # Business logic
│   └── models/       # Database models
├── frontend/         # React frontend
│   ├── src/
│   │   ├── pages/    # Main pages
│   │   └── components/
│   └── package.json
├── seed_data.py      # Demo data generator
├── README.md         # Basic setup
├── WIKI.md          # Full documentation (YOU ARE HERE)
└── QUICK_START.md   # This file
```

---

## 🌐 URLs

- **Frontend**: http://localhost:5173
- **Backend API**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/api/system/health

---

## 💡 Pro Tips

1. **Switch users** to see different perspectives
2. **Watch trajectory clarity** increase over sessions
3. **Check match types** (trajectory, behavioral, keyword, random)
4. **Use Analytics page** to track your learning curve
5. **Contribute to signals** to help the system learn

---

**Need more help?** Check WIKI.md for detailed documentation!
