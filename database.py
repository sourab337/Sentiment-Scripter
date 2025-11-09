"""
database.py - Database operations using SQLite
"""
import sqlite3
from datetime import datetime
from typing import List, Optional
from journal_entry import JournalEntry

class Database:
    """Handles SQLite database operations for the journaling app."""
    
    def __init__(self, db_name: str = "journal.db"):
        self.db_name = db_name
        self.init_database()
    
    def init_database(self):
        """Create tables if they don't exist."""
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            
            # Users table with password
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    user_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username TEXT UNIQUE NOT NULL,
                    password TEXT NOT NULL,
                    created_at TEXT NOT NULL
                )
            """)
            
            # Entries table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS entries (
                    entry_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id INTEGER NOT NULL,
                    content TEXT NOT NULL,
                    timestamp TEXT NOT NULL,
                    sentiment_score REAL,
                    mood_label TEXT,
                    mood_emoji TEXT,
                    tags TEXT,
                    FOREIGN KEY (user_id) REFERENCES users (user_id)
                )
            """)
            
            conn.commit()
    
    def create_user(self, username: str, password: str = "") -> int:
        """Create a new user and return user_id."""
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            # In production, hash the password using bcrypt or similar
            cursor.execute(
                "INSERT INTO users (username, password, created_at) VALUES (?, ?, ?)",
                (username, password, datetime.now().isoformat())
            )
            conn.commit()
            return cursor.lastrowid
    
    def get_user(self, username: str) -> Optional[int]:
        """Get user_id by username."""
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT user_id FROM users WHERE username = ?", (username,))
            result = cursor.fetchone()
            return result[0] if result else None
    
    def verify_user(self, username: str, password: str) -> Optional[int]:
        """Verify user credentials and return user_id."""
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute(
                "SELECT user_id FROM users WHERE username = ? AND password = ?",
                (username, password)
            )
            result = cursor.fetchone()
            return result[0] if result else None
    
    def save_entry(self, entry: JournalEntry) -> int:
        """Save a journal entry to database."""
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO entries (user_id, content, timestamp, sentiment_score, 
                                   mood_label, mood_emoji, tags)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (
                entry.user_id,
                entry.content,
                entry.timestamp.isoformat(),
                entry.sentiment_score,
                entry.mood_label,
                entry.mood_emoji,
                ','.join(entry.tags)
            ))
            conn.commit()
            return cursor.lastrowid
    
    def update_entry(self, entry: JournalEntry) -> bool:
        """Update an existing journal entry."""
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute("""
                UPDATE entries 
                SET content = ?, sentiment_score = ?, mood_label = ?, mood_emoji = ?, tags = ?
                WHERE entry_id = ? AND user_id = ?
            """, (
                entry.content,
                entry.sentiment_score,
                entry.mood_label,
                entry.mood_emoji,
                ','.join(entry.tags),
                entry.entry_id,
                entry.user_id
            ))
            conn.commit()
            return cursor.rowcount > 0
    
    def get_entries(self, user_id: int, limit: Optional[int] = None) -> List[JournalEntry]:
        """Get all entries for a user."""
        with sqlite3.connect(self.db_name) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            
            query = "SELECT * FROM entries WHERE user_id = ? ORDER BY timestamp DESC"
            if limit:
                query += f" LIMIT {limit}"
            
            cursor.execute(query, (user_id,))
            rows = cursor.fetchall()
            
            entries = []
            for row in rows:
                entry = JournalEntry(
                    entry_id=row['entry_id'],
                    user_id=row['user_id'],
                    content=row['content'],
                    timestamp=datetime.fromisoformat(row['timestamp'])
                )
                # Set sentiment data even if score is 0 or None
                if row['sentiment_score'] is not None:
                    entry.sentiment_score = row['sentiment_score']
                if row['mood_label']:
                    entry.mood_label = row['mood_label']
                if row['mood_emoji']:
                    entry.mood_emoji = row['mood_emoji']
                if row['tags']:
                    entry.tags = row['tags'].split(',')
                entries.append(entry)
            
            return entries
    
    def get_entries_by_date_range(self, user_id: int, start_date: datetime, 
                                   end_date: datetime) -> List[JournalEntry]:
        """Get entries within a date range."""
        with sqlite3.connect(self.db_name) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            
            cursor.execute("""
                SELECT * FROM entries 
                WHERE user_id = ? AND timestamp BETWEEN ? AND ?
                ORDER BY timestamp DESC
            """, (user_id, start_date.isoformat(), end_date.isoformat()))
            
            rows = cursor.fetchall()
            entries = []
            for row in rows:
                entry = JournalEntry(
                    entry_id=row['entry_id'],
                    user_id=row['user_id'],
                    content=row['content'],
                    timestamp=datetime.fromisoformat(row['timestamp'])
                )
                # Set sentiment data even if score is 0 or None
                if row['sentiment_score'] is not None:
                    entry.sentiment_score = row['sentiment_score']
                if row['mood_label']:
                    entry.mood_label = row['mood_label']
                if row['mood_emoji']:
                    entry.mood_emoji = row['mood_emoji']
                if row['tags']:
                    entry.tags = row['tags'].split(',')
                entries.append(entry)
            
            return entries
    
    def delete_entry(self, entry_id: int) -> bool:
        """Delete an entry by entry_id."""
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM entries WHERE entry_id = ?", (entry_id,))
            conn.commit()
            return cursor.rowcount > 0