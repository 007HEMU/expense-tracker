#!/usr/bin/env python3
"""
Migration Script: SQLite to MongoDB
Migrates existing SQLite data to MongoDB for the Expense Tracker application
"""

import os
import sys
from datetime import datetime
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from mongoengine import connect, disconnect
from werkzeug.security import generate_password_hash

# Import the new MongoDB models
from models import User, Expense, RecurringExpense, Budget, Notification
from config import Config

def check_sqlite_database():
    """Check if SQLite database exists"""
    sqlite_path = os.path.join('instance', 'expenses.db')
    if not os.path.exists(sqlite_path):
        print("❌ SQLite database not found at instance/expenses.db")
        return False
    return True

def connect_sqlite():
    """Connect to SQLite database"""
    try:
        engine = create_engine('sqlite:///instance/expenses.db')
        Session = sessionmaker(bind=engine)
        return Session()
    except Exception as e:
        print(f"❌ Error connecting to SQLite: {e}")
        return None

def connect_mongodb():
    """Connect to MongoDB"""
    try:
        connect(host=Config.MONGODB_URI)
        print("✅ Connected to MongoDB")
        return True
    except Exception as e:
        print(f"❌ Error connecting to MongoDB: {e}")
        return False

def migrate_users(session):
    """Migrate users from SQLite to MongoDB"""
    print("🔄 Migrating users...")
    
    try:
        # Get all users from SQLite
        result = session.execute(text("SELECT * FROM user"))
        users = result.fetchall()
        
        migrated_count = 0
        for user_data in users:
            # Check if user already exists in MongoDB
            existing_user = User.objects(username=user_data.username).first()
            if existing_user:
                print(f"⚠️  User '{user_data.username}' already exists, skipping...")
                continue
            
            # Create new user in MongoDB
            new_user = User(
                username=user_data.username,
                email=user_data.email,
                password_hash=user_data.password_hash,
                google_id=user_data.google_id,
                created_at=user_data.created_at,
                monthly_budget=user_data.monthly_budget,
                theme_preference=user_data.theme_preference,
                notification_enabled=user_data.notification_enabled
            )
            new_user.save()
            migrated_count += 1
            print(f"✅ Migrated user: {user_data.username}")
        
        print(f"✅ Migrated {migrated_count} users")
        return migrated_count
        
    except Exception as e:
        print(f"❌ Error migrating users: {e}")
        return 0

def migrate_expenses(session):
    """Migrate expenses from SQLite to MongoDB"""
    print("🔄 Migrating expenses...")
    
    try:
        # Get all expenses from SQLite
        result = session.execute(text("SELECT * FROM expense"))
        expenses = result.fetchall()
        
        migrated_count = 0
        for expense_data in expenses:
            # Find the corresponding user in MongoDB
            user = User.objects(id=expense_data.user_id).first()
            if not user:
                print(f"⚠️  User with ID {expense_data.user_id} not found, skipping expense...")
                continue
            
            # Create new expense in MongoDB
            new_expense = Expense(
                description=expense_data.description,
                amount=expense_data.amount,
                category=expense_data.category,
                date=expense_data.date,
                user=user,
                receipt_path=expense_data.receipt_path,
                is_recurring=expense_data.is_recurring
            )
            new_expense.save()
            migrated_count += 1
        
        print(f"✅ Migrated {migrated_count} expenses")
        return migrated_count
        
    except Exception as e:
        print(f"❌ Error migrating expenses: {e}")
        return 0

