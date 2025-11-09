"""
report_generator.py - Scientific & professional mood reports with plotting
Compatible with JournalEntry class with sentiment_score, mood_label, mood_emoji
"""

import matplotlib.pyplot as plt
from datetime import datetime, timedelta
from typing import List, Dict
from collections import Counter
import numpy as np

try:
    from scipy.stats import linregress
    USE_SCIPY = True
except ImportError:
    USE_SCIPY = False

from journal_entry import JournalEntry

plt.rcParams['font.family'] = 'DejaVu Sans'
plt.rcParams['font.size'] = 12

class ReportGenerator:
    """Scientific & professional mood reports with MHI, trend, streak, variability, and plotting."""

    def __init__(self):
        self.mood_colors = {
            'positive': '#28a745',
            'neutral': '#ffc107',
            'negative': '#dc3545',
        }

    # ---------------------- Period Filtering ---------------------- #
    def filter_entries_by_period(self, entries: List[JournalEntry], period: str) -> List[JournalEntry]:
        if period == 'all':
            return entries
        end_date = datetime.now()
        periods = {
            '3days': 3,
            'week': 7,
            '15days': 15,
            'month': 30
        }
        start_date = end_date - timedelta(days=periods.get(period, 7))
        return [e for e in entries if start_date <= e.timestamp <= end_date]

    # ---------------------- MHI Calculation ---------------------- #
    def calculate_mhi(self, entries: List[JournalEntry], period_days: int) -> Dict:
        filtered = [e for e in entries if e.timestamp >= datetime.now() - timedelta(days=period_days)]
        if not filtered:
            return {
                "MHI": 0,
                "status": "No Data",
                "trend": "N/A",
                "advice": "No journal entries in this period."
            }

        sentiments = [e.sentiment_score for e in filtered if e.sentiment_score is not None]
        if not sentiments:
            avg_sentiment = 0
            variability = 0
        else:
            avg_sentiment = np.mean(sentiments)
            variability = np.std(sentiments)

        # Streak calculation
        dates = sorted({e.timestamp.date() for e in filtered})
        streak = 1
        max_streak = 1
        for i in range(1, len(dates)):
            if (dates[i] - dates[i-1]).days == 1:
                streak += 1
                max_streak = max(max_streak, streak)
            else:
                streak = 1
        streak_score = max_streak / period_days

        # Trend calculation
        if len(sentiments) > 1:
            x = np.arange(len(sentiments))
            y = np.array(sentiments)
            if USE_SCIPY:
                slope, _, _, _, _ = linregress(x, y)
            else:
                slope = np.polyfit(x, y, 1)[0]
            trend = "Improving" if slope > 0.05 else "Declining" if slope < -0.05 else "Stable"
        else:
            trend = "Stable"

        # Weighted MHI
        w1, w2, w3 = 0.5, 0.3, 0.2
        MHI = w1 * avg_sentiment - w2 * variability + w3 * streak_score

        # Status
        if MHI >= 0.5:
            status = "Excellent"
            advice = "Mood is stable and positive. Keep up your healthy habits."
        elif MHI >= 0.2:
            status = "Good"
            advice = "Mood is generally positive. Maintain consistency and monitor stressors."
        elif MHI >= 0:
            status = "Fair"
            advice = "Mood fluctuates. Consider mindfulness, journaling, or light exercise."
        else:
            status = "Needs Attention"
            advice = "Mood shows significant negative trends. Prioritize self-care and connect with supportive people."

        return {
            "MHI": round(MHI, 2),
            "status": status,
            "trend": trend,
            "advice": advice,
            "avg_sentiment": round(avg_sentiment, 2),
            "variability": round(variability, 2),
            "streak_score": round(streak_score, 2),
            "total_entries": len(filtered)
        }

    # ---------------------- Mood Summary ---------------------- #
    def _calculate_streak(self, entries: List[JournalEntry]) -> int:
        if not entries: 
            return 0
        dates = sorted([e.timestamp.date() for e in entries], reverse=True)
        streak = 1
        for i in range(len(dates) - 1):
            if dates[i] - dates[i+1] == timedelta(days=1):
                streak += 1
            else:
                break
        return streak

    def generate_mood_summary(self, entries: List[JournalEntry]) -> Dict:
        if not entries:
            return {
                'total_entries': 0,
                'average_sentiment': 0,
                'mood_distribution': {},
                'most_common_mood': None,
                'streak': 0,
                'date_range': "N/A",
                'highest_score': 0.0,
                'lowest_score': 0.0,
                'insights': ["No entries available for meaningful analysis."],
                'recommendations': ["Start journaling today!"]
            }
        
        sentiments = [e.sentiment_score for e in entries if e.sentiment_score is not None]
        moods = [e.mood_label for e in entries if e.mood_label]

        avg_sentiment = sum(sentiments)/len(sentiments) if sentiments else 0
        mood_counts = Counter(moods)
        most_common = mood_counts.most_common(1)[0] if mood_counts else (None, 0)
        
        # Insights and recommendations
        insights = []
        recommendations = []
        total = len(entries)

        # Insights logic
        if avg_sentiment > 0.5:
            insights.append("Your mood has been highly positive! You are in excellent form. 🎉")
        elif avg_sentiment > 0.1:
            insights.append("Your mood is predominantly positive. Keep nurturing these healthy habits. 👍")
        elif avg_sentiment < -0.5:
            insights.append("Your mood is currently on a severe downturn. Prioritizing mental health is crucial now. 😥")
        elif avg_sentiment < -0.1:
            insights.append("You are navigating a somewhat challenging period. Focus on self-care and stress reduction. 😟")
        else:
            insights.append("Your mood appears stable and neutral. Consistent journaling will help reveal clearer long-term patterns. 😌")
        
        if total >= 7:
            insights.append(f"Excellent consistency! You have recorded {total} entries, demonstrating great commitment. 📝")

        # Recommendations logic
        if avg_sentiment < 0:
            recommendations.append("Dedicate time to journal about at least one positive experience each day.")
            recommendations.append("Incorporate meditation or mindfulness practices to enhance focus and calm.")
            recommendations.append("Reach out to a trusted friend or loved one for support and emotional comfort.")
            recommendations.append("Consider seeking guidance from a professional counselor if challenges persist.")
        elif avg_sentiment > 0.5:
            recommendations.append("Write down the positive aspects of your life in a 'Gratitude Journal'.")
            recommendations.append("Share your positive energy and habits with others to encourage them.")
        else:
            recommendations.append("Establish a consistent daily routine for journaling to build a strong habit.")
            recommendations.append("Try to write more deeply about the context behind your emotional states.")

        # Streak calculation
        streak = self._calculate_streak(entries)

        # Date range, highest/lowest scores
        if entries:
            dates = [e.timestamp for e in entries]
            date_range = f"{min(dates).strftime('%Y-%m-%d')} to {max(dates).strftime('%Y-%m-%d')}"
        else:
            date_range = "N/A"
            
        highest_score = max(sentiments) if sentiments else 0.0
        lowest_score = min(sentiments) if sentiments else 0.0

        return {
            'total_entries': len(entries),
            'average_sentiment': round(avg_sentiment, 3),
            'mood_distribution': dict(mood_counts),
            'most_common_mood': most_common[0],
            'streak': streak,
            'date_range': date_range,
            'highest_score': round(highest_score, 3),
            'lowest_score': round(lowest_score, 3),
            'insights': insights,
            'recommendations': recommendations
        }
        
    # ---------------------- Plot Mood Trends (Fixed) ---------------------- #
    def plot_mood_trends(self, entries: List[JournalEntry], days: int = None, save_path: str = None):
        """Plot mood trends over time with daily aggregation."""
        if not entries:
            print("No entries to plot.")
            return
        
        # Filter by days if specified
        if days:
            cutoff_date = datetime.now() - timedelta(days=days)
            filtered = [e for e in entries if e.timestamp >= cutoff_date]
        else:
            filtered = entries
        
        if not filtered:
            print(f"No entries found in the last {days} days.")
            return
        
        # Aggregate sentiments by date
        daily_data = {}
        for entry in filtered:
            date_key = entry.timestamp.date()
            if date_key not in daily_data:
                daily_data[date_key] = []
            if entry.sentiment_score is not None:
                daily_data[date_key].append(entry.sentiment_score)
        
        dates = sorted(daily_data.keys())
        avg_sentiments = [np.mean(daily_data[d]) for d in dates]

        if not dates:
            print("No valid sentiment data to plot.")
            return 

        plt.figure(figsize=(12, 6))
        
        # Plot the daily average sentiment
        plt.plot(dates, avg_sentiments, marker='o', linewidth=2.5, markersize=7, 
                color='#2c5aa0', label='Daily Avg Sentiment')
        plt.axhline(y=0, color='gray', linestyle='--', alpha=0.7, label='Neutral (0.0)')
        
        # Fill area for better visualization
        for i in range(len(dates)):
            color = self.mood_colors['positive'] if avg_sentiments[i] > 0 else self.mood_colors['negative']
            plt.axvspan(dates[i] - timedelta(hours=12), dates[i] + timedelta(hours=12), 
                        facecolor=color, alpha=0.1)

        # Labels and Title
        period_text = f'Last {days} Days' if days else 'All Time'
        plt.title(f'Daily Mood Trend ({period_text})', fontsize=16, fontweight='bold')
        plt.xlabel('Date', fontsize=12)
        plt.ylabel('Average Sentiment Score', fontsize=12)
        
        # Ticks and Grid
        plt.xticks(rotation=45, ha='right', fontsize=10)
        plt.yticks(np.arange(-1.0, 1.1, 0.2), fontsize=10)
        plt.grid(axis='y', linestyle=':', alpha=0.6)
        plt.legend()
        plt.tight_layout()

        if save_path:
            plt.savefig(save_path)
            print(f"Graph saved to {save_path}")
        else:
            plt.show()
        plt.close()

    # ---------------------- Plot Mood Distribution ---------------------- #
    def plot_mood_distribution(self, entries: List[JournalEntry], save_path: str = None):
        """Plot pie chart of mood distribution."""
        if not entries:
            print("No entries to plot.")
            return
            
        moods = [e.mood_label for e in entries if e.mood_label]
        if not moods:
            print("No mood labels found in entries.")
            return

        # Simplify mood labels
        simplified = []
        for m in moods:
            if 'positive' in m.lower():
                simplified.append('Positive')
            elif 'negative' in m.lower():
                simplified.append('Negative')
            else:
                simplified.append('Neutral')

        counts = Counter(simplified)
        labels = list(counts.keys())
        sizes = list(counts.values())
        colors = [self.mood_colors[k.lower()] for k in labels]
        
        plt.figure(figsize=(8, 8))
        plt.pie(
            sizes, labels=labels, colors=colors, autopct='%1.1f%%',
            startangle=90, textprops={'fontsize': 12, 'fontweight': 'bold'},
            wedgeprops={'edgecolor': 'white', 'linewidth': 2}
        )
        
        # Determine period for title
        period = "All Time"
        if entries:
            dates = [e.timestamp.date() for e in entries]
            if len(set(dates)) > 1:
                period = f"({min(dates).strftime('%Y-%m-%d')} to {max(dates).strftime('%Y-%m-%d')})"

        plt.title(f'Mood Distribution {period}', fontsize=16, fontweight='bold')
        plt.axis('equal')
        plt.tight_layout()

        if save_path:
            plt.savefig(save_path)
            print(f"Graph saved to {save_path}")
        else:
            plt.show()
        plt.close()

    # ---------------------- Plot Weekly Comparison ---------------------- #
    def plot_weekly_comparison(self, entries: List[JournalEntry], save_path: str = None):
        """Plot average mood by day of week."""
        if not entries:
            print("No entries to plot.")
            return

        # Map entries to day of week (Monday=0, Sunday=6)
        daily_sentiments = {i: [] for i in range(7)}
        for entry in entries:
            day_of_week = entry.timestamp.weekday()
            if entry.sentiment_score is not None:
                daily_sentiments[day_of_week].append(entry.sentiment_score)

        # Calculate average sentiment for each day
        day_names = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
        avg_sentiments = [np.mean(daily_sentiments[i]) if daily_sentiments[i] else 0 
                          for i in range(7)]
        
        # Calculate standard deviation (variability)
        variability = [np.std(daily_sentiments[i]) if daily_sentiments[i] and len(daily_sentiments[i]) > 1 else 0 
                       for i in range(7)]
        
        # Determine color based on average sentiment
        colors = ['#28a745' if s > 0.1 else '#ffc107' if s >= -0.1 else '#dc3545' 
                  for s in avg_sentiments]

        plt.figure(figsize=(10, 6))
        # Use error bars for variability
        plt.bar(day_names, avg_sentiments, yerr=variability, capsize=5, 
               color=colors, alpha=0.8, edgecolor='black', linewidth=1.5)
        
        plt.axhline(0, color='gray', linestyle='--', linewidth=1)
        
        plt.title('Average Mood by Day of Week', fontsize=16, fontweight='bold')
        plt.xlabel('Day of Week', fontsize=12)
        plt.ylabel('Average Sentiment Score', fontsize=12)
        plt.ylim(-1.0, 1.0)
        plt.grid(axis='y', linestyle=':', alpha=0.6)
        plt.tight_layout()

        if save_path:
            plt.savefig(save_path)
            print(f"Graph saved to {save_path}")
        else:
            plt.show()
        plt.close()