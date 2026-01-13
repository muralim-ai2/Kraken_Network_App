# Kraken Database Guide

> **📚 Complete guide to working with the Kraken database**
> 
> Learn how to query, modify, and manage your SQLite database without external tools.

---

## 📖 Table of Contents

1. [Database Overview](#database-overview)
2. [Accessing the Database](#accessing-the-database)
3. [Running Queries](#running-queries)
4. [Common Operations](#common-operations)
5. [Deleting Records](#deleting-records)
6. [Database Tools](#database-tools)
7. [Python Scripts](#python-scripts)
8. [Troubleshooting](#troubleshooting)

---

## Database Overview

### Location
Your database is located at:
```
c:\Users\mural\Documents\LLM_Apps\Kraken_linkedinaday\data\intent_network.db
```

### Database Type
- **Engine**: SQLite (development)
- **ORM**: SQLAlchemy
- **Can switch to**: PostgreSQL (production)

### Database Schema

The database contains the following main tables:

| Table | Purpose | Key Fields |
|-------|---------|------------|
| **users** | User accounts | id, email, name, hashed_password |
| **signals** | User signals/posts | id, user_id, signal_text, embedding, momentum_phase |
| **interactions** | User interactions | id, user_id, signal_id, interaction_type, dwell_time_seconds |
| **user_profiles** | User behavior profiles | id, user_id, trajectory_clarity, session_count |
| **sessions** | User sessions | id, user_id, session_number, started_at |
| **contributions** | Signal contributions | id, signal_id, contributor_id, contribution_text |
| **responses** | Contribution responses | id, contribution_id, responder_id, response_text |
| **conversations** | Direct conversations | id, user1_id, user2_id, last_message_at |
| **analytics_events** | Event tracking | id, user_id, event_type, event_data |

---

## Accessing the Database

### Option 1: SQLite Command Line (Built-in)

SQLite comes with a command-line tool. You can access it directly:

```powershell
# Navigate to your project directory
cd c:\Users\mural\Documents\LLM_Apps\Kraken_linkedinaday

# Open the database
sqlite3 data\intent_network.db
```

Once inside the SQLite shell, you'll see:
```
SQLite version 3.x.x
Enter ".help" for usage hints.
sqlite>
```

#### Useful SQLite Commands

```sql
-- Show all tables
.tables

-- Show schema for a specific table
.schema users

-- Show all schemas
.schema

-- Enable column headers
.headers on

-- Enable column mode (better formatting)
.mode column

-- Show current settings
.show

-- Exit SQLite
.quit
-- or
.exit
```

### Option 2: Python Interactive Shell

You can use Python to interact with the database:

```powershell
# Activate your virtual environment
.venv\Scripts\activate

# Start Python
python
```

Then in Python:

```python
import sqlite3

# Connect to database
conn = sqlite3.connect('data/intent_network.db')
cursor = conn.cursor()

# Run a query
cursor.execute("SELECT * FROM users")
rows = cursor.fetchall()

# Print results
for row in rows:
    print(row)

# Close connection
conn.close()
```

### Option 3: Using SQLAlchemy (Recommended for Complex Operations)

Create a Python script:

```python
from backend.database import SessionLocal
from backend.models.user import User
from backend.models.signal import Signal

# Create a database session
db = SessionLocal()

try:
    # Query all users
    users = db.query(User).all()
    for user in users:
        print(f"User: {user.name} ({user.email})")
    
    # Query all signals
    signals = db.query(Signal).all()
    for signal in signals:
        print(f"Signal: {signal.signal_text[:50]}...")
finally:
    db.close()
```

---

## Running Queries

### Basic SELECT Queries

#### View All Users
```sql
SELECT * FROM users;
```

#### View All Signals
```sql
SELECT id, user_id, signal_text, momentum_phase, created_at 
FROM signals 
WHERE is_active = 1;
```

#### View Recent Interactions
```sql
SELECT i.id, u.name, s.signal_text, i.interaction_type, i.created_at
FROM interactions i
JOIN users u ON i.user_id = u.id
JOIN signals s ON i.signal_id = s.id
ORDER BY i.created_at DESC
LIMIT 10;
```

#### View User Contributions
```sql
SELECT c.id, u.name as contributor, s.signal_text, c.contribution_text, c.created_at
FROM contributions c
JOIN users u ON c.contributor_id = u.id
JOIN signals s ON c.signal_id = s.id
ORDER BY c.created_at DESC;
```

### Advanced Queries

#### Count Signals by User
```sql
SELECT u.name, COUNT(s.id) as signal_count
FROM users u
LEFT JOIN signals s ON u.id = s.user_id
GROUP BY u.id, u.name
ORDER BY signal_count DESC;
```

#### Find Most Active Users
```sql
SELECT u.name, COUNT(i.id) as interaction_count
FROM users u
JOIN interactions i ON u.id = i.user_id
GROUP BY u.id, u.name
ORDER BY interaction_count DESC;
```

#### View Signals with Contribution Count
```sql
SELECT s.id, u.name as author, s.signal_text, s.momentum_phase, 
       COUNT(c.id) as contribution_count
FROM signals s
JOIN users u ON s.user_id = u.id
LEFT JOIN contributions c ON s.id = c.signal_id
GROUP BY s.id
ORDER BY contribution_count DESC;
```

#### Get User Analytics
```sql
SELECT 
    u.name,
    up.session_count,
    up.trajectory_clarity,
    up.response_rate,
    COUNT(DISTINCT i.id) as total_interactions,
    COUNT(DISTINCT c.id) as total_contributions
FROM users u
LEFT JOIN user_profiles up ON u.id = up.user_id
LEFT JOIN interactions i ON u.id = i.user_id
LEFT JOIN contributions c ON u.id = c.contributor_id
GROUP BY u.id;
```

---

## Common Operations

### Viewing Data

#### See All Table Names
```sql
SELECT name FROM sqlite_master WHERE type='table';
```

#### Count Records in Each Table
```sql
SELECT 'users' as table_name, COUNT(*) as count FROM users
UNION ALL
SELECT 'signals', COUNT(*) FROM signals
UNION ALL
SELECT 'interactions', COUNT(*) FROM interactions
UNION ALL
SELECT 'contributions', COUNT(*) FROM contributions;
```

#### View Table Structure
```sql
PRAGMA table_info(users);
PRAGMA table_info(signals);
PRAGMA table_info(interactions);
```

### Filtering Data

#### Find Signals by Momentum Phase
```sql
SELECT * FROM signals 
WHERE momentum_phase = 'stuck' 
AND is_active = 1;
```

#### Find Recent Activity (Last 24 Hours)
```sql
SELECT * FROM interactions 
WHERE created_at >= datetime('now', '-1 day')
ORDER BY created_at DESC;
```

#### Find Signals by User Email
```sql
SELECT s.* 
FROM signals s
JOIN users u ON s.user_id = u.id
WHERE u.email = 'alice@example.com';
```

### Updating Data

#### Update User Name
```sql
UPDATE users 
SET name = 'Alice Smith' 
WHERE email = 'alice@example.com';
```

#### Deactivate Old Signals
```sql
UPDATE signals 
SET is_active = 0 
WHERE created_at < datetime('now', '-30 day');
```

#### Update User Profile
```sql
UPDATE user_profiles 
SET trajectory_clarity = 0.95 
WHERE user_id = 1;
```

---

## Deleting Records

> **⚠️ WARNING**: Deleting records is permanent. Always backup your database first!

### Backup Database First
```powershell
# Create a backup
copy data\intent_network.db data\intent_network_backup.db
```

### Delete Operations

#### Delete a Specific Signal
```sql
-- First, check what you're deleting
SELECT * FROM signals WHERE id = 5;

-- Then delete
DELETE FROM signals WHERE id = 5;
```

#### Delete All Signals by a User
```sql
-- View first
SELECT * FROM signals WHERE user_id = 2;

-- Delete
DELETE FROM signals WHERE user_id = 2;
```

#### Delete Old Interactions
```sql
DELETE FROM interactions 
WHERE created_at < datetime('now', '-90 day');
```

#### Delete a User (Cascade Delete)

> **⚠️ CAUTION**: This requires deleting related records first due to foreign key constraints.

```sql
-- Delete in order (child tables first)
DELETE FROM interactions WHERE user_id = 3;
DELETE FROM contributions WHERE contributor_id = 3;
DELETE FROM responses WHERE responder_id = 3;
DELETE FROM signals WHERE user_id = 3;
DELETE FROM user_profiles WHERE user_id = 3;
DELETE FROM sessions WHERE user_id = 3;
DELETE FROM users WHERE id = 3;
```

#### Clear All Data (Reset Database)
```sql
-- Delete all records from all tables
DELETE FROM analytics_events;
DELETE FROM responses;
DELETE FROM contributions;
DELETE FROM interactions;
DELETE FROM signals;
DELETE FROM sessions;
DELETE FROM user_profiles;
DELETE FROM conversations;
DELETE FROM users;

-- Reset auto-increment counters
DELETE FROM sqlite_sequence;
```

### Safe Delete Pattern

Always use transactions for safety:

```sql
-- Start transaction
BEGIN TRANSACTION;

-- Perform deletes
DELETE FROM interactions WHERE user_id = 3;
DELETE FROM signals WHERE user_id = 3;

-- Check if everything looks good
SELECT COUNT(*) FROM interactions WHERE user_id = 3;

-- If good, commit; if not, rollback
COMMIT;
-- or
ROLLBACK;
```

---

## Database Tools

### Do You Need DBeaver or Other Tools?

**Short Answer**: No, you don't need external tools like DBeaver for basic operations.

**However**, GUI tools can be helpful for:
- Visual exploration of data
- Complex query building
- Data visualization
- Easier data editing

### Recommended Tools (Optional)

#### 1. **DB Browser for SQLite** (Free, Lightweight)
- Download: https://sqlitebrowser.org/
- Best for: Visual browsing, simple queries, data editing
- **Recommended for beginners**

#### 2. **DBeaver** (Free, Feature-Rich)
- Download: https://dbeaver.io/
- Best for: Advanced queries, multiple database types, ER diagrams
- More complex but very powerful

#### 3. **SQLite Studio** (Free, SQLite-Specific)
- Download: https://sqlitestudio.pl/
- Best for: SQLite-specific features, lightweight

#### 4. **VSCode Extension: SQLite Viewer**
- Install in VSCode: Search for "SQLite Viewer"
- Best for: Quick viewing without leaving your editor

### Using DB Browser for SQLite

1. **Download and Install**: Get it from https://sqlitebrowser.org/
2. **Open Database**: 
   - Launch DB Browser
   - Click "Open Database"
   - Navigate to `c:\Users\mural\Documents\LLM_Apps\Kraken_linkedinaday\data\intent_network.db`
3. **Browse Data**: Click "Browse Data" tab to view tables
4. **Execute SQL**: Click "Execute SQL" tab to run queries
5. **Edit Data**: Double-click cells to edit (be careful!)

---

## Python Scripts

### Create a Database Query Script

Create `query_db.py` in your project root:

```python
"""
Database query helper script
Usage: python query_db.py
"""

import sqlite3
import sys
from tabulate import tabulate  # pip install tabulate

DB_PATH = "data/intent_network.db"

def connect():
    """Connect to database"""
    return sqlite3.connect(DB_PATH)

def view_users():
    """View all users"""
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("SELECT id, name, email, created_at FROM users")
    rows = cursor.fetchall()
    print("\n=== USERS ===")
    print(tabulate(rows, headers=['ID', 'Name', 'Email', 'Created'], tablefmt='grid'))
    conn.close()

def view_signals(limit=10):
    """View recent signals"""
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT s.id, u.name, s.signal_text, s.momentum_phase, s.created_at
        FROM signals s
        JOIN users u ON s.user_id = u.id
        WHERE s.is_active = 1
        ORDER BY s.created_at DESC
        LIMIT ?
    """, (limit,))
    rows = cursor.fetchall()
    print(f"\n=== RECENT SIGNALS (Last {limit}) ===")
    print(tabulate(rows, headers=['ID', 'Author', 'Signal', 'Phase', 'Created'], tablefmt='grid'))
    conn.close()

def view_interactions(limit=10):
    """View recent interactions"""
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT i.id, u.name, i.interaction_type, i.dwell_time_seconds, i.created_at
        FROM interactions i
        JOIN users u ON i.user_id = u.id
        ORDER BY i.created_at DESC
        LIMIT ?
    """, (limit,))
    rows = cursor.fetchall()
    print(f"\n=== RECENT INTERACTIONS (Last {limit}) ===")
    print(tabulate(rows, headers=['ID', 'User', 'Type', 'Dwell (s)', 'Created'], tablefmt='grid'))
    conn.close()

def count_all():
    """Count records in all tables"""
    conn = connect()
    cursor = conn.cursor()
    
    tables = ['users', 'signals', 'interactions', 'contributions', 
              'responses', 'sessions', 'user_profiles']
    
    counts = []
    for table in tables:
        cursor.execute(f"SELECT COUNT(*) FROM {table}")
        count = cursor.fetchone()[0]
        counts.append([table, count])
    
    print("\n=== RECORD COUNTS ===")
    print(tabulate(counts, headers=['Table', 'Count'], tablefmt='grid'))
    conn.close()

def custom_query(sql):
    """Run a custom SQL query"""
    conn = connect()
    cursor = conn.cursor()
    try:
        cursor.execute(sql)
        rows = cursor.fetchall()
        if rows:
            print("\n=== QUERY RESULTS ===")
            print(tabulate(rows, tablefmt='grid'))
        else:
            print("No results found.")
        conn.commit()
    except Exception as e:
        print(f"Error: {e}")
    finally:
        conn.close()

def delete_user(user_id):
    """Delete a user and all related records"""
    conn = connect()
    cursor = conn.cursor()
    
    try:
        # Start transaction
        cursor.execute("BEGIN TRANSACTION")
        
        # Delete in order
        cursor.execute("DELETE FROM interactions WHERE user_id = ?", (user_id,))
        cursor.execute("DELETE FROM contributions WHERE contributor_id = ?", (user_id,))
        cursor.execute("DELETE FROM responses WHERE responder_id = ?", (user_id,))
        cursor.execute("DELETE FROM signals WHERE user_id = ?", (user_id,))
        cursor.execute("DELETE FROM user_profiles WHERE user_id = ?", (user_id,))
        cursor.execute("DELETE FROM sessions WHERE user_id = ?", (user_id,))
        cursor.execute("DELETE FROM users WHERE id = ?", (user_id,))
        
        # Commit
        conn.commit()
        print(f"Successfully deleted user {user_id} and all related records.")
    except Exception as e:
        conn.rollback()
        print(f"Error deleting user: {e}")
    finally:
        conn.close()

def main():
    """Main menu"""
    while True:
        print("\n" + "="*50)
        print("KRAKEN DATABASE QUERY TOOL")
        print("="*50)
        print("1. View Users")
        print("2. View Recent Signals")
        print("3. View Recent Interactions")
        print("4. Count All Records")
        print("5. Run Custom Query")
        print("6. Delete User (Cascade)")
        print("0. Exit")
        print("="*50)
        
        choice = input("\nEnter choice: ").strip()
        
        if choice == '1':
            view_users()
        elif choice == '2':
            limit = input("How many signals? (default 10): ").strip() or "10"
            view_signals(int(limit))
        elif choice == '3':
            limit = input("How many interactions? (default 10): ").strip() or "10"
            view_interactions(int(limit))
        elif choice == '4':
            count_all()
        elif choice == '5':
            sql = input("Enter SQL query: ").strip()
            if sql:
                custom_query(sql)
        elif choice == '6':
            user_id = input("Enter user ID to delete: ").strip()
            confirm = input(f"Are you sure you want to delete user {user_id}? (yes/no): ").strip()
            if confirm.lower() == 'yes':
                delete_user(int(user_id))
        elif choice == '0':
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
```

### Using the Query Script

```powershell
# Install tabulate for nice formatting
pip install tabulate

# Run the script
python query_db.py
```

---

## Troubleshooting

### Database Locked Error

**Problem**: `database is locked` error

**Solution**:
```powershell
# Stop the backend server
# Then try your operation again

# Or use a transaction with timeout
```

In Python:
```python
conn = sqlite3.connect('data/intent_network.db', timeout=10)
```

### Foreign Key Constraint Error

**Problem**: Can't delete records due to foreign key constraints

**Solution**: Delete child records first, or disable foreign keys temporarily:

```sql
PRAGMA foreign_keys = OFF;
DELETE FROM users WHERE id = 3;
PRAGMA foreign_keys = ON;
```

### Corrupted Database

**Problem**: Database file is corrupted

**Solution**:
```powershell
# Try to recover
sqlite3 data\intent_network.db ".dump" | sqlite3 data\intent_network_recovered.db

# Or restore from backup
copy data\intent_network_backup.db data\intent_network.db
```

### Can't See Recent Changes

**Problem**: Changes not appearing in queries

**Solution**: Make sure to commit transactions:

```python
conn.commit()
```

Or in SQLite shell:
```sql
COMMIT;
```

---

## Quick Reference

### Essential SQLite Commands

| Command | Purpose |
|---------|---------|
| `.tables` | List all tables |
| `.schema TABLE` | Show table structure |
| `.headers on` | Show column headers |
| `.mode column` | Format output as columns |
| `.output FILE` | Save output to file |
| `.read FILE` | Execute SQL from file |
| `.quit` | Exit SQLite |

### Essential SQL Queries

| Operation | SQL |
|-----------|-----|
| View all users | `SELECT * FROM users;` |
| Count records | `SELECT COUNT(*) FROM signals;` |
| Delete record | `DELETE FROM signals WHERE id = 5;` |
| Update record | `UPDATE users SET name = 'New Name' WHERE id = 1;` |
| Join tables | `SELECT * FROM signals s JOIN users u ON s.user_id = u.id;` |

---

## Best Practices

1. **Always Backup**: Before deleting or updating, backup your database
2. **Use Transactions**: Wrap multiple operations in transactions
3. **Test Queries**: Use SELECT before DELETE/UPDATE to verify what you're changing
4. **Use WHERE Clauses**: Never run DELETE or UPDATE without WHERE (unless you mean to affect all records)
5. **Check Foreign Keys**: Understand table relationships before deleting
6. **Use the API**: For production operations, use the FastAPI endpoints rather than direct DB access
7. **Monitor Performance**: Use `EXPLAIN QUERY PLAN` for slow queries

---

## Next Steps

1. **Try the SQLite CLI**: Open your database and explore the tables
2. **Create the Query Script**: Set up `query_db.py` for easy database access
3. **Optional: Install DB Browser**: Download DB Browser for SQLite for visual exploration
4. **Read the API Examples**: Check [API_EXAMPLES.md](API_EXAMPLES.md) for programmatic access

---

**Need Help?**
- SQLite Documentation: https://www.sqlite.org/docs.html
- SQLAlchemy Documentation: https://docs.sqlalchemy.org/
- DB Browser for SQLite: https://sqlitebrowser.org/
