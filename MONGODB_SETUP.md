# MongoDB Setup Guide for Expense Tracker

This guide will help you set up MongoDB for your Expense Tracker application, both for local development and production deployment.

## ✅ Current Status

**MongoDB is already installed and running on your system!** 
- Version: MongoDB 8.0.13
- Service Status: Running
- Connection Test: ✅ Successful

## 🔧 Local Development Setup

### Your Current Configuration

Your local MongoDB is working with this connection string:
```
mongodb://localhost:27017/expense_tracker
```

### Environment Variables for Local Development

Create a `.env` file in your project root:

```env
SECRET_KEY=your-secret-key-here
MONGODB_URI=mongodb://localhost:27017/expense_tracker
JWT_SECRET_KEY=your-jwt-secret-key
FLASK_DEBUG=true
```

### Test Your Local Setup

Run the test script to verify everything works:

```bash
python simple_mongodb_test.py
```

## 🚀 Production Setup (MongoDB Atlas)

For deploying to Vercel, you'll need a cloud MongoDB instance. Here's how to set up MongoDB Atlas:

### Step 1: Create MongoDB Atlas Account

1. **Go to MongoDB Atlas**
   - Visit [mongodb.com/atlas](https://mongodb.com/atlas)
   - Click "Try Free" or "Sign Up"

2. **Create Account**
   - Fill in your details
   - Choose the free tier (M0)

### Step 2: Create a Cluster

1. **Choose Cluster Type**
   - Select "M0" (Free tier)
   - Choose your preferred cloud provider (AWS, Google Cloud, or Azure)
   - Select a region close to your users
   - Click "Create Cluster"

2. **Wait for Setup**
   - The cluster will take 2-3 minutes to provision

### Step 3: Set Up Database Access

1. **Create Database User**
   - In the left sidebar, click "Database Access"
   - Click "Add New Database User"
   - Choose "Password" authentication
   - Create a username (e.g., `expense_tracker_user`)
   - Create a strong password (save this!)
   - Select "Read and write to any database"
   - Click "Add User"

### Step 4: Set Up Network Access

1. **Allow Connections**
   - In the left sidebar, click "Network Access"
   - Click "Add IP Address"
   - Click "Allow Access from Anywhere" (for Vercel deployment)
   - Click "Confirm"

### Step 5: Get Connection String

1. **Connect to Cluster**
   - Go back to "Clusters" in the sidebar
   - Click "Connect" on your cluster

2. **Choose Connection Method**
   - Select "Connect your application"
   - Choose "Python" as your driver
   - Copy the connection string

3. **Modify Connection String**
   - Replace `<password>` with your database user password
   - Replace `<dbname>` with `expense_tracker`
   - Your final string should look like:
   ```
   mongodb+srv://expense_tracker_user:yourpassword@cluster0.xxxxx.mongodb.net/expense_tracker
   ```

## 🔧 Vercel Deployment Configuration

### Environment Variables for Vercel

Set these environment variables in your Vercel project dashboard:

| Variable | Value | Description |
|----------|-------|-------------|
| `SECRET_KEY` | `your-production-secret-key` | Flask secret key for sessions |
| `MONGODB_URI` | `mongodb+srv://user:pass@cluster.mongodb.net/expense_tracker` | Your MongoDB Atlas connection string |
| `JWT_SECRET_KEY` | `your-production-jwt-secret` | JWT token secret |
| `FLASK_DEBUG` | `false` | Debug mode (false for production) |

### How to Set Environment Variables in Vercel

1. **Go to Vercel Dashboard**
   - Visit [vercel.com/dashboard](https://vercel.com/dashboard)
   - Select your project

2. **Navigate to Settings**
   - Click on your project
   - Go to "Settings" tab
   - Click "Environment Variables"

3. **Add Variables**
   - Click "Add New"
   - Enter variable name and value
   - Select "Production" environment
   - Click "Save"

## 🧪 Testing Your Connection

### Test Local Connection

```bash
python simple_mongodb_test.py
```

### Test Atlas Connection

1. **Set environment variable temporarily**
   ```bash
   # Windows PowerShell
   $env:MONGODB_URI="your-atlas-connection-string"
   
   # Or create a .env file with your Atlas URI
   ```

2. **Run the test**
   ```bash
   python simple_mongodb_test.py
   ```

## 📊 Database Collections

Your application will automatically create these collections:

- **users** - User accounts and authentication
- **expenses** - Expense records
- **budgets** - Budget settings
- **recurring_expenses** - Recurring expense configurations
- **notifications** - User notifications

## 🔍 Troubleshooting

### Common Issues

1. **Connection Refused**
   - Check if MongoDB service is running
   - Verify port 27017 is not blocked by firewall

2. **Authentication Failed**
   - Verify username and password
   - Check if user has correct permissions

3. **Network Access Denied (Atlas)**
   - Ensure "Allow Access from Anywhere" is enabled
   - Check if your IP is whitelisted

4. **SSL/TLS Issues (Atlas)**
   - Atlas requires SSL by default
   - Add `?ssl=true` to connection string if needed

### Useful Commands

```bash
# Check MongoDB service status (Windows)
Get-Service -Name MongoDB

# Start MongoDB service (Windows)
Start-Service MongoDB

# Check MongoDB version
mongod --version

# Connect to MongoDB shell
mongosh

# List databases
show dbs

# Use expense_tracker database
use expense_tracker

# Show collections
show collections
```

## 🔒 Security Best Practices

1. **Strong Passwords**
   - Use complex passwords for database users
   - Change passwords regularly

2. **Network Security**
   - Use IP whitelisting when possible
   - Enable MongoDB Atlas security features

3. **Environment Variables**
   - Never commit secrets to Git
   - Use different secrets for development and production

4. **Regular Backups**
   - Enable automated backups in MongoDB Atlas
   - Test backup restoration procedures

## 📈 Performance Tips

1. **Indexes**
   - The application automatically creates indexes for better performance
   - Monitor query performance in MongoDB Atlas

2. **Connection Pooling**
   - MongoDB driver handles connection pooling automatically
   - Monitor connection usage

3. **Data Size**
   - Keep expense records for reasonable time periods
   - Archive old data if needed

## 🆘 Getting Help

If you encounter issues:

1. **Check MongoDB Logs**
   - Windows: Event Viewer → Windows Logs → Application
   - Look for MongoDB-related errors

2. **MongoDB Documentation**
   - [docs.mongodb.com](https://docs.mongodb.com)
   - [docs.atlas.mongodb.com](https://docs.atlas.mongodb.com)

3. **Community Support**
   - [MongoDB Community Forums](https://developer.mongodb.com/community/forums/)
   - Stack Overflow with `mongodb` tag

---

**Your MongoDB is ready to use! 🎉**

- ✅ Local MongoDB: Working
- 🔧 Atlas Setup: Follow the steps above
- 🚀 Vercel Deployment: Configure environment variables
