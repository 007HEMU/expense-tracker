// Expense Tracker - Main JavaScript

document.addEventListener('DOMContentLoaded', function() {
    // Initialize the application
    initApp();
});

function initApp() {
    // Initialize tooltips and other Bootstrap components
    initComponents();
    
    // Initialize charts if on dashboard/analytics page
    if (document.querySelector('.chart-container')) {
        initCharts();
    }
    
    // Initialize form handlers
    initFormHandlers();
    
    // Initialize real-time updates
    initRealTimeUpdates();
}

function initComponents() {
    // Initialize any Bootstrap components
    if (typeof bootstrap !== 'undefined') {
        // Initialize tooltips
        const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
        tooltipTriggerList.map(function (tooltipTriggerEl) {
            return new bootstrap.Tooltip(tooltipTriggerEl);
        });
        
        // Initialize popovers
        const popoverTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="popover"]'));
        popoverTriggerList.map(function (popoverTriggerEl) {
            return new bootstrap.Popover(popoverTriggerEl);
        });
    }
}

function initCharts() {
    // Initialize Chart.js charts
    const chartElements = document.querySelectorAll('canvas[data-chart]');
    
    chartElements.forEach(canvas => {
        const chartType = canvas.dataset.chart;
        const chartData = JSON.parse(canvas.dataset.chartData || '{}');
        
        createChart(canvas, chartType, chartData);
    });
}

function createChart(canvas, type, data) {
    const ctx = canvas.getContext('2d');
    
    const config = {
        type: type,
        data: data,
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    position: 'bottom',
                },
                tooltip: {
                    mode: 'index',
                    intersect: false,
                }
            },
            scales: {
                y: {
                    beginAtZero: true,
                    ticks: {
                        callback: function(value) {
                            return '$' + value.toLocaleString();
                        }
                    }
                }
            }
        }
    };
    
    new Chart(ctx, config);
}

function initFormHandlers() {
    // Handle expense form submission
    const expenseForm = document.getElementById('expense-form');
    if (expenseForm) {
        expenseForm.addEventListener('submit', handleExpenseSubmit);
    }
    
    // Handle AI categorization
    const descriptionInput = document.getElementById('description');
    if (descriptionInput) {
        descriptionInput.addEventListener('blur', handleAICategorization);
    }
    
    // Handle natural language input
    const naturalLanguageInput = document.getElementById('natural-language-input');
    if (naturalLanguageInput) {
        naturalLanguageInput.addEventListener('input', handleNaturalLanguageInput);
    }
}

async function handleExpenseSubmit(event) {
    event.preventDefault();
    
    const form = event.target;
    const formData = new FormData(form);
    const submitBtn = form.querySelector('button[type="submit"]');
    const originalText = submitBtn.textContent;
    
    try {
        // Show loading state
        submitBtn.disabled = true;
        submitBtn.innerHTML = '<span class="spinner"></span> Saving...';
        
        const response = await fetch('/api/expenses', {
            method: 'POST',
            body: formData
        });
        
        if (response.ok) {
            const result = await response.json();
            showAlert('Expense added successfully!', 'success');
            form.reset();
            
            // Refresh the page or update the expense list
            setTimeout(() => {
                window.location.reload();
            }, 1000);
        } else {
            const error = await response.json();
            showAlert(error.error || 'Failed to add expense', 'danger');
        }
    } catch (error) {
        showAlert('An error occurred while saving the expense', 'danger');
        console.error('Error:', error);
    } finally {
        // Reset button state
        submitBtn.disabled = false;
        submitBtn.textContent = originalText;
    }
}

async function handleAICategorization(event) {
    const description = event.target.value.trim();
    const amountInput = document.getElementById('amount');
    const categoryInput = document.getElementById('category');
    
    if (!description || !amountInput.value) return;
    
    try {
        const response = await fetch('/api/ai/categorize', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                description: description,
                amount: parseFloat(amountInput.value)
            })
        });
        
        if (response.ok) {
            const result = await response.json();
            if (result.category && categoryInput) {
                categoryInput.value = result.category;
                showAlert(`AI suggested category: ${result.category}`, 'info');
            }
        }
    } catch (error) {
        console.error('AI categorization error:', error);
    }
}

