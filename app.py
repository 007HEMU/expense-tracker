from flask import Flask, request, jsonify, render_template, redirect, url_for, flash, send_file
from flask_cors import CORS
from flask_login import LoginManager, login_user, login_required, logout_user, current_user
from werkzeug.utils import secure_filename
from datetime import datetime, timedelta
import os
import jwt
import json
import csv
import io
from mongoengine import connect, disconnect
from ai_service import AIService
from config import Config
from models import User, Expense, RecurringExpense, Budget, Notification

app = Flask(__name__)
app.config.from_object(Config)

# Set debug mode from config
app.debug = app.config.get('DEBUG', False)

# Connect to MongoDB
connect(host=app.config['MONGODB_URI'])

CORS(app)

# Initialize Flask-Login
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

@login_manager.unauthorized_handler
def unauthorized():
    """Handle unauthorized access to API routes"""
    if request.path.startswith('/api/'):
        return jsonify({'error': 'Authentication required'}), 401
    return redirect(url_for('login'))

# Initialize AI Service
ai_service = AIService()

# Create upload folder
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

@login_manager.user_loader
def load_user(user_id):
    try:
        return User.objects(id=user_id).first()
    except:
        return None

# JWT Helper Functions
def generate_jwt_token(user_id):
    payload = {
        'user_id': str(user_id),
        'exp': datetime.utcnow() + app.config['JWT_ACCESS_TOKEN_EXPIRES']
    }
    return jwt.encode(payload, app.config['JWT_SECRET_KEY'], algorithm='HS256')

def verify_jwt_token(token):
    try:
        payload = jwt.decode(token, app.config['JWT_SECRET_KEY'], algorithms=['HS256'])
        return payload['user_id']
    except jwt.ExpiredSignatureError:
        return None
    except jwt.InvalidTokenError:
        return None

# File Upload Helper Functions
def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']

def save_receipt(file):
    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f"{timestamp}_{filename}"
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        return filename
    return None

# Routes
@app.route('/')
@login_required
def index():
    return redirect(url_for('dashboard'))

@app.route('/dashboard')
@login_required
def dashboard():
    return render_template('dashboard.html')

@app.route('/add-expense')
@login_required
def add_expense():
    return render_template('add_expense.html')

@app.route('/expense-history')
@login_required
def expense_history():
    return render_template('expense_history.html')

@app.route('/analytics')
@login_required
def analytics():
    return render_template('analytics.html')

@app.route('/settings')
@login_required
def settings():
    return render_template('settings.html')

@app.route('/ai-assistant')
@login_required
def ai_assistant():
    return render_template('ai_assistant.html')

@app.route('/recurring-expenses')
@login_required
def recurring_expenses():
    return render_template('recurring_expenses.html')

@app.route('/budgets')
@login_required
def budgets():
    return render_template('budgets.html')

@app.route('/notifications')
@login_required
def notifications():
    return render_template('notifications.html')

