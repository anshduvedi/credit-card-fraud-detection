#!/usr/bin/env python3
"""
Web Interface for Credit Card Fraud Detection System
This module provides a Flask-based web interface for testing the fraud detection system.
"""

from flask import Flask, render_template, request, jsonify, redirect, url_for
import json
import os
from datetime import datetime
from fraud_detector import FraudDetector
from sample_data_generator import TransactionDataGenerator
from data_processor import TransactionDataProcessor
import pandas as pd

app = Flask(__name__)
app.secret_key = 'fraud_detection_secret_key_2024'

# Initialize components
fraud_detector = FraudDetector()
data_generator = TransactionDataGenerator()
data_processor = TransactionDataProcessor()

# Global variables for session data
current_transactions = []
fraud_history = []

@app.route('/')
def index():
    """Main page with fraud detection interface"""
    return render_template('index.html')

@app.route('/detect_fraud', methods=['POST'])
def detect_fraud():
    """Process fraud detection for a single transaction"""
    try:
        # Get transaction data from form
        transaction_data = {
            'amount': float(request.form.get('amount', 0)),
            'time': int(request.form.get('time', 12)),
            'merchant_category': request.form.get('merchant_category', 'unknown'),
            'location': request.form.get('location', 'local'),
            'transaction_count': int(request.form.get('transaction_count', 1)),
            'spending_pattern': request.form.get('spending_pattern', 'normal')
        }
        
        # Process transaction
        result = fraud_detector.process_transaction(transaction_data)
        
        # Add to history
        fraud_history.append({
            'timestamp': datetime.now().isoformat(),
            'transaction': transaction_data,
            'result': result
        })
        
        return jsonify({
            'success': True,
            'result': result,
            'message': f"Fraud assessment complete. Risk level: {result['risk_level']}"
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e),
            'message': 'Error processing transaction'
        })

@app.route('/batch_detect', methods=['POST'])
def batch_detect():
    """Process fraud detection for multiple transactions"""
    try:
        # Get number of transactions to generate
        num_transactions = int(request.form.get('num_transactions', 10))
        
        # Generate sample transactions
        transactions = data_generator.generate_realistic_patterns(num_transactions)
        
        # Process each transaction
        results = []
        for transaction in transactions:
            result = fraud_detector.process_transaction(transaction)
            results.append({
                'transaction': transaction,
                'result': result
            })
        
        # Store results
        current_transactions = results
        
        return jsonify({
            'success': True,
            'results': results,
            'message': f'Processed {len(results)} transactions'
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e),
            'message': 'Error processing batch transactions'
        })

@app.route('/get_history')
def get_history():
    """Get fraud detection history"""
    return jsonify({
        'success': True,
        'history': fraud_history[-50:]  # Return last 50 transactions
    })

@app.route('/reset_detector')
def reset_detector():
    """Reset the fraud detector"""
    fraud_detector.reset_fraud_score()
    return jsonify({
        'success': True,
        'message': 'Fraud detector reset successfully'
    })

@app.route('/get_fraud_score')
def get_fraud_score():
    """Get current fraud score"""
    score_info = fraud_detector.get_fraud_score()
    return jsonify({
        'success': True,
        'score_info': score_info
    })

@app.route('/export_report')
def export_report():
    """Export fraud detection report"""
    try:
        filename = fraud_detector.export_fraud_report()
        return jsonify({
            'success': True,
            'filename': filename,
            'message': f'Report exported to {filename}'
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e),
            'message': 'Error exporting report'
        })