def migrate_recurring_expenses(session):
    """Migrate recurring expenses from SQLite to MongoDB"""
    print("🔄 Migrating recurring expenses...")
    
    try:
        # Get all recurring expenses from SQLite
        result = session.execute(text("SELECT * FROM recurring_expense"))
        recurring_expenses = result.fetchall()
        
        migrated_count = 0
        for expense_data in recurring_expenses:
            # Find the corresponding user in MongoDB
            user = User.objects(id=expense_data.user_id).first()
            if not user:
                print(f"⚠️  User with ID {expense_data.user_id} not found, skipping recurring expense...")
                continue
            
            # Create new recurring expense in MongoDB
            new_recurring_expense = RecurringExpense(
                description=expense_data.description,
                amount=expense_data.amount,
                category=expense_data.category,
                frequency=expense_data.frequency,
                start_date=expense_data.start_date,
                end_date=expense_data.end_date,
                is_active=expense_data.is_active,
                user=user,
                last_generated=expense_data.last_generated
            )
            new_recurring_expense.save()
            migrated_count += 1
        
        print(f"✅ Migrated {migrated_count} recurring expenses")
        return migrated_count
        
    except Exception as e:
        print(f"❌ Error migrating recurring expenses: {e}")
        return 0

def migrate_budgets(session):
    """Migrate budgets from SQLite to MongoDB"""
    print("🔄 Migrating budgets...")
    
    try:
        # Get all budgets from SQLite
        result = session.execute(text("SELECT * FROM budget"))
        budgets = result.fetchall()
        
        migrated_count = 0
        for budget_data in budgets:
            # Find the corresponding user in MongoDB
            user = User.objects(id=budget_data.user_id).first()
            if not user:
                print(f"⚠️  User with ID {budget_data.user_id} not found, skipping budget...")
                continue
            
            # Create new budget in MongoDB
            new_budget = Budget(
                category=budget_data.category,
                amount=budget_data.amount,
                month=budget_data.month,
                user=user
            )
            new_budget.save()
            migrated_count += 1
        
        print(f"✅ Migrated {migrated_count} budgets")
        return migrated_count
        
    except Exception as e:
        print(f"❌ Error migrating budgets: {e}")
        return 0

def migrate_notifications(session):
    """Migrate notifications from SQLite to MongoDB"""
    print("🔄 Migrating notifications...")
    
    try:
        # Get all notifications from SQLite
        result = session.execute(text("SELECT * FROM notification"))
        notifications = result.fetchall()
        
        migrated_count = 0
        for notification_data in notifications:
            # Find the corresponding user in MongoDB
            user = User.objects(id=notification_data.user_id).first()
            if not user:
                print(f"⚠️  User with ID {notification_data.user_id} not found, skipping notification...")
                continue
            
            # Create new notification in MongoDB
            new_notification = Notification(
                title=notification_data.title,
                message=notification_data.message,
                type=notification_data.type,
                user=user,
                created_at=notification_data.created_at,
                is_read=notification_data.is_read
            )
            new_notification.save()
            migrated_count += 1
        
        print(f"✅ Migrated {migrated_count} notifications")
        return migrated_count
        
    except Exception as e:
        print(f"❌ Error migrating notifications: {e}")
        return 0

def main():
    """Main migration function"""
    print("🔄 SQLite to MongoDB Migration Tool")
    print("=" * 50)
    
    # Check if SQLite database exists
    if not check_sqlite_database():
        print("❌ No SQLite database found to migrate")
        return
    
    # Connect to SQLite
    print("📊 Connecting to SQLite database...")
    session = connect_sqlite()
    if not session:
        return
    
    # Connect to MongoDB
    print("🗄️  Connecting to MongoDB...")
    if not connect_mongodb():
        return
    
    try:
        # Perform migration
        total_migrated = 0
        
        total_migrated += migrate_users(session)
        total_migrated += migrate_expenses(session)
        total_migrated += migrate_recurring_expenses(session)
        total_migrated += migrate_budgets(session)
        total_migrated += migrate_notifications(session)
        
        print("=" * 50)
        print(f"✅ Migration completed successfully!")
        print(f"📊 Total records migrated: {total_migrated}")
        print("\n🎉 Your data has been successfully migrated to MongoDB!")
        print("You can now use the application with MongoDB.")
        print("\n💡 Note: The old SQLite database is still available at 'instance/expenses.db'")
        print("You can delete it after verifying the migration was successful.")
        
    except Exception as e:
        print(f"❌ Migration failed: {e}")
    finally:
        session.close()
        disconnect()

if __name__ == '__main__':
    main()
