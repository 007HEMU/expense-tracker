from mongoengine import Document, StringField, FloatField, DateTimeField, BooleanField, ReferenceField, ListField, IntField
from datetime import datetime
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash

class User(Document, UserMixin):
    meta = {'collection': 'users'}
    
    username = StringField(required=True, unique=True, max_length=80)
    email = StringField(required=True, unique=True, max_length=120)
    password_hash = StringField(max_length=120)  # Nullable for Google OAuth
    google_id = StringField(max_length=100, unique=True, sparse=True)
    created_at = DateTimeField(default=datetime.utcnow)
    monthly_budget = FloatField(default=50000)  # Default budget in INR
    theme_preference = StringField(default='light', max_length=10)  # light/dark
    notification_enabled = BooleanField(default=True)
    
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)
    
    def get_id(self):
        return str(self.id)

class Expense(Document):
    meta = {'collection': 'expenses'}
    
    description = StringField(required=True, max_length=200)
    amount = FloatField(required=True)
    category = StringField(required=True, max_length=50)
    date = DateTimeField(default=datetime.utcnow)
    user = ReferenceField(User, required=True)
    receipt_path = StringField(max_length=255)
    is_recurring = BooleanField(default=False)
    recurring_expense = ReferenceField('RecurringExpense')
    
    def to_dict(self):
        return {
            'id': str(self.id),
            'description': self.description,
            'amount': self.amount,
            'category': self.category,
            'date': self.date.strftime('%Y-%m-%d %H:%M:%S'),
            'receipt_path': self.receipt_path,
            'is_recurring': self.is_recurring
        }

class RecurringExpense(Document):
    meta = {'collection': 'recurring_expenses'}
    
    description = StringField(required=True, max_length=200)
    amount = FloatField(required=True)
    category = StringField(required=True, max_length=50)
    frequency = StringField(required=True, max_length=20)  # daily, weekly, monthly, yearly
    start_date = DateTimeField(default=datetime.utcnow)
    end_date = DateTimeField()
    is_active = BooleanField(default=True)
    user = ReferenceField(User, required=True)
    last_generated = DateTimeField()

class Budget(Document):
    meta = {'collection': 'budgets'}
    
    category = StringField(required=True, max_length=50)
    amount = FloatField(required=True)
    month = StringField(required=True, max_length=7)  # YYYY-MM format
    user = ReferenceField(User, required=True)

class Notification(Document):
    meta = {'collection': 'notifications'}
    
    title = StringField(required=True, max_length=100)
    message = StringField(required=True, max_length=500)
    type = StringField(required=True, max_length=20)  # info, warning, error, success
    user = ReferenceField(User, required=True)
    created_at = DateTimeField(default=datetime.utcnow)
    is_read = BooleanField(default=False)
    action_url = StringField(max_length=200)
    
    def to_dict(self):
        return {
            'id': str(self.id),
            'title': self.title,
            'message': self.message,
            'type': self.type,
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M:%S'),
            'is_read': self.is_read,
            'action_url': self.action_url
        }
