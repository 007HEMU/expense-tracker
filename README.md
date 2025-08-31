# Expense Tracker

A comprehensive expense tracking application built with Flask, MongoDB, and AI-powered features.

## Features

- 📊 **Expense Management**: Add, edit, and delete expenses with categories
- 📈 **Analytics & Reports**: Visual charts and statistics for spending patterns
- 🤖 **AI Assistant**: Smart expense categorization and anomaly detection
- 💰 **Budget Management**: Set and track monthly budgets by category
- 🔄 **Recurring Expenses**: Automate recurring expense tracking
- 🔔 **Notifications**: Budget alerts and spending notifications
- 📱 **Responsive Design**: Works on desktop and mobile devices
- 🔐 **User Authentication**: Secure login and registration system

## Tech Stack

- **Backend**: Flask (Python)
- **Database**: MongoDB with MongoEngine ODM
- **AI/ML**: scikit-learn, NLTK, TextBlob
- **Frontend**: HTML, CSS, JavaScript
- **Authentication**: Flask-Login, JWT
- **Deployment**: Vercel

## Local Development

### Prerequisites

- Python 3.8+
- MongoDB (local or MongoDB Atlas)
- pip

### Installation

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd expense-tracker
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   Create a `.env` file in the root directory:
   ```bash
   # Copy the template
   cp env_template.txt .env
   ```
   
   Then edit `.env` with your actual values:
   ```env
   SECRET_KEY=your-secret-key-here
   MONGODB_URI=mongodb://localhost:27017/expense_tracker
   JWT_SECRET_KEY=your-jwt-secret-key
   FLASK_DEBUG=true
   ```
   
   **Generate secure keys:**
   ```bash
   python -c "import secrets; print('SECRET_KEY=' + ''.join(secrets.choice('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*()') for _ in range(32))); print('JWT_SECRET_KEY=' + secrets.token_urlsafe(64))"
   ```

5. **Run the application**
   ```bash
   python app.py
   ```

6. **Access the application**
   Open your browser and go to `http://localhost:5000`

## GitHub Setup

### 1. Initialize Git Repository
```bash
git init
git add .
git commit -m "Initial commit: Expense Tracker with Flask and MongoDB"
```

### 2. Create GitHub Repository
1. Go to [GitHub](https://github.com) and create a new repository
2. Don't initialize with README (we already have one)
3. Copy the repository URL

### 3. Push to GitHub
```bash
git remote add origin https://github.com/yourusername/expense-tracker.git
git branch -M main
git push -u origin main
```

## Vercel Deployment

### Prerequisites

- Vercel account
- MongoDB Atlas account (recommended for production)
- GitHub repository

### Deployment Steps

1. **Prepare your MongoDB database**
   - Create a MongoDB Atlas cluster (recommended)
   - Get your connection string
   - Or use a local MongoDB instance

2. **Connect GitHub to Vercel**
   - Go to [Vercel Dashboard](https://vercel.com/dashboard)
   - Click "New Project"
   - Import your GitHub repository
   - Vercel will automatically detect it's a Python project

3. **Set up environment variables in Vercel**
   In your Vercel project settings, add these environment variables:
   ```
   SECRET_KEY=your-production-secret-key
   MONGODB_URI=your-mongodb-connection-string
   JWT_SECRET_KEY=your-production-jwt-secret
   FLASK_DEBUG=false
   ```

4. **Deploy to Vercel**
   - Vercel will automatically deploy when you push to GitHub
   - Or click "Deploy" in the Vercel dashboard
   vercel login
   
   # Deploy
   vercel
   ```

   **Option B: Using GitHub Integration**
   - Push your code to GitHub
   - Connect your GitHub repository to Vercel
   - Vercel will automatically deploy on every push

4. **Configure custom domain (optional)**
   - Go to your Vercel project settings
   - Add your custom domain
   - Configure DNS settings

### Environment Variables for Production

Make sure to set these environment variables in your Vercel project:

| Variable | Description | Example |
|----------|-------------|---------|
| `SECRET_KEY` | Flask secret key for sessions | `your-super-secret-key-here` |
| `MONGODB_URI` | MongoDB connection string | `mongodb+srv://user:pass@cluster.mongodb.net/db` |
| `JWT_SECRET_KEY` | JWT token secret | `your-jwt-secret-key` |
| `FLASK_DEBUG` | Debug mode (set to false for production) | `false` |
| `MAIL_USERNAME` | Email username (optional) | `your-email@gmail.com` |
| `MAIL_PASSWORD` | Email password (optional) | `your-app-password` |

### File Structure for Vercel

```
expense-tracker/
├── api/
│   └── index.py          # Vercel serverless function entry point
├── static/               # Static files (CSS, JS, images)
├── templates/            # HTML templates
├── ai_models/            # AI model files
├── app.py               # Main Flask application
├── config.py            # Configuration settings
├── models.py            # Database models
├── ai_service.py        # AI service functions
├── requirements.txt     # Python dependencies
├── vercel.json          # Vercel configuration
└── README.md            # This file
```

## AI Features

The application includes several AI-powered features:

- **Smart Categorization**: Automatically categorizes expenses based on description
- **Anomaly Detection**: Identifies unusual spending patterns
- **Expense Analysis**: Provides insights and recommendations

## API Endpoints

### Authentication
- `POST /login` - User login
- `POST /register` - User registration
- `GET /logout` - User logout

### Expenses
- `GET /api/expenses` - Get all expenses
- `POST /api/expenses` - Add new expense
- `PUT /api/expenses/<id>` - Update expense
- `DELETE /api/expenses/<id>` - Delete expense

### Analytics
- `GET /api/statistics` - Get spending statistics
- `GET /api/export/csv` - Export expenses to CSV

### AI Features
- `POST /api/ai/analyze` - Analyze expense text
- `POST /api/ai/categorize` - Categorize expense
- `GET /api/ai/anomaly-detection` - Detect anomalies

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License.

## Support

For support and questions, please open an issue on GitHub.
