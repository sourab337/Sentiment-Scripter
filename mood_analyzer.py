"""
mood_analyzer.py - Sentiment analysis using TextBlob and VADER
"""
from textblob import TextBlob
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
from typing import Tuple

class MoodAnalyzer:
    """Analyzes sentiment and mood from journal entries using NLP."""
    
    def __init__(self):
        self.vader = SentimentIntensityAnalyzer()
        self.mood_thresholds = {
            'very_positive': 0.5,
            'positive': 0.1,
            'neutral': -0.1,
            'negative': -0.5
        }
        self.mood_emojis = {
            'very_positive': '😄',
            'positive': '🙂',
            'neutral': '😐',
            'negative': '😔',
            'very_negative': '😢'
        }
    
    def analyze_with_textblob(self, text: str) -> Tuple[float, str]:
        """Analyze sentiment using TextBlob (returns polarity -1 to 1)."""
        blob = TextBlob(text)
        polarity = blob.sentiment.polarity
        return polarity, self._get_mood_label(polarity)
    
    def analyze_with_vader(self, text: str) -> Tuple[float, str]:
        """Analyze sentiment using VADER (compound score -1 to 1)."""
        scores = self.vader.polarity_scores(text)
        compound = scores['compound']
        return compound, self._get_mood_label(compound)
    
    def analyze_hybrid(self, text: str) -> Tuple[float, str, str]:
        """
        Combine both TextBlob and VADER for more robust analysis.
        Returns: (average_score, mood_label, mood_emoji)
        """
        tb_score, _ = self.analyze_with_textblob(text)
        vader_score, _ = self.analyze_with_vader(text)
        
        # Weight VADER slightly more as it's better for social media-style text
        avg_score = (tb_score * 0.4 + vader_score * 0.6)
        mood_label = self._get_mood_label(avg_score)
        mood_emoji = self._get_mood_emoji(avg_score)
        
        return avg_score, mood_label, mood_emoji
    
    def _get_mood_label(self, score: float) -> str:
        """Convert sentiment score to mood label."""
        if score >= self.mood_thresholds['very_positive']:
            return 'very_positive'
        elif score >= self.mood_thresholds['positive']:
            return 'positive'
        elif score >= self.mood_thresholds['neutral']:
            return 'neutral'
        elif score >= self.mood_thresholds['negative']:
            return 'negative'
        else:
            return 'very_negative'
    
    def _get_mood_emoji(self, score: float) -> str:
        """Convert sentiment score to emoji."""
        label = self._get_mood_label(score)
        return self.mood_emojis[label]
    
    def suggest_positive_habits(self, mood_label: str, recent_entries) -> list:
        """Suggest habits based on current mood and patterns."""
        suggestions = []
        
        if mood_label in ['negative', 'very_negative']:
            suggestions.extend([
                "💪 Try a 10-minute walk outside",
                "📝 Write down 3 things you're grateful for",
                "🎵 Listen to your favorite uplifting music",
                "🧘 Practice 5 minutes of deep breathing",
                "📞 Call a friend or family member"
            ])
        elif mood_label == 'neutral':
            suggestions.extend([
                "🎯 Set a small achievable goal for today",
                "📚 Read something inspiring",
                "🏃 Do a quick exercise session",
                "🎨 Try a creative activity"
            ])
        else:
            suggestions.extend([
                "✨ Share your positive energy with others",
                "📝 Reflect on what made today great",
                "🎉 Celebrate your wins, big or small"
            ])
        
        return suggestions[:3]
        