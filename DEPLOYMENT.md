# Vercel Deployment Guide

This guide will walk you through deploying your Expense Tracker application to Vercel.

## Prerequisites

1. **Vercel Account**: Sign up at [vercel.com](https://vercel.com)
2. **GitHub Account**: For repository hosting
3. **MongoDB Atlas Account**: For cloud database (recommended)

## Step 1: Prepare Your MongoDB Database

### Option A: MongoDB Atlas (Recommended for Production)

1. **Create MongoDB Atlas Account**
   - Go to [mongodb.com/atlas](https://mongodb.com/atlas)
   - Sign up for a free account

2. **Create a Cluster**
   - Choose the free tier (M0)
   - Select your preferred cloud provider and region
   - Click "Create Cluster"

3. **Set Up Database Access**
   - Go to "Database Access" in the left sidebar
   - Click "Add New Database User"
   - Create a username and password (save these!)
   - Select "Read and write to any database"
   - Click "Add User"

4. **Set Up Network Access**
   - Go to "Network Access" in the left sidebar
   - Click "Add IP Address"
   - Click "Allow Access from Anywhere" (for Vercel deployment)
   - Click "Confirm"

5. **Get Connection String**
   - Go to "Clusters" and click "Connect"
   - Choose "Connect your application"
   - Copy the connection string
   - Replace `<password>` with your database user password
   - Replace `<dbname>` with `expense_tracker`

### Option B: Local MongoDB (Development Only)

If you want to use a local MongoDB instance for testing:

```bash
# Install MongoDB locally
# Then use connection string: mongodb://localhost:27017/expense_tracker
```

## Step 2: Prepare Your Code

1. **Ensure all files are committed to Git**
   ```bash
   git add .
   git commit -m "Prepare for Vercel deployment"
   ```

2. **Push to GitHub**
   ```bash
   git push origin main
   ```

## Step 3: Deploy to Vercel

### Method 1: Using Vercel Dashboard (Recommended)

1. **Go to Vercel Dashboard**
   - Visit [vercel.com/dashboard](https://vercel.com/dashboard)
   - Click "New Project"

2. **Import Your Repository**
   - Connect your GitHub account if not already connected
   - Select your expense-tracker repository
   - Click "Import"

3. **Configure Project Settings**
   - **Framework Preset**: Other
   - **Root Directory**: `./` (leave as default)
   - **Build Command**: Leave empty (Vercel will auto-detect)
   - **Output Directory**: Leave empty
   - **Install Command**: `pip install -r requirements.txt`

4. **Set Environment Variables**
   Click "Environment Variables" and add:

   ```
   SECRET_KEY=your-super-secret-production-key-here
   MONGODB_URI=your-mongodb-atlas-connection-string
   JWT_SECRET_KEY=your-jwt-secret-production-key
   FLASK_DEBUG=false
   ```

5. **Deploy**
   - Click "Deploy"
   - Wait for the build to complete

### Method 2: Using Vercel CLI

1. **Install Vercel CLI**
   ```bash
   npm install -g vercel
   ```

2. **Login to Vercel**
   ```bash
   vercel login
   ```

3. **Deploy**
   ```bash
   vercel
   ```

4. **Follow the prompts**
   - Link to existing project or create new
   - Set environment variables when prompted

## Step 4: Configure Environment Variables

In your Vercel project dashboard, go to Settings → Environment Variables and add:

| Variable | Value | Description |
|----------|-------|-------------|
| `SECRET_KEY` | `your-super-secret-key` | Flask secret key for sessions |
| `MONGODB_URI` | `mongodb+srv://user:pass@cluster.mongodb.net/expense_tracker` | MongoDB connection string |
| `JWT_SECRET_KEY` | `your-jwt-secret-key` | JWT token secret |
| `FLASK_DEBUG` | `false` | Debug mode (false for production) |

## Step 5: Test Your Deployment

1. **Visit your deployed URL**
   - Your app will be available at `https://your-project-name.vercel.app`

2. **Test the application**
   - Register a new account
   - Add some test expenses
   - Verify all features work correctly

## Step 6: Custom Domain (Optional)

1. **Add Custom Domain**
   - Go to your Vercel project settings
   - Click "Domains"
   - Add your custom domain

2. **Configure DNS**
   - Follow Vercel's DNS configuration instructions
   - Update your domain's DNS records

## Troubleshooting

### Common Issues

1. **Build Failures**
   - Check the build logs in Vercel dashboard
   - Ensure all dependencies are in `requirements.txt`
   - Verify Python version compatibility

2. **Database Connection Issues**
   - Verify MongoDB Atlas connection string
   - Check network access settings
   - Ensure database user has correct permissions

3. **Environment Variables Not Working**
   - Redeploy after adding environment variables
   - Check variable names for typos
   - Ensure variables are set for production environment

4. **Static Files Not Loading**
   - Verify file paths in templates
   - Check that static files are in the correct directory
   - Ensure file permissions are correct

### Debugging

1. **Check Vercel Logs**
   - Go to your project dashboard
   - Click on "Functions" to see serverless function logs
   - Check "Deployments" for build logs

2. **Local Testing**
   - Test locally with production environment variables
   - Use the same MongoDB connection string locally

3. **Database Issues**
   - Check MongoDB Atlas dashboard for connection issues
   - Verify database and collections exist
   - Test connection string locally

## Performance Optimization

1. **Enable Caching**
   - Configure appropriate cache headers for static files
   - Use CDN for better global performance

2. **Database Optimization**
   - Create indexes for frequently queried fields
   - Monitor database performance in MongoDB Atlas

3. **Image Optimization**
   - Compress images before uploading
   - Use appropriate image formats

## Security Considerations

1. **Environment Variables**
   - Never commit sensitive data to Git
   - Use strong, unique secrets for production
   - Rotate secrets regularly

2. **Database Security**
   - Use MongoDB Atlas security features
   - Enable IP whitelisting if possible
   - Use strong database passwords

3. **HTTPS**
   - Vercel automatically provides HTTPS
   - Ensure all external links use HTTPS

## Monitoring and Maintenance

1. **Set Up Monitoring**
   - Use Vercel Analytics
   - Monitor MongoDB Atlas metrics
   - Set up error tracking

2. **Regular Updates**
   - Keep dependencies updated
   - Monitor for security vulnerabilities
   - Update environment variables as needed

## Support

If you encounter issues:

1. Check Vercel documentation: [vercel.com/docs](https://vercel.com/docs)
2. Check MongoDB Atlas documentation: [docs.atlas.mongodb.com](https://docs.atlas.mongodb.com)
3. Open an issue in your GitHub repository
4. Contact Vercel support if needed

---

**Your Expense Tracker is now deployed and ready to use! 🚀**
