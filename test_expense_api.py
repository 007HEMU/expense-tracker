#!/usr/bin/env python3
"""
Test script to verify expense addition API
"""

import requests
import json

def test_expense_addition():
    """Test the expense addition API"""
    
    # Test data
    test_expense = {
        "description": "Test Lunch",
        "amount": 25.50,
        "category": "Food & Dining",
        "date": "2024-01-15T00:00:00"
    }
    
    print("Testing expense addition API...")
    print(f"Test data: {json.dumps(test_expense, indent=2)}")
    
    try:
        # First, we need to login to get a session
        session = requests.Session()
        
        # Try to access the API (this will redirect to login if not authenticated)
        response = session.get('http://localhost:5000/api/expenses')
        print(f"GET /api/expenses status: {response.status_code}")
        
        if response.status_code == 401:
            print("Authentication required. Please login through the web interface first.")
            print("Visit: http://localhost:5000/login")
            return
        
        # Test POST request
        response = session.post(
            'http://localhost:5000/api/expenses',
            json=test_expense,
            headers={'Content-Type': 'application/json'}
        )
        
        print(f"POST /api/expenses status: {response.status_code}")
        print(f"Response: {response.text}")
        
        if response.status_code == 201:
            print("✅ Expense addition test PASSED!")
        else:
            print("❌ Expense addition test FAILED!")
            
    except requests.exceptions.ConnectionError:
        print("❌ Could not connect to the application. Make sure it's running on http://localhost:5000")
    except Exception as e:
        print(f"❌ Error during test: {e}")

if __name__ == "__main__":
    test_expense_addition()
