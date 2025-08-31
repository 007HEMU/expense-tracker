#!/usr/bin/env python3
"""
Startup script for Expense Tracker Application
Ensures proper initialization and handles common issues
"""

import os
import sys
import subprocess
import importlib.util

def check_dependencies():
    """Check if all required dependencies are installed"""
    required_packages = [
        'flask', 'mongoengine', 'pymongo', 'flask_cors', 'flask_login',
        'werkzeug', 'scikit_learn', 'numpy', 'pandas', 'nltk',
        'textblob', 'joblib', 'PyJWT', 'requests'
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            importlib.import_module(package.replace('-', '_'))
        except ImportError:
            missing_packages.append(package)
    
    if missing_packages:
        print(f"Missing packages: {', '.join(missing_packages)}")
        print("Installing missing dependencies...")
        subprocess.check_call([sys.executable, '-m', 'pip', 'install', '-r', 'requirements.txt'])
        print("Dependencies installed successfully!")
    
    return True

def setup_nltk():
    """Download required NLTK data"""
    try:
        import nltk
        nltk.download('punkt', quiet=True)
        print("NLTK data downloaded successfully!")
    except Exception as e:
        print(f"Warning: Could not download NLTK data: {e}")

def create_directories():
    """Create necessary directories"""
    directories = ['ai_models', 'uploads']
    
    for directory in directories:
        if not os.path.exists(directory):
            os.makedirs(directory)
            print(f"Created directory: {directory}")

def check_mongodb_connection():
    """Check MongoDB connection"""
    try:
        from config import Config
        from mongoengine import connect, disconnect
        
        # Test connection
        connect(host=Config.MONGODB_URI)
        disconnect()
        print("✅ MongoDB connection successful!")
        return True
    except Exception as e:
        print(f"❌ MongoDB connection failed: {e}")
        print("Please ensure MongoDB is running and accessible.")
        print("You can install MongoDB from: https://www.mongodb.com/try/download/community")
        return False

def main():
    """Main startup function"""
    print("🚀 Starting Expense Tracker Application...")
    print("=" * 50)
    
    # Check and install dependencies
    print("📦 Checking dependencies...")
    check_dependencies()
    
    # Setup NLTK
    print("🧠 Setting up NLTK...")
    setup_nltk()
    
    # Create directories
    print("📁 Creating directories...")
    create_directories()
    
    # Check MongoDB connection
    print("🗄️  Checking MongoDB connection...")
    if not check_mongodb_connection():
        print("❌ Cannot start application without MongoDB connection")
        sys.exit(1)
    
    print("✅ Initialization complete!")
    print("=" * 50)
    print("🌐 Starting Flask application...")
    print("📱 The application will be available at: http://localhost:5000")
    print("⏹️  Press Ctrl+C to stop the server")
    print("=" * 50)
    
    # Start the Flask application
    try:
        from app import app
        app.run(debug=True, host='0.0.0.0', port=5000)
    except KeyboardInterrupt:
        print("\n👋 Application stopped by user")
    except Exception as e:
        print(f"❌ Error starting application: {e}")
        sys.exit(1)

if __name__ == '__main__':
    main()
