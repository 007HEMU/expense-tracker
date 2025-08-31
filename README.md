# 💰 Expense Tracker - Full Stack Web Application

A comprehensive expense tracking application built with Flask and MongoDB, featuring AI-powered insights, beautiful UI, and advanced analytics.

## ✨ Features

### 🎯 Core Features
- **User Authentication**: Secure login/register system
- **Expense Management**: Add, edit, delete, and categorize expenses
- **Real-time Analytics**: Interactive charts and statistics
- **Export Functionality**: CSV export for expense data
- **Responsive Design**: Works on desktop and mobile devices

### 🤖 AI-Powered Features
- **Smart Categorization**: Automatically categorize expenses based on description
- **Natural Language Processing**: Add expenses using natural language
- **Anomaly Detection**: Detect unusual spending patterns
- **Predictive Analytics**: Forecast future expenses
- **Smart Insights**: Get personalized spending recommendations

### 📊 Advanced Analytics
- **Category Breakdown**: Visual representation of spending by category
- **Monthly Trends**: Track spending patterns over time
- **Daily Spending**: Monitor daily expense trends
- **Budget Tracking**: Set and monitor budget goals
- **Recurring Expenses**: Manage regular payments and subscriptions
- **Notifications**: Get alerts for budget overruns and anomalies

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)
- MongoDB (see setup instructions below)

### MongoDB Setup

1. **Install MongoDB**
   
   **Windows:**
   - Download MongoDB Community Server from: https://www.mongodb.com/try/download/community
   - Run the installer and follow the installation wizard
   - Make sure to install MongoDB as a service
   
   **macOS:**
   ```bash
   brew tap mongodb/brew
   brew install mongodb-community
   brew services start mongodb-community
   ```
   
   **Linux (Ubuntu):**
   ```bash
   sudo apt-get update
   sudo apt-get install -y mongodb-org
   sudo systemctl start mongod
   sudo systemctl enable mongod
   ```

2. **Setup Database (Optional)**
   ```bash
   python setup_mongodb.py
   ```

### Installation

1. **Clone or download the project**
   ```bash
   git clone <repository-url>
   cd expense-tracker
   ```

2. **Run the startup script**
   ```bash
   python start.py
   ```
   
   Or on Windows:
   ```bash
   run.bat
   ```
   
   This will automatically:
   - Install all required dependencies
   - Set up NLTK data
   - Create necessary directories
   - Check MongoDB connection
   - Start the Flask application

3. **Access the application**
   - Open your browser and go to: `http://localhost:5000`
   - Register a new account or login with existing credentials

### Alternative Installation

If you prefer manual installation:

1. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Download NLTK data**
   ```bash
   python -c "import nltk; nltk.download('punkt')"
   ```

3. **Start the application**
   ```bash
   python app.py
   ```

## 📱 How to Use

### 1. Getting Started
- **Register**: Create a new account with username, email, and password
- **Login**: Access your personalized dashboard
- **Dashboard**: View overview of your expenses and statistics

### 2. Adding Expenses
- **Manual Entry**: Use the "Add Expense" page for detailed entry
- **AI Categorization**: The system will automatically suggest categories
- **Natural Language**: Try phrases like "Spent $25 on lunch at McDonald's"

### 3. Managing Expenses
- **View History**: See all your expenses with filtering options
- **Edit/Delete**: Modify or remove expenses as needed
- **Export**: Download your expense data as CSV

### 4. Analytics & Insights
- **Charts**: Visual breakdown of spending by category and time
- **AI Insights**: Get personalized recommendations
- **Predictions**: View forecasted future expenses
- **Anomaly Detection**: Identify unusual spending patterns

### 5. Budget Management
- **Set Budgets**: Create monthly budgets for different categories
- **Track Progress**: Monitor spending against budget limits
- **Get Alerts**: Receive notifications when approaching budget limits

### 6. Recurring Expenses
- **Add Recurring**: Set up regular payments and subscriptions
- **Automatic Tracking**: Monitor recurring expenses over time
- **Frequency Control**: Set daily, weekly, monthly, or yearly recurrence