# Authentication Routes
@app.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('index'))
    
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        user = User.objects(username=username).first()
        
        if user and user.check_password(password):
            login_user(user)
            return redirect(url_for('index'))
        else:
            flash('Invalid username or password', 'error')
    
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('index'))
    
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        confirm_password = request.form.get('confirm_password')
        
        # Validation
        if not username or not email or not password:
            flash('All fields are required', 'error')
            return render_template('register.html')
        
        if password != confirm_password:
            flash('Passwords do not match', 'error')
            return render_template('register.html')
        
        if User.objects(username=username).first():
            flash('Username already exists', 'error')
            return render_template('register.html')
        
        if User.objects(email=email).first():
            flash('Email already registered', 'error')
            return render_template('register.html')
        
        # Create new user
        new_user = User(username=username, email=email)
        new_user.set_password(password)
        new_user.save()
        
        flash('Registration successful! Please login.', 'success')
        return redirect(url_for('login'))
    
    return render_template('register.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('login'))

# API Routes
@app.route('/api/expenses', methods=['GET'])
@login_required
def get_expenses():
    expenses = Expense.objects(user=current_user).order_by('-date')
    return jsonify([expense.to_dict() for expense in expenses])

@app.route('/api/expenses', methods=['POST'])
@login_required
def add_expense_api():
    # Handle both JSON and form data
    if request.is_json:
        data = request.get_json()
    else:
        data = request.form.to_dict()
    
    if not data or not all(key in data for key in ['description', 'amount', 'category']):
        missing_fields = []
        if not data:
            missing_fields = ['description', 'amount', 'category']
        else:
            missing_fields = [field for field in ['description', 'amount', 'category'] if field not in data]
        return jsonify({'error': f'Missing required fields: {missing_fields}'}), 400
    
    try:
        amount = float(data['amount'])
        if amount <= 0:
            return jsonify({'error': 'Amount must be positive'}), 400
    except ValueError:
        return jsonify({'error': 'Invalid amount'}), 400
    
    # Handle custom date if provided
    expense_date = datetime.utcnow()
    if 'date' in data and data['date']:
        try:
            expense_date = datetime.fromisoformat(data['date'].replace('Z', '+00:00'))
        except ValueError:
            return jsonify({'error': 'Invalid date format'}), 400
    
    new_expense = Expense(
        description=data['description'],
        amount=amount,
        category=data['category'],
        date=expense_date,
        user=current_user
    )
    
    new_expense.save()
    
    return jsonify(new_expense.to_dict()), 201

@app.route('/api/expenses/<expense_id>', methods=['DELETE'])
@login_required
def delete_expense(expense_id):
    expense = Expense.objects(id=expense_id, user=current_user).first()
    if not expense:
        return jsonify({'error': 'Expense not found'}), 404
    
    expense.delete()
    return jsonify({'message': 'Expense deleted successfully'})

@app.route('/api/expenses/<expense_id>', methods=['PUT'])
@login_required
def update_expense(expense_id):
    expense = Expense.objects(id=expense_id, user=current_user).first()
    if not expense:
        return jsonify({'error': 'Expense not found'}), 404
    
    data = request.get_json()
    
    if 'description' in data:
        expense.description = data['description']
    if 'amount' in data:
        try:
            amount = float(data['amount'])
            if amount <= 0:
                return jsonify({'error': 'Amount must be positive'}), 400
            expense.amount = amount
        except ValueError:
            return jsonify({'error': 'Invalid amount'}), 400
    if 'category' in data:
        expense.category = data['category']
    if 'date' in data and data['date']:
        try:
            expense.date = datetime.fromisoformat(data['date'].replace('Z', '+00:00'))
        except ValueError:
            return jsonify({'error': 'Invalid date format'}), 400
    
    expense.save()
    return jsonify(expense.to_dict())

# Export API
@app.route('/api/export/csv')
@login_required
def export_csv():
    expenses = Expense.objects(user=current_user).order_by('-date')
    
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(['Date', 'Description', 'Amount', 'Category'])
    
    for expense in expenses:
        writer.writerow([
            expense.date.strftime('%Y-%m-%d'),
            expense.description,
            expense.amount,
            expense.category
        ])
    
    output.seek(0)
    return send_file(
        io.BytesIO(output.getvalue().encode('utf-8')),
        mimetype='text/csv',
        as_attachment=True,
        download_name=f'expenses_{datetime.now().strftime("%Y%m%d")}.csv'
    )

# Statistics API
@app.route('/api/statistics', methods=['GET'])
@login_required
def get_statistics():
    expenses = Expense.objects(user=current_user)
    
    total_expenses = sum(expense.amount for expense in expenses)
    
    # Category breakdown
    categories = {}
    for expense in expenses:
        if expense.category in categories:
            categories[expense.category] += expense.amount
        else:
            categories[expense.category] = expense.amount
    
    # Monthly breakdown
    monthly_expenses = {}
    for expense in expenses:
        month_key = expense.date.strftime('%Y-%m')
        if month_key in monthly_expenses:
            monthly_expenses[month_key] += expense.amount
        else:
            monthly_expenses[month_key] = expense.amount
    
    # Sort monthly expenses by date
    sorted_monthly = sorted(monthly_expenses.items())
    
    # Get current month's expenses
    current_month = datetime.now().strftime('%Y-%m')
    current_month_expenses = monthly_expenses.get(current_month, 0)
    
    # Calculate budget usage
    budget_usage = (current_month_expenses / current_user.monthly_budget * 100) if current_user.monthly_budget > 0 else 0
    
    return jsonify({
        'total_expenses': total_expenses,
        'categories': categories,
        'monthly_expenses': dict(sorted_monthly),
        'current_month_expenses': current_month_expenses,
        'monthly_budget': current_user.monthly_budget,
        'budget_usage_percentage': budget_usage
    })

# Budget API
@app.route('/api/budgets', methods=['GET'])
@login_required
def get_budgets():
    month = request.args.get('month', datetime.now().strftime('%Y-%m'))
    budgets = Budget.objects(user=current_user, month=month)
    return jsonify([{
        'id': str(budget.id),
        'category': budget.category,
        'amount': budget.amount,
        'month': budget.month
    } for budget in budgets])

@app.route('/api/budgets', methods=['POST'])
@login_required
def add_budget():
    data = request.get_json()
    
    if not data or not all(key in data for key in ['category', 'amount', 'month']):
        return jsonify({'error': 'Missing required fields'}), 400
    
    try:
        amount = float(data['amount'])
        if amount <= 0:
            return jsonify({'error': 'Amount must be positive'}), 400
    except ValueError:
        return jsonify({'error': 'Invalid amount'}), 400
    
    # Check if budget already exists for this category and month
    existing_budget = Budget.objects(user=current_user, category=data['category'], month=data['month']).first()
    if existing_budget:
        existing_budget.amount = amount
        existing_budget.save()
        return jsonify({
            'id': str(existing_budget.id),
            'category': existing_budget.category,
            'amount': existing_budget.amount,
            'month': existing_budget.month
        })
    
    new_budget = Budget(
        category=data['category'],
        amount=amount,
        month=data['month'],
        user=current_user
    )
    new_budget.save()
    
    return jsonify({
        'id': str(new_budget.id),
        'category': new_budget.category,
        'amount': new_budget.amount,
        'month': new_budget.month
    }), 201

# Recurring Expenses API
@app.route('/api/recurring-expenses', methods=['GET'])
@login_required
def get_recurring_expenses():
    recurring_expenses = RecurringExpense.objects(user=current_user, is_active=True)
    return jsonify([{
        'id': str(expense.id),
        'description': expense.description,
        'amount': expense.amount,
        'category': expense.category,
        'frequency': expense.frequency,
        'start_date': expense.start_date.strftime('%Y-%m-%d'),
        'end_date': expense.end_date.strftime('%Y-%m-%d') if expense.end_date else None,
        'is_active': expense.is_active
    } for expense in recurring_expenses])

@app.route('/api/recurring-expenses', methods=['POST'])
@login_required
def add_recurring_expense():
    data = request.get_json()
    
    if not data or not all(key in data for key in ['description', 'amount', 'category', 'frequency']):
        return jsonify({'error': 'Missing required fields'}), 400
    
    try:
        amount = float(data['amount'])
        if amount <= 0:
            return jsonify({'error': 'Amount must be positive'}), 400
    except ValueError:
        return jsonify({'error': 'Invalid amount'}), 400
    
    new_recurring_expense = RecurringExpense(
        description=data['description'],
        amount=amount,
        category=data['category'],
        frequency=data['frequency'],
        user=current_user
    )
    
    if 'end_date' in data and data['end_date']:
        new_recurring_expense.end_date = datetime.fromisoformat(data['end_date'])
    
    new_recurring_expense.save()
    
    return jsonify({
        'id': str(new_recurring_expense.id),
        'description': new_recurring_expense.description,
        'amount': new_recurring_expense.amount,
        'category': new_recurring_expense.category,
        'frequency': new_recurring_expense.frequency,
        'start_date': new_recurring_expense.start_date.strftime('%Y-%m-%d'),
        'end_date': new_recurring_expense.end_date.strftime('%Y-%m-%d') if new_recurring_expense.end_date else None,
        'is_active': new_recurring_expense.is_active
    }), 201

# Notifications API
@app.route('/api/notifications', methods=['GET'])
@login_required
def get_notifications():
    notifications = Notification.objects(user=current_user).order_by('-created_at')
    return jsonify([notification.to_dict() for notification in notifications])

@app.route('/api/notifications/<notification_id>/read', methods=['PUT'])
@login_required
def mark_notification_read(notification_id):
    notification = Notification.objects(id=notification_id, user=current_user).first()
    if not notification:
        return jsonify({'error': 'Notification not found'}), 404
    
    notification.is_read = True
    notification.save()
    return jsonify({'message': 'Notification marked as read'})

# AI Assistant API
@app.route('/api/ai/analyze', methods=['POST'])
@login_required
def ai_analyze():
    data = request.get_json()
    if not data or 'text' not in data:
        return jsonify({'error': 'Text input required'}), 400
    
    try:
        analysis = ai_service.analyze_expense(data['text'])
        return jsonify(analysis)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/ai/categorize', methods=['POST'])
@login_required
def ai_categorize():
    data = request.get_json()
    if not data or 'description' not in data:
        return jsonify({'error': 'Description required'}), 400
    
    try:
        category = ai_service.categorize_expense(data['description'])
        return jsonify({'category': category})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/ai/anomaly-detection', methods=['GET'])
@login_required
def ai_anomaly_detection():
    try:
        anomalies = ai_service.detect_anomalies(current_user)
        return jsonify({'anomalies': anomalies})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# Settings API
@app.route('/api/settings', methods=['GET'])
@login_required
def get_settings():
    return jsonify({
        'monthly_budget': current_user.monthly_budget,
        'theme_preference': current_user.theme_preference,
        'notification_enabled': current_user.notification_enabled
    })

@app.route('/api/settings', methods=['PUT'])
@login_required
def update_settings():
    data = request.get_json()
    
    if 'monthly_budget' in data:
        try:
            budget = float(data['monthly_budget'])
            if budget < 0:
                return jsonify({'error': 'Budget cannot be negative'}), 400
            current_user.monthly_budget = budget
        except ValueError:
            return jsonify({'error': 'Invalid budget amount'}), 400
    
    if 'theme_preference' in data:
        if data['theme_preference'] not in ['light', 'dark']:
            return jsonify({'error': 'Invalid theme preference'}), 400
        current_user.theme_preference = data['theme_preference']
    
    if 'notification_enabled' in data:
        current_user.notification_enabled = data['notification_enabled']
    
    current_user.save()
    
    return jsonify({
        'monthly_budget': current_user.monthly_budget,
        'theme_preference': current_user.theme_preference,
        'notification_enabled': current_user.notification_enabled
    })

if __name__ == '__main__':
    # For local development
    app.run(debug=True, host='0.0.0.0', port=5000)
