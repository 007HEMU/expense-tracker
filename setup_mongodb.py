#!/usr/bin/env python3
"""
MongoDB Setup Script for Expense Tracker
Helps users set up MongoDB for the application
"""

import os
import sys
import subprocess
import platform

def check_mongodb_installed():
    """Check if MongoDB is installed"""
    try:
        result = subprocess.run(['mongod', '--version'], capture_output=True, text=True)
        return result.returncode == 0
    except FileNotFoundError:
        return False

def install_mongodb_windows():
    """Install MongoDB on Windows"""
    print("📥 Installing MongoDB on Windows...")
    print("Please follow these steps:")
    print("1. Download MongoDB Community Server from: https://www.mongodb.com/try/download/community")
    print("2. Run the installer and follow the installation wizard")
    print("3. Make sure to install MongoDB as a service")
    print("4. Add MongoDB to your PATH environment variable")
    print("\nAfter installation, restart your terminal and run this script again.")

def install_mongodb_macos():
    """Install MongoDB on macOS"""
    print("📥 Installing MongoDB on macOS...")
    try:
        # Check if Homebrew is installed
        result = subprocess.run(['brew', '--version'], capture_output=True, text=True)
        if result.returncode != 0:
            print("Homebrew not found. Installing Homebrew first...")
            subprocess.run(['/bin/bash', '-c', '$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)'])
        
        # Install MongoDB
        subprocess.run(['brew', 'tap', 'mongodb/brew'])
        subprocess.run(['brew', 'install', 'mongodb-community'])
        
        # Start MongoDB service
        subprocess.run(['brew', 'services', 'start', 'mongodb-community'])
        print("✅ MongoDB installed and started successfully!")
        
    except Exception as e:
        print(f"❌ Error installing MongoDB: {e}")
        print("Please install MongoDB manually from: https://www.mongodb.com/try/download/community")

def install_mongodb_linux():
    """Install MongoDB on Linux"""
    print("📥 Installing MongoDB on Linux...")
    try:
        # Import MongoDB public GPG key
        subprocess.run(['wget', '-qO', '-', 'https://www.mongodb.org/static/pgp/server-6.0.asc', '|', 'sudo', 'apt-key', 'add', '-'], shell=True)
        
        # Create list file for MongoDB
        subprocess.run(['echo', '"deb [ arch=amd64,arm64 ] https://repo.mongodb.org/apt/ubuntu focal/mongodb-org/6.0 multiverse"', '|', 'sudo', 'tee', '/etc/apt/sources.list.d/mongodb-org-6.0.list'], shell=True)
        
        # Reload package database
        subprocess.run(['sudo', 'apt-get', 'update'])
        
        # Install MongoDB
        subprocess.run(['sudo', 'apt-get', 'install', '-y', 'mongodb-org'])
        
        # Start MongoDB service
        subprocess.run(['sudo', 'systemctl', 'start', 'mongod'])
        subprocess.run(['sudo', 'systemctl', 'enable', 'mongod'])
        
        print("✅ MongoDB installed and started successfully!")
        
    except Exception as e:
        print(f"❌ Error installing MongoDB: {e}")
        print("Please install MongoDB manually from: https://www.mongodb.com/try/download/community")

def create_database():
    """Create the expense tracker database"""
    try:
        from pymongo import MongoClient
        from config import Config
        
        # Connect to MongoDB
        client = MongoClient(Config.MONGODB_URI)
        db = client[Config.MONGODB_DB]
        
        # Create collections
        collections = ['users', 'expenses', 'recurring_expenses', 'budgets', 'notifications']
        for collection in collections:
            if collection not in db.list_collection_names():
                db.create_collection(collection)
                print(f"✅ Created collection: {collection}")
        
        print(f"✅ Database '{Config.MONGODB_DB}' setup complete!")
        
    except Exception as e:
        print(f"❌ Error creating database: {e}")

def main():
    """Main setup function"""
    print("🗄️  MongoDB Setup for Expense Tracker")
    print("=" * 50)
    
    # Check if MongoDB is already installed
    if check_mongodb_installed():
        print("✅ MongoDB is already installed!")
    else:
        print("❌ MongoDB not found. Installing...")
        
        system = platform.system().lower()
        if system == 'windows':
            install_mongodb_windows()
            return
        elif system == 'darwin':  # macOS
            install_mongodb_macos()
        elif system == 'linux':
            install_mongodb_linux()
        else:
            print(f"❌ Unsupported operating system: {system}")
            print("Please install MongoDB manually from: https://www.mongodb.com/try/download/community")
            return
    
    # Create database and collections
    print("\n🗄️  Setting up database...")
    create_database()
    
    print("\n✅ MongoDB setup complete!")
    print("You can now run the expense tracker application with: python start.py")

if __name__ == '__main__':
    main()
