# 🚀 Deployment Guide: GitHub + Vercel

This guide will help you deploy your Expense Tracker to GitHub and Vercel.

## 📋 Prerequisites

- GitHub account
- Vercel account
- MongoDB Atlas account (recommended for production)
- Git installed on your computer

## 🔑 Step 1: Generate Secure Keys

First, generate secure keys for your application:

```bash
python -c "import secrets; print('SECRET_KEY=' + ''.join(secrets.choice('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*()') for _ in range(32))); print('JWT_SECRET_KEY=' + secrets.token_urlsafe(64))"
```

Save these keys - you'll need them for Vercel environment variables.

## 🐙 Step 2: GitHub Setup

### 1. Initialize Git Repository
```bash
git init
git add .
git commit -m "Initial commit: Expense Tracker with Flask and MongoDB"
```

### 2. Create GitHub Repository
1. Go to [GitHub](https://github.com)
2. Click "New repository"
3. Name it `expense-tracker`
4. **Don't** initialize with README (we already have one)
5. Click "Create repository"

### 3. Push to GitHub
```bash
git remote add origin https://github.com/YOUR_USERNAME/expense-tracker.git
git branch -M main
git push -u origin main
```

## ☁️ Step 3: MongoDB Atlas Setup

### 1. Create MongoDB Atlas Account
1. Go to [MongoDB Atlas](https://mongodb.com/atlas)
2. Sign up for a free account
3. Create a free cluster (M0 tier)

### 2. Configure Database Access
1. Go to "Database Access" in the sidebar
2. Click "Add New Database User"
3. Create a username and password
4. Select "Read and write to any database"
5. Click "Add User"

### 3. Configure Network Access
1. Go to "Network Access" in the sidebar
2. Click "Add IP Address"
3. Click "Allow Access from Anywhere" (for Vercel)
4. Click "Confirm"

### 4. Get Connection String
1. Go back to "Clusters"
2. Click "Connect"
3. Choose "Connect your application"
4. Select "Python" as driver
5. Copy the connection string
6. Replace `<password>` with your database user password
7. Replace `<dbname>` with `expense_tracker`

Your connection string should look like:
```
mongodb+srv://username:password@cluster.mongodb.net/expense_tracker
```

## ⚡ Step 4: Vercel Deployment

### 1. Connect GitHub to Vercel
1. Go to [Vercel Dashboard](https://vercel.com/dashboard)
2. Click "New Project"
3. Import your GitHub repository (`expense-tracker`)
4. Vercel will automatically detect it's a Python project

### 2. Configure Environment Variables
In your Vercel project settings, add these environment variables:

| Variable | Value | Description |
|----------|-------|-------------|
| `SECRET_KEY` | `your-generated-secret-key` | Flask secret key |
| `JWT_SECRET_KEY` | `your-generated-jwt-secret` | JWT token secret |
| `MONGODB_URI` | `your-atlas-connection-string` | MongoDB connection |
| `FLASK_DEBUG` | `false` | Debug mode (false for production) |

### 3. Deploy
1. Click "Deploy" in Vercel
2. Wait for the build to complete
3. Your app will be live at `https://your-project.vercel.app`

## 🔧 Step 5: Verify Deployment

### 1. Check Your App
- Visit your Vercel URL
- Test the application functionality
- Check if MongoDB connection works

### 2. Monitor Logs
- Go to Vercel dashboard
- Click on your project
- Go to "Functions" tab to see serverless function logs

## 🔄 Step 6: Continuous Deployment

Now every time you push to GitHub, Vercel will automatically redeploy:

```bash
# Make changes to your code
git add .
git commit -m "Update feature"
git push origin main
# Vercel will automatically deploy the changes
```

## 🛠️ Troubleshooting

### Common Issues:

1. **Build Fails**
   - Check Vercel build logs
   - Ensure all dependencies are in `requirements.txt`
   - Verify Python version compatibility

2. **MongoDB Connection Error**
   - Verify your connection string
   - Check if IP whitelist includes Vercel
   - Ensure database user has correct permissions

3. **Environment Variables Not Working**
   - Double-check variable names in Vercel
   - Ensure no extra spaces in values
   - Redeploy after adding variables

4. **Static Files Not Loading**
   - Check if static files are in the correct directory
   - Verify `vercel.json` configuration
   - Ensure file paths are correct

### Useful Commands:

```bash
# Check Vercel CLI (optional)
npm i -g vercel
vercel login
vercel --version

# Local testing
python api/index.py

# Check environment variables
python -c "import os; print(os.environ.get('MONGODB_URI', 'Not set'))"
```

## 📞 Support

If you encounter issues:
1. Check Vercel build logs
2. Review MongoDB Atlas logs
3. Test locally first
4. Check this guide and README.md

## 🎉 Success!

Your Expense Tracker is now deployed and accessible worldwide! 🌍

- **GitHub Repository**: `https://github.com/YOUR_USERNAME/expense-tracker`
- **Live Application**: `https://your-project.vercel.app`
- **MongoDB Atlas**: Your cloud database
- **Automatic Deployments**: Every push to GitHub