async function handleNaturalLanguageInput(event) {
    const text = event.target.value.trim();
    const suggestionBox = document.getElementById('ai-suggestions');
    
    if (!text || text.length < 10) {
        if (suggestionBox) suggestionBox.style.display = 'none';
        return;
    }
    
    try {
        const response = await fetch('/api/ai/natural-language', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ text: text })
        });
        
        if (response.ok) {
            const result = await response.json();
            if (suggestionBox && result.description) {
                suggestionBox.innerHTML = `
                    <div class="alert alert-info">
                        <strong>AI Suggestion:</strong><br>
                        Description: ${result.description}<br>
                        Amount: $${result.amount}<br>
                        Category: ${result.category}
                        <button class="btn btn-sm btn-primary mt-2" onclick="useAISuggestion('${result.description}', ${result.amount}, '${result.category}')">
                            Use This
                        </button>
                    </div>
                `;
                suggestionBox.style.display = 'block';
            }
        }
    } catch (error) {
        console.error('Natural language processing error:', error);
    }
}

function useAISuggestion(description, amount, category) {
    const descriptionInput = document.getElementById('description');
    const amountInput = document.getElementById('amount');
    const categoryInput = document.getElementById('category');
    
    if (descriptionInput) descriptionInput.value = description;
    if (amountInput) amountInput.value = amount;
    if (categoryInput) categoryInput.value = category;
    
    // Hide suggestion box
    const suggestionBox = document.getElementById('ai-suggestions');
    if (suggestionBox) suggestionBox.style.display = 'none';
}

function initRealTimeUpdates() {
    // Set up real-time updates for dashboard stats
    if (window.location.pathname === '/dashboard') {
        setInterval(updateDashboardStats, 30000); // Update every 30 seconds
    }
}

async function updateDashboardStats() {
    try {
        const response = await fetch('/api/statistics');
        if (response.ok) {
            const stats = await response.json();
            updateStatsDisplay(stats);
        }
    } catch (error) {
        console.error('Error updating stats:', error);
    }
}

function updateStatsDisplay(stats) {
    // Update total expenses
    const totalElement = document.getElementById('total-expenses');
    if (totalElement) {
        totalElement.textContent = '$' + stats.total_expenses.toLocaleString();
    }
    
    // Update monthly average
    const avgElement = document.getElementById('monthly-average');
    if (avgElement) {
        avgElement.textContent = '$' + stats.monthly_average.toLocaleString();
    }
    
    // Update category breakdown
    const categoryElement = document.getElementById('top-category');
    if (categoryElement && stats.top_category) {
        categoryElement.textContent = stats.top_category;
    }
}

function showAlert(message, type = 'info') {
    const alertContainer = document.getElementById('alert-container') || createAlertContainer();
    
    const alertId = 'alert-' + Date.now();
    const alertHtml = `
        <div id="${alertId}" class="alert alert-${type} alert-dismissible fade show" role="alert">
            ${message}
            <button type="button" class="btn-close" data-bs-dismiss="alert" aria-label="Close"></button>
        </div>
    `;
    
    alertContainer.insertAdjacentHTML('beforeend', alertHtml);
    
    // Auto-remove after 5 seconds
    setTimeout(() => {
        const alert = document.getElementById(alertId);
        if (alert) {
            alert.remove();
        }
    }, 5000);
}

function createAlertContainer() {
    const container = document.createElement('div');
    container.id = 'alert-container';
    container.className = 'position-fixed top-0 end-0 p-3';
    container.style.zIndex = '1050';
    document.body.appendChild(container);
    return container;
}

// Utility functions
function formatCurrency(amount) {
    return new Intl.NumberFormat('en-US', {
        style: 'currency',
        currency: 'USD'
    }).format(amount);
}

function formatDate(dateString) {
    return new Date(dateString).toLocaleDateString('en-US', {
        year: 'numeric',
        month: 'short',
        day: 'numeric'
    });
}

// Export functions for use in templates
window.ExpenseTracker = {
    showAlert,
    formatCurrency,
    formatDate,
    handleExpenseSubmit,
    handleAICategorization,
    handleNaturalLanguageInput,
    useAISuggestion
};
