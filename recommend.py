"""
recommend.py - User class and journal prompts
"""
from typing import List, Optional
import random
from journal_entry import JournalEntry
from datetime import datetime, timedelta


class User:
    """Represents a user with their journal entries and preferences."""
    
    def __init__(self, user_id: int, username: str):
        self.user_id = user_id
        self.username = username
        self.entries: List[JournalEntry] = []
        self.preferences = {
            'reminder_time': None,
            'goal_entries_per_week': 7,
            'favorite_prompts': []
        }
    
    def add_entry(self, entry: JournalEntry) -> None:
        """Add an entry to user's journal."""
        self.entries.append(entry)
    
    def get_recent_entries(self, days: int = 7) -> List[JournalEntry]:
        """Get entries from the last N days."""
        cutoff = datetime.now() - timedelta(days=days)
        return [e for e in self.entries if e.timestamp >= cutoff]
    
    def get_average_sentiment(self, days: int = 7) -> float:
        """Calculate average sentiment for recent entries."""
        recent = self.get_recent_entries(days)
        if not recent:
            return 0.0
            
        sentiments = [e.sentiment_score for e in recent if e.sentiment_score is not None]
        if not sentiments:
            return 0.0
            
        return sum(sentiments) / len(sentiments)
    
    def get_entry_frequency(self) -> float:
        """Calculate entries per week."""
        if not self.entries:
            return 0.0
        
        oldest = min(e.timestamp for e in self.entries)
        days_span = (datetime.now() - oldest).days + 1
        weeks = max(days_span / 7, 1)  # Ensure at least 1 week to avoid division by zero
        
        return len(self.entries) / weeks
    
    def get_mood_trend(self, days: int = 7) -> str:
        """Get trend of mood over recent period."""
        recent = self.get_recent_entries(days)
        if len(recent) < 2:
            return "insufficient_data"
        
        sentiments = [e.sentiment_score for e in recent if e.sentiment_score is not None]
        if len(sentiments) < 2:
            return "insufficient_data"
        
        # Simple trend calculation
        first_half = sentiments[:len(sentiments)//2]
        second_half = sentiments[len(sentiments)//2:]
        
        avg_first = sum(first_half) / len(first_half)
        avg_second = sum(second_half) / len(second_half)
        
        if avg_second > avg_first + 0.1:
            return "improving"
        elif avg_second < avg_first - 0.1:
            return "declining"
        else:
            return "stable"
    
    def __str__(self) -> str:
        return f"User: {self.username} ({len(self.entries)} entries)"


class JournalPrompts:
    """Provides journaling prompts based on mood and patterns."""
    
    PROMPTS = {
        'reflection': [
            "What made you smile today?",
            "What challenged you today, and how did you respond?",
            "What are you grateful for right now?",
            "What did you learn about yourself today?",
            "What would you like to improve tomorrow?"
        ],
        'positive': [
            "What accomplishment are you proud of today?",
            "Who made a positive impact on your day?",
            "What's something beautiful you noticed today?",
            "What are you looking forward to?",
            "What strength did you show today?"
        ],
        'negative': [
            "What emotions are you feeling right now?",
            "What support do you need at this moment?",
            "What's one small thing that could make tomorrow better?",
            "What would you tell a friend feeling the same way?",
            "What have you overcome in the past that was similar?"
        ],
        'neutral': [
            "What's on your mind today?",
            "Describe your day in three words.",
            "What routine brought you comfort today?",
            "What would you like to focus on this week?",
            "What's something you're curious about?"
        ],
        'goal_oriented': [
            "What progress did you make toward your goals today?",
            "What's one step you can take tomorrow toward your dreams?",
            "How do your current actions align with your long-term vision?",
            "What obstacles are preventing you from progressing, and how can you address them?"
        ]
    }
    
    @classmethod
    def get_prompt(cls, mood_label: str = 'neutral', user: Optional[User] = None) -> str:
        """Get a contextual prompt based on mood and user patterns."""
        # Determine prompt category based on mood
        if mood_label in ['very_positive', 'positive']:
            category = 'positive'
        elif mood_label in ['negative', 'very_negative']:
            category = 'negative'
        else:
            category = 'neutral'
        
        # Consider user patterns for more personalized prompts
        if user:
            trend = user.get_mood_trend()
            entry_frequency = user.get_entry_frequency()
            
            # Suggest reflection prompts for inconsistent journalers
            if entry_frequency < 3 and random.random() < 0.7:
                category = 'reflection'
            # Suggest goal-oriented prompts for consistent journalers in stable mood
            elif entry_frequency >= 5 and trend == 'stable' and random.random() < 0.6:
                category = 'goal_oriented'
        
        return random.choice(cls.PROMPTS[category])
    
    @classmethod
    def get_daily_prompt(cls) -> str:
        """Get a general reflection prompt for the day."""
        all_prompts = cls.PROMPTS['reflection'] + cls.PROMPTS['neutral']
        return random.choice(all_prompts)
    
    @classmethod
    def get_prompts_by_category(cls, category: str, count: int = 3) -> List[str]:
        """Get multiple prompts from a specific category."""
        if category not in cls.PROMPTS:
            raise ValueError(f"Invalid category: {category}")
        
        available_prompts = cls.PROMPTS[category].copy()
        random.shuffle(available_prompts)
        return available_prompts[:count]