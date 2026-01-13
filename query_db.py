"""
Database Query Helper Script for Kraken
Usage: python query_db.py
"""

import sqlite3
import sys
from datetime import datetime

DB_PATH = "data/intent_network.db"

def connect():
    """Connect to database"""
    return sqlite3.connect(DB_PATH)

def print_separator():
    print("\n" + "="*80)

def view_users():
    """View all users"""
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("SELECT id, email, full_name, created_at FROM users")
    rows = cursor.fetchall()
    
    print_separator()
    print("USERS")
    print_separator()
    print(f"{'ID':<5} {'Email':<30} {'Name':<20} {'Created':<20}")
    print("-" * 80)
    for row in rows:
        print(f"{row[0]:<5} {row[1]:<30} {row[2] or 'N/A':<20} {row[3]:<20}")
    print(f"\nTotal users: {len(rows)}")
    conn.close()

def view_signals(limit=10):
    """View recent signals"""
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT s.id, u.email, s.content, s.created_at
        FROM signals s
        JOIN users u ON s.author_id = u.id
        ORDER BY s.created_at DESC
        LIMIT ?
    """, (limit,))
    rows = cursor.fetchall()
    
    print_separator()
    print(f"RECENT SIGNALS (Last {limit})")
    print_separator()
    print(f"{'ID':<5} {'Author':<25} {'Content':<40} {'Created':<20}")
    print("-" * 80)
    for row in rows:
        content = row[2][:37] + "..." if len(row[2]) > 40 else row[2]
        print(f"{row[0]:<5} {row[1]:<25} {content:<40} {row[3]:<20}")
    print(f"\nTotal signals shown: {len(rows)}")
    conn.close()

def view_interactions(limit=10):
    """View recent interactions"""
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT i.id, u.email, i.interaction_type, i.created_at
        FROM interactions i
        JOIN users u ON i.user_id = u.id
        ORDER BY i.created_at DESC
        LIMIT ?
    """, (limit,))
    rows = cursor.fetchall()
    
    print_separator()
    print(f"RECENT INTERACTIONS (Last {limit})")
    print_separator()
    print(f"{'ID':<5} {'User':<30} {'Type':<20} {'Created':<20}")
    print("-" * 80)
    for row in rows:
        print(f"{row[0]:<5} {row[1]:<30} {row[2]:<20} {row[3]:<20}")
    print(f"\nTotal interactions shown: {len(rows)}")
    conn.close()

def count_all():
    """Count records in all tables"""
    conn = connect()
    cursor = conn.cursor()
    
    tables = ['users', 'signals', 'interactions', 'contributions', 
              'sessions', 'user_profiles', 'conversations', 'analytics_events']
    
    print_separator()
    print("RECORD COUNTS")
    print_separator()
    print(f"{'Table':<25} {'Count':<10}")
    print("-" * 40)
    
    for table in tables:
        try:
            cursor.execute(f"SELECT COUNT(*) FROM {table}")
            count = cursor.fetchone()[0]
            print(f"{table:<25} {count:<10}")
        except sqlite3.OperationalError:
            print(f"{table:<25} {'N/A':<10}")
    
    conn.close()

