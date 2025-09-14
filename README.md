# Credit Card Fraud Detection System using AIML

A comprehensive credit card fraud detection system built using AIML (Artificial Intelligence Markup Language) patterns and Python. This system analyzes transaction data in real-time to identify potentially fraudulent activities.

## 🚀 Features

- **Real-time Fraud Detection**: Analyze individual transactions instantly
- **Batch Processing**: Process multiple transactions simultaneously
- **AIML Pattern Matching**: Uses intelligent pattern recognition for fraud detection
- **Web Interface**: User-friendly web interface for testing and analysis
- **Data Analysis**: Comprehensive data analysis and reporting
- **Risk Scoring**: Multi-factor risk assessment with detailed scoring
- **Export Reports**: Generate detailed fraud detection reports
- **Sample Data Generation**: Built-in data generator for testing

## 📋 Requirements

- Python 3.8 or higher
- Flask 2.3.3
- pandas 2.0.3
- numpy 1.24.3
- scikit-learn 1.3.0
- matplotlib 3.7.2 (optional, for visualizations)

## 🛠️ Installation

1. **Clone or download the project files**

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**:
   ```bash
   python web_interface.py
   ```

4. **Open your browser** and navigate to:
   ```
   http://localhost:5000
   ```

## 📁 Project Structure

```
credit-card-fraud/
├── fraud_detection.aiml          # AIML patterns for fraud detection
├── fraud_detector.py             # Main fraud detection logic
├── sample_data_generator.py      # Sample data generation
├── data_processor.py             # Data processing utilities
├── web_interface.py              # Flask web application
├── config.py                     # Configuration settings
├── requirements.txt              # Python dependencies
├── README.md                     # This file
└── templates/                    # HTML templates
    ├── index.html               # Main interface
    └── help.html                # Help documentation
```

## 🎯 How It Works

### Fraud Detection Process

1. **Transaction Analysis**: The system analyzes various transaction attributes:
   - Amount
   - Time of day
   - Merchant category
   - Location
   - Transaction frequency
   - Spending patterns

2. **Pattern Matching**: AIML patterns match transaction characteristics to known fraud indicators

3. **Score Calculation**: Points are assigned based on risk factors:
   - **High Amount (>$10,000)**: +30 points
   - **Late Night (10 PM - 5 AM)**: +20-25 points
   - **High-Risk Merchant (Casino, Gambling)**: +35-40 points
   - **Foreign Country**: +20 points
   - **High Frequency (>10 transactions)**: +50 points

4. **Risk Assessment**: Total score determines risk level:
   - **HIGH (80+ points)**: Transaction blocked, manual review required
   - **MEDIUM (60-79 points)**: Additional verification required
   - **LOW (40-59 points)**: Transaction approved with monitoring
   - **MINIMAL (0-39 points)**: Transaction approved

## 🖥️ Usage

### Web Interface

1. **Single Transaction Analysis**:
   - Enter transaction details
   - Click "Analyze Transaction"
   - View fraud score and recommendations

2. **Batch Processing**:
   - Specify number of transactions to generate
   - Click "Generate & Analyze Batch"
   - View summary statistics

3. **Data Analysis**:
   - Upload your own data (JSON/CSV)
   - Or analyze generated sample data
   - View comprehensive analysis reports

4. **History & Reports**:
   - View transaction history
   - Export detailed reports
   - Track system performance

### Command Line Usage

```python
from fraud_detector import FraudDetector

# Initialize detector
detector = FraudDetector()

# Analyze transaction
transaction = {
    'amount': 5000,
    'time': 23,
    'merchant_category': 'casino',
    'location': 'foreign_country',
    'transaction_count': 8,
    'spending_pattern': 'unusual'
}

result = detector.process_transaction(transaction)
print(f"Fraud Score: {result['fraud_score']}")
print(f"Risk Level: {result['risk_level']}")
print(f"Action: {result['action']}")
```