## 🛠️ Technical Details

### Backend Technologies
- **Flask**: Web framework
- **MongoDB**: NoSQL database
- **MongoEngine**: MongoDB ODM
- **Flask-Login**: User authentication
- **scikit-learn**: Machine learning for AI features
- **NLTK**: Natural language processing
- **Pandas**: Data manipulation and analysis

### Frontend Technologies
- **Bootstrap 5**: Responsive UI framework
- **Chart.js**: Interactive charts and graphs
- **Font Awesome**: Icons
- **Vanilla JavaScript**: Dynamic functionality

### Database
- **MongoDB**: NoSQL database for flexible data storage
- **Collections**: users, expenses, recurring_expenses, budgets, notifications

## 📁 Project Structure

```
expense-tracker/
├── app.py                 # Main Flask application
├── models.py              # MongoDB models
├── ai_service.py          # AI/ML functionality
├── config.py              # Configuration settings
├── start.py              # Startup script
├── setup_mongodb.py      # MongoDB setup script
├── run.bat               # Windows startup script
├── requirements.txt      # Python dependencies
├── templates/            # HTML templates
│   ├── base.html         # Base template
│   ├── dashboard.html    # Dashboard page
│   ├── login.html        # Login page
│   ├── register.html     # Registration page
│   ├── add_expense.html  # Add expense page
│   ├── analytics.html    # Analytics page
│   ├── budgets.html      # Budget management
│   ├── recurring_expenses.html # Recurring expenses
│   ├── notifications.html # Notifications
│   └── ...              # Other templates
├── static/               # Static files (CSS, JS, images)
│   ├── css/
│   ├── js/
│   └── img/
├── ai_models/            # Trained ML models
└── uploads/              # File uploads
```

## 🔧 Configuration

### Environment Variables
Create a `.env` file in the root directory:

```env
SECRET_KEY=your-secret-key-here
MONGODB_HOST=localhost
MONGODB_PORT=27017
MONGODB_DB=expense_tracker
MONGODB_USERNAME=your_username
MONGODB_PASSWORD=your_password
FLASK_ENV=development
```

### Database Configuration
The application uses MongoDB by default. You can configure the connection in `config.py`:

```python
MONGODB_HOST = 'localhost'
MONGODB_PORT = 27017
MONGODB_DB = 'expense_tracker'
```

## 🚀 Deployment

### Local Development
```bash
python app.py
```

### Production Deployment
1. Set `FLASK_ENV=production`
2. Use a production WSGI server (Gunicorn, uWSGI)
3. Configure MongoDB with authentication
4. Set up HTTPS with SSL certificates
5. Use MongoDB Atlas for cloud hosting

## 🐛 Troubleshooting

### Common Issues

1. **MongoDB Connection Error**
   - Ensure MongoDB is running: `mongod --version`
   - Check MongoDB service status
   - Verify connection settings in `config.py`

2. **Import Errors**
   - Ensure all dependencies are installed: `pip install -r requirements.txt`
   - Check Python version (3.8+ required)

3. **NLTK Data Missing**
   - Run: `python -c "import nltk; nltk.download('punkt')"`

4. **Port Already in Use**
   - Change the port in `app.py`: `app.run(port=5001)`
   - Or kill the process using port 5000

### MongoDB Issues

1. **Installation Problems**
   - Run `python setup_mongodb.py` for guided setup
   - Follow official MongoDB installation guide

2. **Connection Issues**
   - Check if MongoDB service is running
   - Verify host and port settings
   - Check firewall settings

### Getting Help
- Check the console output for error messages
- Ensure MongoDB is running and accessible
- Verify Python and pip versions

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- Flask community for the excellent web framework
- MongoDB team for the powerful NoSQL database
- Bootstrap team for the responsive UI components
- scikit-learn team for the machine learning library
- Chart.js for the beautiful charts

---

**Happy Expense Tracking! 💰📊**