def view_user_stats():
    """View user statistics"""
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT 
            u.id,
            u.email,
            COUNT(DISTINCT s.id) as signal_count,
            COUNT(DISTINCT i.id) as interaction_count,
            COUNT(DISTINCT c.id) as contribution_count
        FROM users u
        LEFT JOIN signals s ON u.id = s.author_id
        LEFT JOIN interactions i ON u.id = i.user_id
        LEFT JOIN contributions c ON u.id = c.contributor_id
        GROUP BY u.id
        ORDER BY interaction_count DESC
    """)
    rows = cursor.fetchall()
    
    print_separator()
    print("USER STATISTICS")
    print_separator()
    print(f"{'ID':<5} {'Email':<30} {'Signals':<10} {'Interactions':<15} {'Contributions':<15}")
    print("-" * 80)
    for row in rows:
        print(f"{row[0]:<5} {row[1]:<30} {row[2]:<10} {row[3]:<15} {row[4]:<15}")
    conn.close()

def custom_query():
    """Run a custom SQL query"""
    print_separator()
    print("CUSTOM QUERY")
    print_separator()
    print("Enter your SQL query (or 'back' to return):")
    sql = input("> ").strip()
    
    if sql.lower() == 'back':
        return
    
    conn = connect()
    cursor = conn.cursor()
    try:
        cursor.execute(sql)
        
        # Check if it's a SELECT query
        if sql.strip().upper().startswith('SELECT'):
            rows = cursor.fetchall()
            if rows:
                print_separator()
                print("RESULTS")
                print_separator()
                # Print column names if available
                if cursor.description:
                    headers = [desc[0] for desc in cursor.description]
                    print(" | ".join(f"{h:<20}" for h in headers))
                    print("-" * (22 * len(headers)))
                
                for row in rows:
                    print(" | ".join(f"{str(v):<20}" for v in row))
                print(f"\nTotal rows: {len(rows)}")
            else:
                print("No results found.")
        else:
            # For INSERT, UPDATE, DELETE
            conn.commit()
            print(f"Query executed successfully. Rows affected: {cursor.rowcount}")
    except Exception as e:
        print(f"Error: {e}")
    finally:
        conn.close()

def delete_signal():
    """Delete a specific signal"""
    print_separator()
    print("DELETE SIGNAL")
    print_separator()
    
    signal_id = input("Enter signal ID to delete (or 'back' to return): ").strip()
    if signal_id.lower() == 'back':
        return
    
    try:
        signal_id = int(signal_id)
    except ValueError:
        print("Invalid ID. Please enter a number.")
        return
    
    # First show what will be deleted
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("SELECT id, content FROM signals WHERE id = ?", (signal_id,))
    signal = cursor.fetchone()
    
    if not signal:
        print(f"Signal with ID {signal_id} not found.")
        conn.close()
        return
    
    print(f"\nSignal to delete:")
    print(f"ID: {signal[0]}")
    print(f"Content: {signal[1][:100]}...")
    
    confirm = input("\nAre you sure you want to delete this signal? (yes/no): ").strip()
    if confirm.lower() != 'yes':
        print("Deletion cancelled.")
        conn.close()
        return
    
    try:
        # Delete related records first
        cursor.execute("DELETE FROM interactions WHERE signal_id = ?", (signal_id,))
        cursor.execute("DELETE FROM contributions WHERE signal_id = ?", (signal_id,))
        cursor.execute("DELETE FROM signals WHERE id = ?", (signal_id,))
        conn.commit()
        print(f"Successfully deleted signal {signal_id} and related records.")
    except Exception as e:
        conn.rollback()
        print(f"Error deleting signal: {e}")
    finally:
        conn.close()

def delete_user():
    """Delete a user and all related records"""
    print_separator()
    print("DELETE USER (CASCADE)")
    print_separator()
    print("⚠️  WARNING: This will delete the user and ALL related data!")
    
    user_id = input("\nEnter user ID to delete (or 'back' to return): ").strip()
    if user_id.lower() == 'back':
        return
    
    try:
        user_id = int(user_id)
    except ValueError:
        print("Invalid ID. Please enter a number.")
        return
    
    # First show what will be deleted
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("SELECT id, email, full_name FROM users WHERE id = ?", (user_id,))
    user = cursor.fetchone()
    
    if not user:
        print(f"User with ID {user_id} not found.")
        conn.close()
        return
    
    print(f"\nUser to delete:")
    print(f"ID: {user[0]}")
    print(f"Email: {user[1]}")
    print(f"Name: {user[2] or 'N/A'}")
    
    # Count related records
    cursor.execute("SELECT COUNT(*) FROM signals WHERE author_id = ?", (user_id,))
    signal_count = cursor.fetchone()[0]
    cursor.execute("SELECT COUNT(*) FROM interactions WHERE user_id = ?", (user_id,))
    interaction_count = cursor.fetchone()[0]
    
    print(f"\nThis will also delete:")
    print(f"- {signal_count} signals")
    print(f"- {interaction_count} interactions")
    print(f"- All contributions, sessions, and profile data")
    
    confirm = input("\nAre you ABSOLUTELY sure? Type 'DELETE' to confirm: ").strip()
    if confirm != 'DELETE':
        print("Deletion cancelled.")
        conn.close()
        return
    
    try:
        # Delete in order (child tables first)
        cursor.execute("DELETE FROM interactions WHERE user_id = ?", (user_id,))
        cursor.execute("DELETE FROM contributions WHERE contributor_id = ?", (user_id,))
        cursor.execute("DELETE FROM signals WHERE author_id = ?", (user_id,))
        cursor.execute("DELETE FROM user_profiles WHERE user_id = ?", (user_id,))
        cursor.execute("DELETE FROM sessions WHERE user_id = ?", (user_id,))
        cursor.execute("DELETE FROM analytics_events WHERE user_id = ?", (user_id,))
        cursor.execute("DELETE FROM users WHERE id = ?", (user_id,))
        
        conn.commit()
        print(f"\n✓ Successfully deleted user {user_id} and all related records.")
    except Exception as e:
        conn.rollback()
        print(f"\n✗ Error deleting user: {e}")
    finally:
        conn.close()

def backup_database():
    """Create a database backup"""
    import shutil
    from datetime import datetime
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_path = f"data/intent_network_backup_{timestamp}.db"
    
    try:
        shutil.copy2(DB_PATH, backup_path)
        print(f"\n✓ Database backed up to: {backup_path}")
    except Exception as e:
        print(f"\n✗ Error creating backup: {e}")

def main():
    """Main menu"""
    while True:
        print("\n" + "="*80)
        print(" "*25 + "KRAKEN DATABASE QUERY TOOL")
        print("="*80)
        print("\n📊 VIEW DATA:")
        print("  1. View Users")
        print("  2. View Recent Signals")
        print("  3. View Recent Interactions")
        print("  4. View User Statistics")
        print("  5. Count All Records")
        print("\n🔍 CUSTOM:")
        print("  6. Run Custom Query")
        print("\n🗑️  DELETE:")
        print("  7. Delete Signal")
        print("  8. Delete User (Cascade)")
        print("\n💾 BACKUP:")
        print("  9. Backup Database")
        print("\n  0. Exit")
        print("="*80)
        
        choice = input("\nEnter choice: ").strip()
        
        if choice == '1':
            view_users()
        elif choice == '2':
            limit = input("How many signals? (default 10): ").strip() or "10"
            try:
                view_signals(int(limit))
            except ValueError:
                print("Invalid number. Using default (10).")
                view_signals(10)
        elif choice == '3':
            limit = input("How many interactions? (default 10): ").strip() or "10"
            try:
                view_interactions(int(limit))
            except ValueError:
                print("Invalid number. Using default (10).")
                view_interactions(10)
        elif choice == '4':
            view_user_stats()
        elif choice == '5':
            count_all()
        elif choice == '6':
            custom_query()
        elif choice == '7':
            delete_signal()
        elif choice == '8':
            delete_user()
        elif choice == '9':
            backup_database()
        elif choice == '0':
            print("\n👋 Goodbye!")
            break
        else:
            print("\n❌ Invalid choice. Please try again.")
        
        input("\nPress Enter to continue...")

if __name__ == "__main__":
    print("\n🐙 Welcome to Kraken Database Query Tool!")
    print("Database:", DB_PATH)
    
    # Check if database exists
    import os
    if not os.path.exists(DB_PATH):
        print(f"\n⚠️  WARNING: Database file not found at {DB_PATH}")
        print("Make sure the backend has been run at least once to create the database.")
        sys.exit(1)
    
    main()
