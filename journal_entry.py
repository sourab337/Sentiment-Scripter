"""
journal_entry.py - JournalEntry class definition
"""
from datetime import datetime
from typing import List, Optional

class JournalEntry:
    """Represents a single journal entry with content and metadata."""
    
    def __init__(self, entry_id: int, user_id: int, content: str, 
                 timestamp: Optional[datetime] = None):
        self.entry_id = entry_id
        self.user_id = user_id
        self.content = content
        self.timestamp = timestamp or datetime.now()
        self.sentiment_score: Optional[float] = None
        self.mood_label: Optional[str] = None
        self.mood_emoji: Optional[str] = None
        self.tags: List[str] = []
    
    def set_sentiment(self, score: float, label: str, emoji: str):
        """Set sentiment analysis results for this entry."""
        self.sentiment_score = score
        self.mood_label = label
        self.mood_emoji = emoji
    
    def add_tag(self, tag: str):
        """Add a tag to this entry."""
        if tag not in self.tags:
            self.tags.append(tag)
    
    def __str__(self) -> str:
        return f"[{self.timestamp.strftime('%Y-%m-%d %H:%M')}] {self.mood_emoji or ''} {self.content[:50]}..."
    
    def to_dict(self) -> dict:
        """Convert entry to dictionary for storage."""
        return {
            'entry_id': self.entry_id,
            'user_id': self.user_id,
            'content': self.content,
            'timestamp': self.timestamp.isoformat(),
            'sentiment_score': self.sentiment_score,
            'mood_label': self.mood_label,
            'mood_emoji': self.mood_emoji,
            'tags': ','.join(self.tags)
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> 'JournalEntry':
        """Create entry from dictionary."""
        entry = cls(
            entry_id=data['entry_id'],
            user_id=data['user_id'],
            content=data['content'],
            timestamp=datetime.fromisoformat(data['timestamp'])
        )
        if data.get('sentiment_score'):
            entry.sentiment_score = data['sentiment_score']
            entry.mood_label = data['mood_label']
            entry.mood_emoji = data['mood_emoji']
        if data.get('tags'):
            entry.tags = data['tags'].split(',')
        return entry