## 📊 Sample Data

The system includes a built-in data generator that creates realistic transaction data:

```python
from sample_data_generator import TransactionDataGenerator

# Generate sample data
generator = TransactionDataGenerator()
transactions = generator.generate_realistic_patterns(100)

# Save to file
generator.save_dataset(transactions, "sample_data.json")
```

## 🔧 Configuration

The system can be configured through the `config.py` file:

- **Fraud Thresholds**: Adjust risk level thresholds
- **Risk Weights**: Modify scoring weights for different factors
- **Merchant Categories**: Add or modify merchant risk categories
- **Time Patterns**: Adjust time-based risk patterns

## 📈 Data Analysis

The system provides comprehensive data analysis capabilities:

- **Statistical Analysis**: Mean, median, standard deviation
- **Risk Distribution**: Fraud rate by category
- **Pattern Analysis**: Time and location patterns
- **Visualizations**: Charts and graphs (requires matplotlib)

## 🚨 Risk Factors

### Amount-Based Risks
- Very high amounts (>$10,000)
- Unusual amount patterns
- Round number amounts

### Time-Based Risks
- Late night transactions (10 PM - 5 AM)
- Unusual transaction times
- Rapid successive transactions

### Merchant-Based Risks
- High-risk merchants (casino, gambling, adult)
- Cryptocurrency transactions
- Wire transfers

### Location-Based Risks
- Foreign country transactions
- High crime areas
- Unusual locations

### Pattern-Based Risks
- Unusual spending patterns
- Irregular transaction behavior
- Anomalous activity

## 📝 API Endpoints

- `POST /detect_fraud` - Analyze single transaction
- `POST /batch_detect` - Process multiple transactions
- `GET /get_history` - Retrieve transaction history
- `GET /reset_detector` - Reset fraud detector
- `GET /get_fraud_score` - Get current fraud score
- `GET /export_report` - Export fraud report
- `POST /analyze_data` - Analyze uploaded data

## 🔍 File Formats

### Supported Input Formats
- **JSON**: Array of transaction objects
- **CSV**: Comma-separated values with headers

### Required Fields
- `amount` - Transaction amount (number)
- `time` - Hour of day (0-23)
- `merchant_category` - Merchant type (string)
- `location` - Transaction location (string)
- `transaction_count` - Recent transaction count (number)
- `spending_pattern` - Spending pattern (string)
- `is_fraud` - Actual fraud status (boolean, optional)

## 🛡️ Security Features

- Input validation and sanitization
- Rate limiting for API endpoints
- Secure session management
- File upload restrictions
- Error handling and logging

## 🧪 Testing

The system includes comprehensive testing capabilities:

1. **Unit Tests**: Test individual components
2. **Integration Tests**: Test complete workflows
3. **Performance Tests**: Test with large datasets
4. **Accuracy Tests**: Validate fraud detection accuracy

## 📊 Performance

- **Real-time Processing**: Sub-second response times
- **Batch Processing**: Handle thousands of transactions
- **Memory Efficient**: Optimized for large datasets
- **Scalable**: Can be deployed in production environments

## 🔮 Future Enhancements

- Machine learning integration
- Real-time data streaming
- Advanced pattern recognition
- Mobile application
- API rate limiting
- Database integration
- Advanced reporting

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new features
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Support

For technical support or questions:

1. Check the help documentation in the web interface
2. Review the code comments and documentation
3. Create an issue in the project repository

## 📚 Documentation

- **AIML Patterns**: See `fraud_detection.aiml` for pattern definitions
- **API Documentation**: Available in the web interface
- **Configuration**: See `config.py` for all settings
- **Examples**: Check the sample data generator

## 🏆 Acknowledgments

- AIML community for pattern language support
- Flask framework for web interface
- Python data science ecosystem
- Open source contributors

---

**Note**: This is a demonstration system for educational purposes. For production use, additional security measures, compliance requirements, and performance optimizations should be implemented.
