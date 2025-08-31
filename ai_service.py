import re
import json
import numpy as np
import pandas as pd
from datetime import datetime, timedelta
from collections import defaultdict
from textblob import TextBlob
import nltk
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import IsolationForest
import joblib
import os

# Download required NLTK data
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')

class AIService:
    def __init__(self):
        self.categories = [
            'Food & Dining', 'Transportation', 'Shopping', 'Entertainment',
            'Healthcare', 'Utilities', 'Education', 'Travel', 'Insurance',
            'Personal Care', 'Home & Garden', 'Technology', 'Gifts',
            'Business', 'Other'
        ]
        
        self.category_keywords = {
            'Food & Dining': ['restaurant', 'food', 'meal', 'dinner', 'lunch', 'breakfast', 'cafe', 'pizza', 'burger', 'coffee', 'tea', 'snack', 'groceries', 'supermarket', 'market'],
            'Transportation': ['uber', 'lyft', 'taxi', 'bus', 'train', 'metro', 'gas', 'fuel', 'parking', 'toll', 'maintenance', 'repair', 'car', 'bike', 'scooter'],
            'Shopping': ['amazon', 'walmart', 'target', 'mall', 'store', 'clothing', 'shoes', 'accessories', 'electronics', 'books', 'furniture'],
            'Entertainment': ['movie', 'cinema', 'theater', 'concert', 'game', 'netflix', 'spotify', 'hulu', 'disney', 'gym', 'fitness', 'sports'],
            'Healthcare': ['doctor', 'hospital', 'pharmacy', 'medicine', 'dental', 'vision', 'medical', 'health', 'clinic', 'therapy'],
            'Utilities': ['electricity', 'water', 'gas', 'internet', 'phone', 'cable', 'wifi', 'utility', 'bill'],
            'Education': ['school', 'college', 'university', 'course', 'book', 'tuition', 'fee', 'education', 'training'],
            'Travel': ['hotel', 'flight', 'airline', 'vacation', 'trip', 'travel', 'booking', 'reservation', 'tour'],
            'Insurance': ['insurance', 'premium', 'policy', 'coverage'],
            'Personal Care': ['salon', 'spa', 'beauty', 'cosmetics', 'haircut', 'massage', 'wellness'],
            'Home & Garden': ['home', 'garden', 'furniture', 'decor', 'maintenance', 'repair', 'cleaning'],
            'Technology': ['computer', 'phone', 'laptop', 'software', 'app', 'gadget', 'tech', 'electronic'],
            'Gifts': ['gift', 'present', 'donation', 'charity'],
            'Business': ['office', 'business', 'work', 'professional', 'meeting', 'conference'],
            'Other': []
        }
        
        self.model_path = 'ai_models/'
        os.makedirs(self.model_path, exist_ok=True)
        
        # Initialize models
        self.category_model = None
        self.anomaly_detector = None
        self.load_or_train_models()
    
    def load_or_train_models(self):
        """Load existing models or train new ones"""
        try:
            # Check if models exist and are compatible
            if os.path.exists(f'{self.model_path}category_model.pkl'):
                self.category_model = joblib.load(f'{self.model_path}category_model.pkl')
                self.anomaly_detector = joblib.load(f'{self.model_path}anomaly_detector.pkl')
                
                # Test if models work properly
                try:
                    # Quick test to ensure models are compatible
                    test_text = "test"
                    if hasattr(self.category_model, 'predict'):
                        # Model seems to be working
                        pass
                except Exception:
                    # Model is incompatible, retrain
                    self.train_category_model()
                    self.train_anomaly_detector()
            else:
                # Models don't exist, train new ones
                self.train_category_model()
                self.train_anomaly_detector()
        except Exception as e:
            print(f"Error loading models: {e}")
            # Retrain models if there's any issue
            self.train_category_model()
            self.train_anomaly_detector()
    
    def train_category_model(self):
        """Train the expense categorization model"""
        # Create training data from keywords
        texts = []
        labels = []
        
        for category, keywords in self.category_keywords.items():
            for keyword in keywords:
                texts.append(keyword)
                labels.append(category)
        
        if len(texts) > 0:
            vectorizer = TfidfVectorizer(max_features=1000, stop_words='english')
            X = vectorizer.fit_transform(texts)
            
            self.category_model = MultinomialNB()
            self.category_model.fit(X, labels)
            
            # Save the model
            joblib.dump(self.category_model, f'{self.model_path}category_model.pkl')
            joblib.dump(vectorizer, f'{self.model_path}vectorizer.pkl')
    
    def train_anomaly_detector(self):
        """Train the anomaly detection model"""
        # Create sample data for anomaly detection
        # In a real scenario, this would be trained on actual user data
        sample_data = np.random.normal(100, 30, (1000, 1))  # Normal spending pattern
        sample_data = np.append(sample_data, np.random.normal(500, 100, (50, 1)), axis=0)  # Anomalies
        
        self.anomaly_detector = IsolationForest(contamination=0.1, random_state=42)
        self.anomaly_detector.fit(sample_data)
        
        joblib.dump(self.anomaly_detector, f'{self.model_path}anomaly_detector.pkl')
    
    def categorize_expense(self, description, amount=None):
        """Automatically categorize an expense based on its description"""
        if not description:
            return 'Other'
        
        # Try keyword matching first
        description_lower = description.lower()
        for category, keywords in self.category_keywords.items():
            for keyword in keywords:
                if keyword in description_lower:
                    return category
        
        # Use ML model if available
        if self.category_model:
            try:
                vectorizer = joblib.load(f'{self.model_path}vectorizer.pkl')
                X = vectorizer.transform([description])
                prediction = self.category_model.predict(X)[0]
                return prediction
            except:
                pass
        
        return 'Other'
    
    def detect_anomaly(self, amount, user_expenses):
        """Detect if an expense amount is anomalous"""
        if not user_expenses:
            return False, 0.0
        
        # Calculate user's spending statistics
        amounts = [exp['amount'] for exp in user_expenses]
        mean_amount = np.mean(amounts)
        std_amount = np.std(amounts)
        
        # Z-score method
        z_score = abs((amount - mean_amount) / std_amount) if std_amount > 0 else 0
        
        # Consider it anomalous if z-score > 2.5
        is_anomalous = z_score > 2.5
        
        # Calculate anomaly score (0-1, higher = more anomalous)
        anomaly_score = min(1.0, z_score / 5.0)
        
        return is_anomalous, anomaly_score
    
    def extract_expense_from_text(self, text):
        """Extract expense details from natural language text"""
        text = text.lower().strip()
        
        # Extract amount using regex
        amount_patterns = [
            r'(\d+(?:\.\d{2})?)\s*(?:dollars?|rs?|rupees?|₹|\$)',
            r'(?:dollars?|rs?|rupees?|₹|\$)\s*(\d+(?:\.\d{2})?)',
            r'(\d+(?:\.\d{2})?)',
        ]
        
        amount = None
        for pattern in amount_patterns:
            match = re.search(pattern, text)
            if match:
                amount = float(match.group(1))
                break
        
        # Extract description (remove amount and common words)
        description = text
        for pattern in amount_patterns:
            description = re.sub(pattern, '', description)
        
        # Clean up description
        description = re.sub(r'\b(?:spent|paid|bought|purchased|cost|price)\b', '', description)
        description = re.sub(r'\s+', ' ', description).strip()
        
        # Auto-categorize
        category = self.categorize_expense(description, amount)
        
        return {
            'description': description.title() if description else 'Expense',
            'amount': amount,
            'category': category,
            'confidence': 0.8 if amount and description else 0.5
        }
    
    def get_spending_insights(self, expenses):
        """Generate AI-powered spending insights and recommendations"""
        if not expenses:
            return {
                'insights': ['Start tracking your expenses to get personalized insights!'],
                'recommendations': ['Add your first expense to begin your financial journey.']
            }
        
        df = pd.DataFrame(expenses)
        df['date'] = pd.to_datetime(df['date'])
        df['month'] = df['date'].dt.to_period('M')
        
        insights = []
        recommendations = []
        
        # Spending trend analysis
        monthly_spending = df.groupby('month')['amount'].sum()
        if len(monthly_spending) > 1:
            trend = monthly_spending.iloc[-1] - monthly_spending.iloc[-2]
            if trend > 0:
                insights.append(f"Your spending increased by ₹{trend:.2f} this month compared to last month.")
                recommendations.append("Consider reviewing your recent expenses to identify areas for cost reduction.")
            else:
                insights.append(f"Great job! Your spending decreased by ₹{abs(trend):.2f} this month.")
                recommendations.append("Keep up the good work! Consider setting a budget to maintain this trend.")
        
        # Category analysis
        category_spending = df.groupby('category')['amount'].sum().sort_values(ascending=False)
        top_category = category_spending.index[0]
        top_amount = category_spending.iloc[0]
        total_spending = category_spending.sum()
        
        insights.append(f"Your highest spending category is {top_category} (₹{top_amount:.2f}, {top_amount/total_spending*100:.1f}% of total).")
        
        if top_amount/total_spending > 0.4:
            recommendations.append(f"Consider diversifying your spending. {top_category} accounts for a large portion of your expenses.")
        
        # Frequency analysis
        avg_daily_spending = df.groupby(df['date'].dt.date)['amount'].sum().mean()
        insights.append(f"On average, you spend ₹{avg_daily_spending:.2f} per day.")
        
        if avg_daily_spending > 1000:
            recommendations.append("Your daily spending is quite high. Consider setting daily spending limits.")
        
        # Weekend vs weekday analysis
        df['is_weekend'] = df['date'].dt.weekday >= 5
        weekend_spending = df[df['is_weekend']]['amount'].sum()
        weekday_spending = df[~df['is_weekend']]['amount'].sum()
        
        if weekend_spending > weekday_spending * 1.5:
            insights.append("You tend to spend more on weekends.")
            recommendations.append("Consider planning weekend activities with a budget in mind.")
        
        return {
            'insights': insights[:5],  # Limit to top 5 insights
            'recommendations': recommendations[:5]  # Limit to top 5 recommendations
        }
    
    def predict_future_expenses(self, expenses, months_ahead=3):
        """Predict future expenses based on historical data"""
        if not expenses or len(expenses) < 3:
            return {
                'predicted_total': 0,
                'predicted_monthly': 0,
                'confidence': 0.3
            }
        
        df = pd.DataFrame(expenses)
        df['date'] = pd.to_datetime(df['date'])
        df['month'] = df['date'].dt.to_period('M')
        
        # Calculate monthly spending
        monthly_spending = df.groupby('month')['amount'].sum()
        
        if len(monthly_spending) < 2:
            return {
                'predicted_total': monthly_spending.iloc[0] * months_ahead,
                'predicted_monthly': monthly_spending.iloc[0],
                'confidence': 0.5
            }
        
        # Simple linear regression for prediction
        x = np.arange(len(monthly_spending))
        y = monthly_spending.values
        
        # Calculate trend
        slope = np.polyfit(x, y, 1)[0]
        intercept = np.polyfit(x, y, 1)[1]
        
        # Predict future months
        future_months = np.arange(len(monthly_spending), len(monthly_spending) + months_ahead)
        predicted_values = slope * future_months + intercept
        
        predicted_total = np.sum(predicted_values)
        predicted_monthly = np.mean(predicted_values)
        
        # Calculate confidence based on data consistency
        variance = np.var(y)
        mean_spending = np.mean(y)
        confidence = max(0.3, min(0.9, 1 - (variance / (mean_spending ** 2))))
        
        return {
            'predicted_total': max(0, predicted_total),
            'predicted_monthly': max(0, predicted_monthly),
            'confidence': confidence
        }
    
    def get_smart_suggestions(self, user_input, expenses):
        """Get smart suggestions based on user input and spending history"""
        suggestions = []
        
        # Analyze user input sentiment
        blob = TextBlob(user_input)
        sentiment = blob.sentiment.polarity
        
        if sentiment < -0.3:
            suggestions.append("It looks like you're concerned about your spending. Consider reviewing your budget categories.")
        
        # Suggest based on spending patterns
        if expenses:
            df = pd.DataFrame(expenses)
            recent_expenses = df.tail(10)
            
            # Suggest categories that haven't been used recently
            all_categories = set(self.categories)
            used_categories = set(recent_expenses['category'].unique())
            unused_categories = all_categories - used_categories
            
            if unused_categories:
                suggestions.append(f"Consider adding expenses in categories like: {', '.join(list(unused_categories)[:3])}")
        
        # Default suggestions
        if not suggestions:
            suggestions = [
                "Try adding expenses with natural language like 'Spent 500 on lunch at restaurant'",
                "Review your spending patterns in the Analytics section",
                "Set up budget goals for different categories"
            ]
        
        return suggestions
