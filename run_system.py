#!/usr/bin/env python3
"""
Main entry point for the Credit Card Fraud Detection System
This script provides a command-line interface to run the system.
"""

import sys
import os
import argparse
from datetime import datetime

def main():
    """Main function for running the fraud detection system"""
    parser = argparse.ArgumentParser(
        description='Credit Card Fraud Detection System using AIML',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python run_system.py --web                    # Start web interface
  python run_system.py --demo                   # Run demo with sample data
  python run_system.py --test                   # Run system tests
  python run_system.py --generate-data 100      # Generate 100 sample transactions
  python run_system.py --analyze data.json     # Analyze data from file
        """
    )
    
    parser.add_argument('--web', action='store_true',
                       help='Start the web interface')
    parser.add_argument('--demo', action='store_true',
                       help='Run demo with sample transactions')
    parser.add_argument('--test', action='store_true',
                       help='Run system tests')
    parser.add_argument('--generate-data', type=int, metavar='N',
                       help='Generate N sample transactions')
    parser.add_argument('--analyze', type=str, metavar='FILE',
                       help='Analyze data from file')
    parser.add_argument('--port', type=int, default=5000,
                       help='Port for web interface (default: 5000)')
    parser.add_argument('--host', type=str, default='0.0.0.0',
                       help='Host for web interface (default: 0.0.0.0)')
    parser.add_argument('--debug', action='store_true',
                       help='Enable debug mode')
    
    args = parser.parse_args()
    
    # If no arguments provided, show help
    if len(sys.argv) == 1:
        parser.print_help()
        return
    
    print("Credit Card Fraud Detection System")
    print("=" * 50)
    print(f"Started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print()
    
    try:
        if args.web:
            start_web_interface(args.host, args.port, args.debug)
        elif args.demo:
            run_demo()
        elif args.test:
            run_tests()
        elif args.generate_data:
            generate_sample_data(args.generate_data)
        elif args.analyze:
            analyze_data_file(args.analyze)
        else:
            print("No valid action specified. Use --help for usage information.")
            
    except KeyboardInterrupt:
        print("\n\nSystem stopped by user.")
    except Exception as e:
        print(f"\nError: {e}")
        if args.debug:
            import traceback
            traceback.print_exc()

def start_web_interface(host, port, debug):
    """Start the web interface"""
    print(f"Starting web interface on http://{host}:{port}")
    print("Press Ctrl+C to stop the server")
    print()
    
    try:
        from web_interface import app
        app.run(host=host, port=port, debug=debug)
    except ImportError as e:
        print(f"Error importing web interface: {e}")
        print("Make sure all dependencies are installed: pip install -r requirements.txt")
    except Exception as e:
        print(f"Error starting web interface: {e}")

def run_demo():
    """Run demo with sample transactions"""
    print("Running fraud detection demo...")
    print()
    
    try:
        from fraud_detector import FraudDetector
        from sample_data_generator import TransactionDataGenerator
        
        # Initialize components
        detector = FraudDetector()
        generator = TransactionDataGenerator()
        
        # Generate sample transactions
        print("Generating sample transactions...")
        transactions = generator.generate_realistic_patterns(10)
        
        print(f"Analyzing {len(transactions)} transactions...")
        print("-" * 60)
        
        # Process each transaction
        for i, transaction in enumerate(transactions, 1):
            print(f"\nTransaction {i}:")
            print(f"  Amount: ${transaction['amount']}")
            print(f"  Time: {transaction['time']}:00")
            print(f"  Merchant: {transaction['merchant_category']}")
            print(f"  Location: {transaction['location']}")
            print(f"  Frequency: {transaction['transaction_count']} transactions")
            print(f"  Pattern: {transaction['spending_pattern']}")
            
            # Analyze transaction
            result = detector.process_transaction(transaction)
            
            # Display results
            risk_color = get_risk_color(result['risk_level'])
            print(f"  Result: {risk_color}{result['risk_level']} RISK{chr(27)}[0m")
            print(f"  Score: {result['fraud_score']} points")
            print(f"  Action: {result['action']}")
            print(f"  Recommendations: {', '.join(result['recommendations'][:2])}")
        
        # Export report
        print("\n" + "=" * 60)
        print("Exporting fraud detection report...")
        report_file = detector.export_fraud_report()
        print(f"Report saved to: {report_file}")
        
    except ImportError as e:
        print(f"Error importing modules: {e}")
        print("Make sure all dependencies are installed: pip install -r requirements.txt")
    except Exception as e:
        print(f"Error running demo: {e}")

def run_tests():
    """Run system tests"""
    print("Running system tests...")
    print()
    
    try:
        # Test fraud detector
        print("Testing fraud detector...")
        from fraud_detector import FraudDetector
        
        detector = FraudDetector()
        
        # Test legitimate transaction
        legit_transaction = {
            'amount': 50,
            'time': 14,
            'merchant_category': 'grocery',
            'location': 'local',
            'transaction_count': 1,
            'spending_pattern': 'normal'
        }
        
        result = detector.process_transaction(legit_transaction)
        assert result['risk_level'] in ['MINIMAL', 'LOW'], "Legitimate transaction should be low risk"
        print("✓ Legitimate transaction test passed")
        
        # Test fraudulent transaction
        fraud_transaction = {
            'amount': 15000,
            'time': 23,
            'merchant_category': 'casino',
            'location': 'foreign_country',
            'transaction_count': 12,
            'spending_pattern': 'unusual'
        }
        
        result = detector.process_transaction(fraud_transaction)
        assert result['risk_level'] in ['HIGH', 'MEDIUM'], "Fraudulent transaction should be high risk"
        print("✓ Fraudulent transaction test passed")
        
        # Test data generator
        print("Testing data generator...")
        from sample_data_generator import TransactionDataGenerator
        
        generator = TransactionDataGenerator()
        transactions = generator.generate_realistic_patterns(5)
        assert len(transactions) == 5, "Should generate correct number of transactions"
        print("✓ Data generator test passed")
        
        # Test data processor
        print("Testing data processor...")
        from data_processor import TransactionDataProcessor
        
        processor = TransactionDataProcessor()
        df = processor.preprocess_data(transactions)
        assert len(df) == 5, "Should process all transactions"
        print("✓ Data processor test passed")
        
        print("\nAll tests passed! ✓")
        
    except ImportError as e:
        print(f"Error importing modules: {e}")
        print("Make sure all dependencies are installed: pip install -r requirements.txt")
    except Exception as e:
        print(f"Test failed: {e}")

def generate_sample_data(num_transactions):
    """Generate sample data"""
    print(f"Generating {num_transactions} sample transactions...")
    
    try:
        from sample_data_generator import TransactionDataGenerator
        
        generator = TransactionDataGenerator()
        transactions = generator.generate_realistic_patterns(num_transactions)
        
        # Save to files
        generator.save_dataset(transactions, "generated_transactions.json")
        generator.save_dataset_csv(transactions, "generated_transactions.csv")
        
        # Analyze the data
        analysis = generator.analyze_dataset(transactions)
        
        print(f"Generated {len(transactions)} transactions")
        print(f"Fraud rate: {analysis['fraud_rate']:.2f}%")
        print(f"Average amount: ${analysis['average_amount']:.2f}")
        print(f"Files saved: generated_transactions.json, generated_transactions.csv")
        
    except ImportError as e:
        print(f"Error importing modules: {e}")
        print("Make sure all dependencies are installed: pip install -r requirements.txt")
    except Exception as e:
        print(f"Error generating data: {e}")

def analyze_data_file(filename):
    """Analyze data from file"""
    print(f"Analyzing data from {filename}...")
    
    if not os.path.exists(filename):
        print(f"Error: File {filename} not found")
        return
    
    try:
        from data_processor import TransactionDataProcessor
        
        processor = TransactionDataProcessor()
        df = processor.load_data(filename)
        df_processed = processor.preprocess_data(df)
        analysis = processor.analyze_data(df_processed)
        
        print("\nAnalysis Results:")
        print("-" * 30)
        for category, stats in analysis.items():
            print(f"\n{category.upper()}:")
            for key, value in stats.items():
                if isinstance(value, float):
                    print(f"  {key}: {value:.2f}")
                else:
                    print(f"  {key}: {value}")
        
        # Generate report
        report_file = f"analysis_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        processor.generate_report(df_processed, report_file)
        print(f"\nReport saved to: {report_file}")
        
    except ImportError as e:
        print(f"Error importing modules: {e}")
        print("Make sure all dependencies are installed: pip install -r requirements.txt")
    except Exception as e:
        print(f"Error analyzing data: {e}")

def get_risk_color(risk_level):
    """Get ANSI color code for risk level"""
    colors = {
        'HIGH': '\033[91m',      # Red
        'MEDIUM': '\033[93m',    # Yellow
        'LOW': '\033[92m',       # Green
        'MINIMAL': '\033[94m'    # Blue
    }
    return colors.get(risk_level, '\033[0m')

if __name__ == '__main__':
    main()
