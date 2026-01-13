# Database Quick Start Guide

## 🚀 Three Ways to Access Your Database

### 1. **Python Query Script** (Easiest - Recommended)

```powershell
# Run the interactive query tool
python query_db.py
```

**Features:**
- ✅ View users, signals, interactions
- ✅ User statistics
- ✅ Custom SQL queries
- ✅ Delete records safely
- ✅ Backup database
- ✅ No external tools needed!

---

### 2. **SQLite Command Line** (Direct Access)

```powershell
# Open database
sqlite3 data\intent_network.db

# Inside SQLite shell:
.tables                    # List all tables
.schema users              # View table structure
SELECT * FROM users;       # Query data
.quit                      # Exit
```

---

### 3. **Python Interactive** (For Scripts)

```python
import sqlite3

conn = sqlite3.connect('data/intent_network.db')
cursor = conn.cursor()

# Query
cursor.execute("SELECT * FROM users")
for row in cursor.fetchall():
    print(row)

conn.close()
```

---

## 📊 Database Tables

Your database has **9 tables**:

| Table | Records | Purpose |
|-------|---------|---------|
| **users** | 4 | User accounts |
| **signals** | 39 | User signals/posts |
| **interactions** | 381 | User interactions |
| **contributions** | 4 | Signal contributions |
| **sessions** | 0 | User sessions |
| **user_profiles** | 0 | User behavior profiles |
| **conversations** | 0 | Direct conversations |
| **analytics_events** | 0 | Event tracking |
| **messages** | ? | Chat messages |

---

## 🔍 Common Queries

### View All Users
```sql
SELECT id, email, full_name FROM users;
```

### View Recent Signals
```sql
SELECT s.id, u.email, s.content, s.created_at
FROM signals s
JOIN users u ON s.author_id = u.id
ORDER BY s.created_at DESC
LIMIT 10;
```

### Count User Activity
```sql
SELECT 
    u.email,
    COUNT(DISTINCT s.id) as signals,
    COUNT(DISTINCT i.id) as interactions
FROM users u
LEFT JOIN signals s ON u.id = s.author_id
LEFT JOIN interactions i ON u.id = i.user_id
GROUP BY u.id;
```

---

## 🗑️ Deleting Records

### Delete a Signal
```sql
-- View first
SELECT * FROM signals WHERE id = 5;

-- Delete
DELETE FROM signals WHERE id = 5;
```

### Delete a User (Cascade)
```sql
-- ⚠️ Delete related records first!
DELETE FROM interactions WHERE user_id = 3;
DELETE FROM contributions WHERE contributor_id = 3;
DELETE FROM signals WHERE author_id = 3;
DELETE FROM user_profiles WHERE user_id = 3;
DELETE FROM sessions WHERE user_id = 3;
DELETE FROM users WHERE id = 3;
```

**💡 TIP**: Use `python query_db.py` option 8 for safe user deletion!

---

## 🛠️ Do You Need DBeaver?

**No!** You have everything you need:
- ✅ `query_db.py` - Interactive query tool
- ✅ `sqlite3` - Command-line access
- ✅ Python scripts - Programmatic access

**But if you want a GUI:**
- **DB Browser for SQLite** - Free, simple, recommended
  - Download: https://sqlitebrowser.org/
  - Just open `data\intent_network.db`
- **DBeaver** - Free, powerful, more features
  - Download: https://dbeaver.io/

---

## 💾 Backup Your Database

### Using Python Script
```powershell
python query_db.py
# Choose option 9
```

### Manual Backup
```powershell
copy data\intent_network.db data\intent_network_backup.db
```

---

## 🆘 Troubleshooting

### "Database is locked"
- Stop the backend server first
- Close any other database connections

### "No such table"
- Make sure backend has run at least once
- Check you're in the right directory

### "Foreign key constraint"
- Delete child records first
- Or use `query_db.py` for safe deletion

---

## 📚 Learn More

- **Full Guide**: [DATABASE_GUIDE.md](DATABASE_GUIDE.md)
- **API Examples**: [API_EXAMPLES.md](API_EXAMPLES.md)
- **Architecture**: [ARCHITECTURE.md](ARCHITECTURE.md)

---

## ⚡ Quick Commands

```powershell
# View database stats
python query_db.py    # Choose option 5

# Backup database
python query_db.py    # Choose option 9

# Custom query
python query_db.py    # Choose option 6

# Direct SQLite access
sqlite3 data\intent_network.db
```

---

**🎯 Next Steps:**
1. Run `python query_db.py` to explore your data
2. Try some custom queries
3. Optional: Install DB Browser for visual exploration
