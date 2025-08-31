#!/usr/bin/env python3
"""
Test Script for MongoDB Integration
Verifies that the MongoDB connection and models work correctly
"""

import sys
from datetime import datetime
from mongoengine import connect, disconnect
from models import User, Expense, RecurringExpense, Budget, Notification
from config import Config

def test_connection():
    """Test MongoDB connection"""
    print("🔗 Testing MongoDB connection...")
    try:
        connect(host=Config.MONGODB_URI)
        print("✅ MongoDB connection successful!")
        return True
    except Exception as e:
        print(f"❌ MongoDB connection failed: {e}")
        return False

def test_user_creation():
    """Test user creation and authentication"""
    print("\n👤 Testing user creation...")
    try:
        # Create a test user
        test_user = User(
            username="test_user",
            email="test@example.com"
        )
        test_user.set_password("test_password")
        test_user.save()
        
        # Test password verification
        if test_user.check_password("test_password"):
            print("✅ User creation and password verification successful!")
        else:
            print("❌ Password verification failed!")
            return False
        
        # Test user retrieval
        retrieved_user = User.objects(username="test_user").first()
        if retrieved_user and retrieved_user.email == "test@example.com":
            print("✅ User retrieval successful!")
        else:
            print("❌ User retrieval failed!")
            return False
        
        return test_user
        
    except Exception as e:
        print(f"❌ User creation test failed: {e}")
        return False

def test_expense_creation(user):
    """Test expense creation"""
    print("\n💰 Testing expense creation...")
    try:
        # Create a test expense
        test_expense = Expense(
            description="Test expense",
            amount=100.50,
            category="Food",
            date=datetime.utcnow(),
            user=user
        )
        test_expense.save()
        
        # Test expense retrieval
        retrieved_expense = Expense.objects(user=user).first()
        if retrieved_expense and retrieved_expense.description == "Test expense":
            print("✅ Expense creation and retrieval successful!")
        else:
            print("❌ Expense retrieval failed!")
            return False
        
        return test_expense
        
    except Exception as e:
        print(f"❌ Expense creation test failed: {e}")
        return False

def test_budget_creation(user):
    """Test budget creation"""
    print("\n📊 Testing budget creation...")
    try:
        # Create a test budget
        test_budget = Budget(
            category="Food",
            amount=500.0,
            month="2024-01",
            user=user
        )
        test_budget.save()
        
        # Test budget retrieval
        retrieved_budget = Budget.objects(user=user, category="Food").first()
        if retrieved_budget and retrieved_budget.amount == 500.0:
            print("✅ Budget creation and retrieval successful!")
        else:
            print("❌ Budget retrieval failed!")
            return False
        
        return test_budget
        
    except Exception as e:
        print(f"❌ Budget creation test failed: {e}")
        return False

def test_recurring_expense_creation(user):
    """Test recurring expense creation"""
    print("\n🔄 Testing recurring expense creation...")
    try:
        # Create a test recurring expense
        test_recurring = RecurringExpense(
            description="Monthly subscription",
            amount=29.99,
            category="Entertainment",
            frequency="monthly",
            start_date=datetime.utcnow(),
            user=user
        )
        test_recurring.save()
        
        # Test recurring expense retrieval
        retrieved_recurring = RecurringExpense.objects(user=user).first()
        if retrieved_recurring and retrieved_recurring.frequency == "monthly":
            print("✅ Recurring expense creation and retrieval successful!")
        else:
            print("❌ Recurring expense retrieval failed!")
            return False
        
        return test_recurring
        
    except Exception as e:
        print(f"❌ Recurring expense creation test failed: {e}")
        return False

def test_notification_creation(user):
    """Test notification creation"""
    print("\n🔔 Testing notification creation...")
    try:
        # Create a test notification
        test_notification = Notification(
            title="Test Notification",
            message="This is a test notification",
            type="info",
            user=user
        )
        test_notification.save()
        
        # Test notification retrieval
        retrieved_notification = Notification.objects(user=user).first()
        if retrieved_notification and retrieved_notification.title == "Test Notification":
            print("✅ Notification creation and retrieval successful!")
        else:
            print("❌ Notification retrieval failed!")
            return False
        
        return test_notification
        
    except Exception as e:
        print(f"❌ Notification creation test failed: {e}")
        return False

def cleanup_test_data():
    """Clean up test data"""
    print("\n🧹 Cleaning up test data...")
    try:
        # Delete test user and all related data
        test_user = User.objects(username="test_user").first()
        if test_user:
            # Delete related data
            Expense.objects(user=test_user).delete()
            Budget.objects(user=test_user).delete()
            RecurringExpense.objects(user=test_user).delete()
            Notification.objects(user=test_user).delete()
            
            # Delete user
            test_user.delete()
            print("✅ Test data cleaned up successfully!")
        else:
            print("⚠️  No test data found to clean up")
            
    except Exception as e:
        print(f"❌ Error cleaning up test data: {e}")

def main():
    """Main test function"""
    print("🧪 MongoDB Integration Test")
    print("=" * 50)
    
    # Test connection
    if not test_connection():
        print("❌ Cannot proceed without MongoDB connection")
        return
    
    try:
        # Run all tests
        user = test_user_creation()
        if not user:
            return
        
        expense = test_expense_creation(user)
        if not expense:
            return
        
        budget = test_budget_creation(user)
        if not budget:
            return
        
        recurring = test_recurring_expense_creation(user)
        if not recurring:
            return
        
        notification = test_notification_creation(user)
        if not notification:
            return
        
        print("\n" + "=" * 50)
        print("🎉 All MongoDB integration tests passed!")
        print("✅ The application is ready to use with MongoDB")
        
    except Exception as e:
        print(f"❌ Test failed: {e}")
    finally:
        # Clean up test data
        cleanup_test_data()
        disconnect()

if __name__ == '__main__':
    main()