@app.route('/analyze_data', methods=['POST'])
def analyze_data():
    """Analyze transaction data"""
    try:
        # Get uploaded file or use generated data
        if 'file' in request.files:
            file = request.files['file']
            if file.filename:
                # Save uploaded file
                file_path = f"uploaded_{file.filename}"
                file.save(file_path)
                
                # Load and process data
                df = data_processor.load_data(file_path)
                df_processed = data_processor.preprocess_data(df)
                
                # Analyze data
                analysis = data_processor.analyze_data(df_processed)
                
                # Clean up uploaded file
                os.remove(file_path)
                
                return jsonify({
                    'success': True,
                    'analysis': analysis,
                    'message': 'Data analysis complete'
                })
        
        # Use generated data if no file uploaded
        transactions = data_generator.generate_realistic_patterns(100)
        df = pd.DataFrame(transactions)
        df_processed = data_processor.preprocess_data(df)
        analysis = data_processor.analyze_data(df_processed)
        
        return jsonify({
            'success': True,
            'analysis': analysis,
            'message': 'Generated data analysis complete'
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e),
            'message': 'Error analyzing data'
        })

@app.route('/help')
def help_page():
    """Help page with usage instructions"""
    return render_template('help.html')

if __name__ == '__main__':
    # Create templates directory if it doesn't exist
    os.makedirs('templates', exist_ok=True)
    
    # Create the HTML templates
    create_templates()
    
    print("Starting Credit Card Fraud Detection Web Interface...")
    print("Open your browser and go to: http://localhost:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)

def create_templates():
    """Create HTML templates for the web interface"""
    
    # Create index.html
    index_html = '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Credit Card Fraud Detection System</title>
    <style>
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            margin: 0;
            padding: 20px;
            background-color: #f5f5f5;
        }
        .container {
            max-width: 1200px;
            margin: 0 auto;
            background: white;
            padding: 30px;
            border-radius: 10px;
            box-shadow: 0 0 20px rgba(0,0,0,0.1);
        }
        h1 {
            color: #2c3e50;
            text-align: center;
            margin-bottom: 30px;
        }
        .section {
            margin-bottom: 30px;
            padding: 20px;
            border: 1px solid #ddd;
            border-radius: 8px;
            background-color: #fafafa;
        }
        .section h2 {
            color: #34495e;
            margin-top: 0;
        }
        .form-group {
            margin-bottom: 15px;
        }
        label {
            display: block;
            margin-bottom: 5px;
            font-weight: bold;
            color: #555;
        }
        input, select {
            width: 100%;
            padding: 10px;
            border: 1px solid #ddd;
            border-radius: 4px;
            font-size: 14px;
        }
        button {
            background-color: #3498db;
            color: white;
            padding: 12px 24px;
            border: none;
            border-radius: 4px;
            cursor: pointer;
            font-size: 16px;
            margin-right: 10px;
            margin-bottom: 10px;
        }
        button:hover {
            background-color: #2980b9;
        }
        .btn-danger {
            background-color: #e74c3c;
        }
        .btn-danger:hover {
            background-color: #c0392b;
        }
        .btn-success {
            background-color: #27ae60;
        }
        .btn-success:hover {
            background-color: #229954;
        }
        .result {
            margin-top: 20px;
            padding: 15px;
            border-radius: 4px;
            display: none;
        }
        .result.success {
            background-color: #d4edda;
            border: 1px solid #c3e6cb;
            color: #155724;
        }
        .result.error {
            background-color: #f8d7da;
            border: 1px solid #f5c6cb;
            color: #721c24;
        }
        .result.warning {
            background-color: #fff3cd;
            border: 1px solid #ffeaa7;
            color: #856404;
        }
        .result.info {
            background-color: #d1ecf1;
            border: 1px solid #bee5eb;
            color: #0c5460;
        }
        .grid {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 20px;
        }
        .fraud-score {
            font-size: 24px;
            font-weight: bold;
            text-align: center;
            padding: 20px;
            border-radius: 8px;
            margin: 10px 0;
        }
        .score-high {
            background-color: #f8d7da;
            color: #721c24;
        }
        .score-medium {
            background-color: #fff3cd;
            color: #856404;
        }
        .score-low {
            background-color: #d4edda;
            color: #155724;
        }
        .score-minimal {
            background-color: #d1ecf1;
            color: #0c5460;
        }
        .history-item {
            background: white;
            padding: 15px;
            margin: 10px 0;
            border-radius: 4px;
            border-left: 4px solid #3498db;
        }
        .history-item.high-risk {
            border-left-color: #e74c3c;
        }
        .history-item.medium-risk {
            border-left-color: #f39c12;
        }
        .history-item.low-risk {
            border-left-color: #27ae60;
        }
        .history-item.minimal-risk {
            border-left-color: #3498db;
        }
        @media (max-width: 768px) {
            .grid {
                grid-template-columns: 1fr;
            }
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>💳 Credit Card Fraud Detection System</h1>
        
        <div class="grid">
            <!-- Single Transaction Detection -->
            <div class="section">
                <h2>🔍 Single Transaction Analysis</h2>
                <form id="singleTransactionForm">
                    <div class="form-group">
                        <label for="amount">Transaction Amount ($):</label>
                        <input type="number" id="amount" name="amount" step="0.01" min="0" required>
                    </div>
                    
                    <div class="form-group">
                        <label for="time">Transaction Time (Hour 0-23):</label>
                        <input type="number" id="time" name="time" min="0" max="23" value="12" required>
                    </div>
                    
                    <div class="form-group">
                        <label for="merchant_category">Merchant Category:</label>
                        <select id="merchant_category" name="merchant_category" required>
                            <option value="grocery">Grocery Store</option>
                            <option value="gas station">Gas Station</option>
                            <option value="restaurant">Restaurant</option>
                            <option value="retail">Retail Store</option>
                            <option value="online">Online Purchase</option>
                            <option value="atm">ATM</option>
                            <option value="casino">Casino</option>
                            <option value="gambling">Gambling</option>
                            <option value="adult">Adult Services</option>
                            <option value="cryptocurrency">Cryptocurrency</option>
                            <option value="wire transfer">Wire Transfer</option>
                            <option value="unknown">Unknown</option>
                        </select>
                    </div>
                    
                    <div class="form-group">
                        <label for="location">Transaction Location:</label>
                        <select id="location" name="location" required>
                            <option value="local">Local</option>
                            <option value="nearby">Nearby</option>
                            <option value="same city">Same City</option>
                            <option value="different state">Different State</option>
                            <option value="online">Online</option>
                            <option value="atm">ATM</option>
                            <option value="foreign country">Foreign Country</option>
                            <option value="international">International</option>
                            <option value="high crime area">High Crime Area</option>
                        </select>
                    </div>
                    
                    <div class="form-group">
                        <label for="transaction_count">Recent Transactions (Last Hour):</label>
                        <input type="number" id="transaction_count" name="transaction_count" min="1" value="1" required>
                    </div>
                    
                    <div class="form-group">
                        <label for="spending_pattern">Spending Pattern:</label>
                        <select id="spending_pattern" name="spending_pattern" required>
                            <option value="normal">Normal</option>
                            <option value="regular">Regular</option>
                            <option value="expected">Expected</option>
                            <option value="irregular">Irregular</option>
                            <option value="unexpected">Unexpected</option>
                            <option value="sporadic">Sporadic</option>
                            <option value="unusual">Unusual</option>
                            <option value="suspicious">Suspicious</option>
                            <option value="anomalous">Anomalous</option>
                        </select>
                    </div>
                    
                    <button type="submit">Analyze Transaction</button>
                    <button type="button" onclick="resetForm()">Reset Form</button>
                </form>
                
                <div id="singleResult" class="result"></div>
            </div>
            
            <!-- Batch Processing -->
            <div class="section">
                <h2>📊 Batch Transaction Analysis</h2>
                <form id="batchForm">
                    <div class="form-group">
                        <label for="num_transactions">Number of Transactions to Generate:</label>
                        <input type="number" id="num_transactions" name="num_transactions" min="1" max="100" value="10" required>
                    </div>
                    
                    <button type="submit">Generate & Analyze Batch</button>
                </form>
                
                <div id="batchResult" class="result"></div>
            </div>
        </div>
        
        <!-- Current Fraud Score Display -->
        <div class="section">
            <h2>📈 Current Fraud Score</h2>
            <div id="fraudScoreDisplay" class="fraud-score score-minimal">
                Score: 0 | Risk: MINIMAL | Action: PENDING
            </div>
            <button onclick="getFraudScore()">Refresh Score</button>
            <button onclick="resetDetector()" class="btn-danger">Reset Detector</button>
        </div>
        
        <!-- Transaction History -->
        <div class="section">
            <h2>📋 Transaction History</h2>
            <button onclick="loadHistory()">Load History</button>
            <button onclick="exportReport()" class="btn-success">Export Report</button>
            <div id="historyContainer"></div>
        </div>
        
        <!-- Data Analysis -->
        <div class="section">
            <h2>📊 Data Analysis</h2>
            <form id="analysisForm" enctype="multipart/form-data">
                <div class="form-group">
                    <label for="dataFile">Upload Transaction Data (JSON/CSV):</label>
                    <input type="file" id="dataFile" name="file" accept=".json,.csv">
                </div>
                <button type="submit">Analyze Data</button>
                <button type="button" onclick="analyzeGeneratedData()">Analyze Generated Data</button>
            </form>
            <div id="analysisResult" class="result"></div>
        </div>
        
        <!-- Help Section -->
        <div class="section">
            <h2>❓ Help & Instructions</h2>
            <p><strong>How to use this system:</strong></p>
            <ul>
                <li><strong>Single Transaction:</strong> Enter transaction details and click "Analyze Transaction"</li>
                <li><strong>Batch Processing:</strong> Generate multiple random transactions for testing</li>
                <li><strong>Fraud Score:</strong> View current accumulated fraud score and risk level</li>
                <li><strong>History:</strong> View previously analyzed transactions</li>
                <li><strong>Data Analysis:</strong> Upload your own data or analyze generated data</li>
            </ul>
            <p><strong>Risk Levels:</strong></p>
            <ul>
                <li><span style="color: #e74c3c;">HIGH (80+ points):</span> Transaction blocked, manual review required</li>
                <li><span style="color: #f39c12;">MEDIUM (60-79 points):</span> Additional verification required</li>
                <li><span style="color: #27ae60;">LOW (40-59 points):</span> Transaction approved with monitoring</li>
                <li><span style="color: #3498db;">MINIMAL (0-39 points):</span> Transaction approved</li>
            </ul>
        </div>
    </div>

    <script>
        // Single transaction form submission
        document.getElementById('singleTransactionForm').addEventListener('submit', async function(e) {
            e.preventDefault();
            
            const formData = new FormData(this);
            const resultDiv = document.getElementById('singleResult');
            
            try {
                const response = await fetch('/detect_fraud', {
                    method: 'POST',
                    body: formData
                });
                
                const data = await response.json();
                
                if (data.success) {
                    displaySingleResult(data.result, resultDiv);
                    getFraudScore(); // Refresh fraud score
                    loadHistory(); // Refresh history
                } else {
                    showError(data.message, resultDiv);
                }
            } catch (error) {
                showError('Error processing transaction: ' + error.message, resultDiv);
            }
        });
        
        // Batch processing form submission
        document.getElementById('batchForm').addEventListener('submit', async function(e) {
            e.preventDefault();
            
            const formData = new FormData(this);
            const resultDiv = document.getElementById('batchResult');
            
            try {
                const response = await fetch('/batch_detect', {
                    method: 'POST',
                    body: formData
                });
                
                const data = await response.json();
                
                if (data.success) {
                    displayBatchResult(data.results, resultDiv);
                    getFraudScore(); // Refresh fraud score
                } else {
                    showError(data.message, resultDiv);
                }
            } catch (error) {
                showError('Error processing batch: ' + error.message, resultDiv);
            }
        });
        
        // Data analysis form submission
        document.getElementById('analysisForm').addEventListener('submit', async function(e) {
            e.preventDefault();
            
            const formData = new FormData(this);
            const resultDiv = document.getElementById('analysisResult');
            
            try {
                const response = await fetch('/analyze_data', {
                    method: 'POST',
                    body: formData
                });
                
                const data = await response.json();
                
                if (data.success) {
                    displayAnalysisResult(data.analysis, resultDiv);
                } else {
                    showError(data.message, resultDiv);
                }
            } catch (error) {
                showError('Error analyzing data: ' + error.message, resultDiv);
            }
        });
        
        function displaySingleResult(result, container) {
            const riskClass = getRiskClass(result.risk_level);
            container.innerHTML = `
                <div class="fraud-score ${riskClass}">
                    <div>Fraud Score: ${result.fraud_score}</div>
                    <div>Risk Level: ${result.risk_level}</div>
                    <div>Action: ${result.action}</div>
                </div>
                <h3>Recommendations:</h3>
                <ul>
                    ${result.recommendations.map(rec => `<li>${rec}</li>`).join('')}
                </ul>
            `;
            container.className = 'result success';
            container.style.display = 'block';
        }
        
        function displayBatchResult(results, container) {
            let html = `<h3>Batch Analysis Results (${results.length} transactions)</h3>`;
            
            const riskCounts = {
                'HIGH': 0,
                'MEDIUM': 0,
                'LOW': 0,
                'MINIMAL': 0
            };
            
            results.forEach((item, index) => {
                const result = item.result;
                riskCounts[result.risk_level]++;
                
                const riskClass = getRiskClass(result.risk_level);
                html += `
                    <div class="history-item ${riskClass.toLowerCase().replace('_', '-')}">
                        <strong>Transaction ${index + 1}:</strong> 
                        $${item.transaction.amount} at ${item.transaction.merchant_category} 
                        (Score: ${result.fraud_score}, Risk: ${result.risk_level})
                    </div>
                `;
            });
            
            html += `
                <h3>Summary:</h3>
                <ul>
                    <li>High Risk: ${riskCounts.HIGH}</li>
                    <li>Medium Risk: ${riskCounts.MEDIUM}</li>
                    <li>Low Risk: ${riskCounts.LOW}</li>
                    <li>Minimal Risk: ${riskCounts.MINIMAL}</li>
                </ul>
            `;
            
            container.innerHTML = html;
            container.className = 'result info';
            container.style.display = 'block';
        }
        
        function displayAnalysisResult(analysis, container) {
            let html = '<h3>Data Analysis Results</h3>';
            
            for (const [category, data] of Object.entries(analysis)) {
                html += `<h4>${category.replace('_', ' ').toUpperCase()}</h4>`;
                html += '<ul>';
                for (const [key, value] of Object.entries(data)) {
                    if (typeof value === 'number') {
                        html += `<li><strong>${key.replace('_', ' ')}:</strong> ${value.toFixed(2)}</li>`;
                    } else {
                        html += `<li><strong>${key.replace('_', ' ')}:</strong> ${value}</li>`;
                    }
                }
                html += '</ul>';
            }
            
            container.innerHTML = html;
            container.className = 'result info';
            container.style.display = 'block';
        }
        
        function getRiskClass(riskLevel) {
            switch(riskLevel) {
                case 'HIGH': return 'score-high';
                case 'MEDIUM': return 'score-medium';
                case 'LOW': return 'score-low';
                case 'MINIMAL': return 'score-minimal';
                default: return 'score-minimal';
            }
        }
        
        function showError(message, container) {
            container.innerHTML = `<p><strong>Error:</strong> ${message}</p>`;
            container.className = 'result error';
            container.style.display = 'block';
        }
        
        async function getFraudScore() {
            try {
                const response = await fetch('/get_fraud_score');
                const data = await response.json();
                
                if (data.success) {
                    const scoreInfo = data.score_info;
                    const scoreDiv = document.getElementById('fraudScoreDisplay');
                    const riskClass = getRiskClass(scoreInfo.risk_level);
                    
                    scoreDiv.innerHTML = `
                        Score: ${scoreInfo.fraud_score} | 
                        Risk: ${scoreInfo.risk_level} | 
                        Action: ${scoreInfo.action}
                    `;
                    scoreDiv.className = `fraud-score ${riskClass}`;
                }
            } catch (error) {
                console.error('Error getting fraud score:', error);
            }
        }
        
        async function resetDetector() {
            try {
                const response = await fetch('/reset_detector');
                const data = await response.json();
                
                if (data.success) {
                    getFraudScore();
                    alert('Fraud detector reset successfully');
                }
            } catch (error) {
                console.error('Error resetting detector:', error);
            }
        }
        
        async function loadHistory() {
            try {
                const response = await fetch('/get_history');
                const data = await response.json();
                
                if (data.success) {
                    const container = document.getElementById('historyContainer');
                    let html = '<h3>Recent Transactions</h3>';
                    
                    if (data.history.length === 0) {
                        html += '<p>No transactions in history.</p>';
                    } else {
                        data.history.forEach((item, index) => {
                            const result = item.result;
                            const riskClass = getRiskClass(result.risk_level);
                            html += `
                                <div class="history-item ${riskClass.toLowerCase().replace('_', '-')}">
                                    <strong>Transaction ${index + 1}:</strong> 
                                    $${item.transaction.amount} at ${item.transaction.merchant_category} 
                                    (${item.transaction.location}) - 
                                    Score: ${result.fraud_score}, Risk: ${result.risk_level}, Action: ${result.action}
                                    <br><small>Time: ${new Date(item.timestamp).toLocaleString()}</small>
                                </div>
                            `;
                        });
                    }
                    
                    container.innerHTML = html;
                }
            } catch (error) {
                console.error('Error loading history:', error);
            }
        }
        
        async function exportReport() {
            try {
                const response = await fetch('/export_report');
                const data = await response.json();
                
                if (data.success) {
                    alert(`Report exported to ${data.filename}`);
                } else {
                    alert('Error exporting report: ' + data.message);
                }
            } catch (error) {
                console.error('Error exporting report:', error);
            }
        }
        
        async function analyzeGeneratedData() {
            try {
                const response = await fetch('/analyze_data', {
                    method: 'POST',
                    body: new FormData()
                });
                
                const data = await response.json();
                
                if (data.success) {
                    displayAnalysisResult(data.analysis, document.getElementById('analysisResult'));
                } else {
                    showError(data.message, document.getElementById('analysisResult'));
                }
            } catch (error) {
                showError('Error analyzing data: ' + error.message, document.getElementById('analysisResult'));
            }
        }
        
        function resetForm() {
            document.getElementById('singleTransactionForm').reset();
            document.getElementById('singleResult').style.display = 'none';
        }
        
        // Load initial data
        window.onload = function() {
            getFraudScore();
            loadHistory();
        };
    </script>
</body>
</html>'''
    
    with open('templates/index.html', 'w') as f:
        f.write(index_html)
    
    # Create help.html
    help_html = '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Help - Credit Card Fraud Detection System</title>
    <style>
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            margin: 0;
            padding: 20px;
            background-color: #f5f5f5;
        }
        .container {
            max-width: 800px;
            margin: 0 auto;
            background: white;
            padding: 30px;
            border-radius: 10px;
            box-shadow: 0 0 20px rgba(0,0,0,0.1);
        }
        h1 {
            color: #2c3e50;
            text-align: center;
        }
        h2 {
            color: #34495e;
            border-bottom: 2px solid #3498db;
            padding-bottom: 10px;
        }
        .back-button {
            background-color: #3498db;
            color: white;
            padding: 10px 20px;
            text-decoration: none;
            border-radius: 4px;
            display: inline-block;
            margin-bottom: 20px;
        }
        .back-button:hover {
            background-color: #2980b9;
        }
        .feature-list {
            background-color: #f8f9fa;
            padding: 15px;
            border-radius: 5px;
            margin: 10px 0;
        }
        .risk-level {
            padding: 10px;
            margin: 5px 0;
            border-radius: 4px;
            border-left: 4px solid;
        }
        .risk-high {
            background-color: #f8d7da;
            border-left-color: #e74c3c;
        }
        .risk-medium {
            background-color: #fff3cd;
            border-left-color: #f39c12;
        }
        .risk-low {
            background-color: #d4edda;
            border-left-color: #27ae60;
        }
        .risk-minimal {
            background-color: #d1ecf1;
            border-left-color: #3498db;
        }
        code {
            background-color: #f1f2f6;
            padding: 2px 6px;
            border-radius: 3px;
            font-family: 'Courier New', monospace;
        }
    </style>
</head>
<body>
    <div class="container">
        <a href="/" class="back-button">← Back to Main Interface</a>
        
        <h1>Help & Documentation</h1>
        
        <h2>System Overview</h2>
        <p>The Credit Card Fraud Detection System uses AIML (Artificial Intelligence Markup Language) patterns to analyze transactions and detect potential fraud. The system evaluates multiple factors and assigns a fraud score to each transaction.</p>
        
        <h2>How It Works</h2>
        <div class="feature-list">
            <h3>Fraud Detection Process:</h3>
            <ol>
                <li><strong>Transaction Analysis:</strong> The system analyzes various transaction attributes</li>
                <li><strong>Pattern Matching:</strong> AIML patterns match transaction characteristics to known fraud indicators</li>
                <li><strong>Score Calculation:</strong> Points are assigned based on risk factors</li>
                <li><strong>Risk Assessment:</strong> Total score determines risk level and recommended action</li>
            </ol>
        </div>
        
        <h2>Risk Factors</h2>
        <div class="feature-list">
            <h3>Transaction Amount:</h3>
            <ul>
                <li><strong>High Amount (>$10,000):</strong> +30 points</li>
                <li><strong>Medium Amount ($5,000-$10,000):</strong> +15 points</li>
                <li><strong>Normal Amount ($1,000-$5,000):</strong> +5 points</li>
                <li><strong>Low Amount (<$1,000):</strong> +0 points</li>
            </ul>
            
            <h3>Transaction Time:</h3>
            <ul>
                <li><strong>Late Night (10 PM - 5 AM):</strong> +20-25 points</li>
                <li><strong>Business Hours (9 AM - 5 PM):</strong> +2 points</li>
            </ul>
            
            <h3>Merchant Category:</h3>
            <ul>
                <li><strong>High Risk (Casino, Gambling, Adult):</strong> +35-40 points</li>
                <li><strong>Medium Risk (Online, ATM, Cryptocurrency):</strong> +8-30 points</li>
                <li><strong>Low Risk (Grocery, Gas Station, Retail):</strong> +1-3 points</li>
            </ul>
            
            <h3>Location:</h3>
            <ul>
                <li><strong>Foreign Country:</strong> +20 points</li>
                <li><strong>High Crime Area:</strong> +25 points</li>
                <li><strong>Online/ATM:</strong> +5-8 points</li>
                <li><strong>Local:</strong> +2 points</li>
            </ul>
            
            <h3>Transaction Frequency:</h3>
            <ul>
                <li><strong>Very High (>10 transactions):</strong> +50 points</li>
                <li><strong>High (5-10 transactions):</strong> +30 points</li>
                <li><strong>Moderate (3-5 transactions):</strong> +15 points</li>
                <li><strong>Normal (1-3 transactions):</strong> +2 points</li>
            </ul>
        </div>
        
        <h2>Risk Levels</h2>
        <div class="risk-level risk-high">
            <strong>HIGH RISK (80+ points):</strong> Transaction blocked, manual review required
        </div>
        <div class="risk-level risk-medium">
            <strong>MEDIUM RISK (60-79 points):</strong> Additional verification required
        </div>
        <div class="risk-level risk-low">
            <strong>LOW RISK (40-59 points):</strong> Transaction approved with monitoring
        </div>
        <div class="risk-level risk-minimal">
            <strong>MINIMAL RISK (0-39 points):</strong> Transaction approved
        </div>
        
        <h2>Features</h2>
        <div class="feature-list">
            <h3>Single Transaction Analysis:</h3>
            <ul>
                <li>Analyze individual transactions in real-time</li>
                <li>Get immediate fraud assessment and recommendations</li>
                <li>View detailed risk breakdown</li>
            </ul>
            
            <h3>Batch Processing:</h3>
            <ul>
                <li>Generate and analyze multiple transactions</li>
                <li>View summary statistics and risk distribution</li>
                <li>Test system performance with various scenarios</li>
            </ul>
            
            <h3>Data Analysis:</h3>
            <ul>
                <li>Upload your own transaction data (JSON/CSV)</li>
                <li>Generate comprehensive analysis reports</li>
                <li>View statistical summaries and patterns</li>
            </ul>
            
            <h3>History & Reporting:</h3>
            <ul>
                <li>View transaction history and results</li>
                <li>Export detailed fraud detection reports</li>
                <li>Track system performance over time</li>
            </ul>
        </div>
        
        <h2>File Formats</h2>
        <div class="feature-list">
            <h3>Supported Input Formats:</h3>
            <ul>
                <li><strong>JSON:</strong> Array of transaction objects</li>
                <li><strong>CSV:</strong> Comma-separated values with headers</li>
            </ul>
            
            <h3>Required Fields:</h3>
            <ul>
                <li><code>amount</code> - Transaction amount (number)</li>
                <li><code>time</code> - Hour of day (0-23)</li>
                <li><code>merchant_category</code> - Merchant type (string)</li>
                <li><code>location</code> - Transaction location (string)</li>
                <li><code>transaction_count</code> - Recent transaction count (number)</li>
                <li><code>spending_pattern</code> - Spending pattern (string)</li>
                <li><code>is_fraud</code> - Actual fraud status (boolean, optional)</li>
            </ul>
        </div>
        
        <h2>Troubleshooting</h2>
        <div class="feature-list">
            <h3>Common Issues:</h3>
            <ul>
                <li><strong>Form Validation Errors:</strong> Ensure all required fields are filled</li>
                <li><strong>File Upload Issues:</strong> Check file format and required fields</li>
                <li><strong>High Memory Usage:</strong> Reduce batch size for large datasets</li>
                <li><strong>Slow Performance:</strong> Clear transaction history periodically</li>
            </ul>
            
            <h3>Performance Tips:</h3>
            <ul>
                <li>Use batch processing for multiple transactions</li>
                <li>Reset fraud detector between different analysis sessions</li>
                <li>Export reports regularly to manage memory usage</li>
                <li>Use generated data for testing before uploading real data</li>
            </ul>
        </div>
        
        <h2>API Endpoints</h2>
        <div class="feature-list">
            <h3>Available Endpoints:</h3>
            <ul>
                <li><code>POST /detect_fraud</code> - Analyze single transaction</li>
                <li><code>POST /batch_detect</code> - Process multiple transactions</li>
                <li><code>GET /get_history</code> - Retrieve transaction history</li>
                <li><code>GET /reset_detector</code> - Reset fraud detector</li>
                <li><code>GET /get_fraud_score</code> - Get current fraud score</li>
                <li><code>GET /export_report</code> - Export fraud report</li>
                <li><code>POST /analyze_data</code> - Analyze uploaded data</li>
            </ul>
        </div>
        
        <h2>Contact & Support</h2>
        <p>For technical support or questions about the fraud detection system, please refer to the system documentation or contact the development team.</p>
        
        <p><em>Last updated: December 2024</em></p>
    </div>
</body>
</html>'''
    
    with open('templates/help.html', 'w') as f:
        f.write(help_html)
