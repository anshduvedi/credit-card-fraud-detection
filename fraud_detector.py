#!/usr/bin/env python3
"""
Credit Card Fraud Detection System using AIML
This module provides a Python backend for processing AIML-based fraud detection patterns.
"""

import os
import json
import logging
from datetime import datetime
from typing import Dict, List, Optional, Tuple
import pandas as pd

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class FraudDetector:
    """
    Credit Card Fraud Detection System using AIML patterns
    """
    
    def __init__(self, aiml_file_path: str = "fraud_detection.aiml"):
        """
        Initialize the fraud detector with AIML file
        
        Args:
            aiml_file_path (str): Path to the AIML file containing fraud detection patterns
        """
        self.aiml_file_path = aiml_file_path
        self.fraud_score = 0
        self.risk_level = "UNKNOWN"
        self.action = "PENDING"
        self.transaction_history = []
        self.fraud_patterns = self._load_aiml_patterns()
        
    def _load_aiml_patterns(self) -> Dict:
        """
        Load and parse AIML patterns for fraud detection
        
        Returns:
            Dict: Parsed fraud detection patterns
        """
        patterns = {
            "amount_thresholds": {
                "high": 10000,
                "medium": 5000,
                "low": 1000
            },
            "time_risks": {
                "late_night": (22, 23),
                "early_morning": (0, 5)
            },
            "merchant_risks": {
                "casino": 40,
                "gambling": 40,
                "adult": 35,
                "cryptocurrency": 30,
                "wire_transfer": 25,
                "gas_station": 3,
                "grocery": 1,
                "unknown": 10
            },
            "location_risks": {
                "foreign_country": 20,
                "high_crime_area": 25,
                "atm": 5,
                "online": 8,
                "local": 2
            },
            "frequency_risks": {
                "very_high": (10, 50),
                "high": (5, 30),
                "moderate": (3, 15),
                "normal": (0, 2)
            },
            "pattern_risks": {
                "unusual": 35,
                "irregular": 25,
                "normal": 1
            }
        }
        return patterns
    
    def analyze_transaction_amount(self, amount: float) -> int:
        """
        Analyze transaction amount for fraud indicators
        
        Args:
            amount (float): Transaction amount
            
        Returns:
            int: Fraud score points added
        """
        points = 0
        
        if amount > self.fraud_patterns["amount_thresholds"]["high"]:
            points = 30
            logger.info(f"High amount detected: ${amount}. Adding {points} points to fraud score.")
        elif amount > self.fraud_patterns["amount_thresholds"]["medium"]:
            points = 15
            logger.info(f"Moderate high amount: ${amount}. Adding {points} points to fraud score.")
        elif amount > self.fraud_patterns["amount_thresholds"]["low"]:
            points = 5
            logger.info(f"Normal amount range: ${amount}. Adding {points} points to fraud score.")
        else:
            logger.info(f"Low amount: ${amount}. No additional fraud points.")
        
        self.fraud_score += points
        return points
    
    def analyze_transaction_time(self, hour: int) -> int:
        """
        Analyze transaction time for fraud indicators
        
        Args:
            hour (int): Hour of transaction (0-23)
            
        Returns:
            int: Fraud score points added
        """
        points = 0
        
        if hour >= 22 or hour <= 5:
            if hour >= 22:
                points = 25
                logger.info(f"Late night transaction at {hour}:00. Adding {points} points to fraud score.")
            else:
                points = 20
                logger.info(f"Early morning transaction at {hour}:00. Adding {points} points to fraud score.")
        else:
            points = 2
            logger.info(f"Normal business hours transaction at {hour}:00. Adding {points} points to fraud score.")
        
        self.fraud_score += points
        return points
    
    def analyze_merchant_category(self, category: str) -> int:
        """
        Analyze merchant category for fraud indicators
        
        Args:
            category (str): Merchant category
            
        Returns:
            int: Fraud score points added
        """
        category_lower = category.lower()
        points = self.fraud_patterns["merchant_risks"].get(category_lower, 10)
        
        if points >= 25:
            logger.info(f"High-risk merchant: {category}. Adding {points} points to fraud score.")
        elif points >= 10:
            logger.info(f"Medium-risk merchant: {category}. Adding {points} points to fraud score.")
        else:
            logger.info(f"Normal merchant: {category}. Adding {points} points to fraud score.")
        
        self.fraud_score += points
        return points
    
    def analyze_transaction_location(self, location: str) -> int:
        """
        Analyze transaction location for fraud indicators
        
        Args:
            location (str): Transaction location
            
        Returns:
            int: Fraud score points added
        """
        location_lower = location.lower()
        points = self.fraud_patterns["location_risks"].get(location_lower, 2)
        
        logger.info(f"Transaction location: {location}. Adding {points} points to fraud score.")
        self.fraud_score += points
        return points
    
    def analyze_transaction_frequency(self, count: int) -> int:
        """
        Analyze transaction frequency for fraud indicators
        
        Args:
            count (int): Number of transactions in short time period
            
        Returns:
            int: Fraud score points added
        """
        points = 0
        
        if count > 10:
            points = 50
            logger.info(f"Very high transaction frequency: {count}. Adding {points} points to fraud score.")
        elif count > 5:
            points = 30
            logger.info(f"High transaction frequency: {count}. Adding {points} points to fraud score.")
        elif count > 3:
            points = 15
            logger.info(f"Moderate transaction frequency: {count}. Adding {points} points to fraud score.")
        else:
            points = 2
            logger.info(f"Normal transaction frequency: {count}. Adding {points} points to fraud score.")
        
        self.fraud_score += points
        return points
    
    def analyze_spending_pattern(self, pattern: str) -> int:
        """
        Analyze spending pattern for fraud indicators
        
        Args:
            pattern (str): Spending pattern description
            
        Returns:
            int: Fraud score points added
        """
        pattern_lower = pattern.lower()
        points = self.fraud_patterns["pattern_risks"].get(pattern_lower, 10)
        
        logger.info(f"Spending pattern: {pattern}. Adding {points} points to fraud score.")
        self.fraud_score += points
        return points
    
    def assess_fraud_risk(self) -> Tuple[str, str, int]:
        """
        Assess overall fraud risk based on accumulated score
        
        Returns:
            Tuple[str, str, int]: (risk_level, action, total_score)
        """
        total_score = self.fraud_score
        
        if total_score > 80:
            self.risk_level = "HIGH"
            self.action = "BLOCK"
            logger.warning(f"HIGH FRAUD RISK: Score {total_score}. Transaction blocked.")
        elif total_score > 60:
            self.risk_level = "MEDIUM"
            self.action = "VERIFY"
            logger.warning(f"MEDIUM FRAUD RISK: Score {total_score}. Additional verification required.")
        elif total_score > 40:
            self.risk_level = "LOW"
            self.action = "APPROVE"
            logger.info(f"LOW FRAUD RISK: Score {total_score}. Transaction approved with monitoring.")
        else:
            self.risk_level = "MINIMAL"
            self.action = "APPROVE"
            logger.info(f"MINIMAL FRAUD RISK: Score {total_score}. Transaction approved.")
        
        return self.risk_level, self.action, total_score
    
    def reset_fraud_score(self):
        """Reset fraud score and risk assessment"""
        self.fraud_score = 0
        self.risk_level = "UNKNOWN"
        self.action = "PENDING"
        logger.info("Fraud score reset to 0. Ready for new transaction analysis.")
    
    def get_fraud_score(self) -> Dict:
        """
        Get current fraud score and risk assessment
        
        Returns:
            Dict: Current fraud assessment
        """
        return {
            "fraud_score": self.fraud_score,
            "risk_level": self.risk_level,
            "action": self.action,
            "timestamp": datetime.now().isoformat()
        }
    
    def process_transaction(self, transaction_data: Dict) -> Dict:
        """
        Process a complete transaction for fraud detection
        
        Args:
            transaction_data (Dict): Transaction data containing amount, time, merchant, etc.
            
        Returns:
            Dict: Complete fraud assessment
        """
        logger.info("Processing new transaction for fraud detection...")
        
        # Reset score for new transaction
        self.reset_fraud_score()
        
        # Analyze each component
        if "amount" in transaction_data:
            self.analyze_transaction_amount(transaction_data["amount"])
        
        if "time" in transaction_data:
            self.analyze_transaction_time(transaction_data["time"])
        
        if "merchant_category" in transaction_data:
            self.analyze_merchant_category(transaction_data["merchant_category"])
        
        if "location" in transaction_data:
            self.analyze_transaction_location(transaction_data["location"])
        
        if "transaction_count" in transaction_data:
            self.analyze_transaction_frequency(transaction_data["transaction_count"])
        
        if "spending_pattern" in transaction_data:
            self.analyze_spending_pattern(transaction_data["spending_pattern"])
        
        # Get final assessment
        risk_level, action, total_score = self.assess_fraud_risk()
        
        # Store transaction in history
        transaction_record = {
            "timestamp": datetime.now().isoformat(),
            "data": transaction_data,
            "fraud_score": total_score,
            "risk_level": risk_level,
            "action": action
        }
        self.transaction_history.append(transaction_record)
        
        return {
            "transaction_id": len(self.transaction_history),
            "fraud_score": total_score,
            "risk_level": risk_level,
            "action": action,
            "timestamp": datetime.now().isoformat(),
            "recommendations": self._get_recommendations(risk_level, action)
        }
    
    def _get_recommendations(self, risk_level: str, action: str) -> List[str]:
        """
        Get recommendations based on fraud assessment
        
        Args:
            risk_level (str): Risk level
            action (str): Recommended action
            
        Returns:
            List[str]: List of recommendations
        """
        recommendations = []
        
        if action == "BLOCK":
            recommendations.extend([
                "Contact customer immediately",
                "Freeze account temporarily",
                "Require manual review",
                "Notify fraud department"
            ])
        elif action == "VERIFY":
            recommendations.extend([
                "Request additional identification",
                "Send SMS verification code",
                "Ask security questions",
                "Monitor for additional suspicious activity"
            ])
        elif action == "APPROVE":
            if risk_level == "LOW":
                recommendations.extend([
                    "Continue monitoring account",
                    "Set up transaction alerts",
                    "Regular account review"
                ])
            else:
                recommendations.extend([
                    "Transaction approved",
                    "Continue normal monitoring"
                ])
        
        return recommendations
    
    def get_transaction_history(self) -> List[Dict]:
        """
        Get transaction history
        
        Returns:
            List[Dict]: List of processed transactions
        """
        return self.transaction_history
    
    def export_fraud_report(self, filename: str = None) -> str:
        """
        Export fraud detection report to JSON file
        
        Args:
            filename (str): Output filename
            
        Returns:
            str: Path to exported file
        """
        if filename is None:
            filename = f"fraud_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        
        report_data = {
            "generated_at": datetime.now().isoformat(),
            "total_transactions": len(self.transaction_history),
            "high_risk_transactions": len([t for t in self.transaction_history if t["risk_level"] == "HIGH"]),
            "medium_risk_transactions": len([t for t in self.transaction_history if t["risk_level"] == "MEDIUM"]),
            "transactions": self.transaction_history
        }
        
        with open(filename, 'w') as f:
            json.dump(report_data, f, indent=2)
        
        logger.info(f"Fraud report exported to {filename}")
        return filename


def main():
    """Main function for testing the fraud detector"""
    # Initialize fraud detector
    detector = FraudDetector()
    
    # Test transaction data
    test_transactions = [
        {
            "amount": 15000,
            "time": 23,
            "merchant_category": "casino",
            "location": "foreign country",
            "transaction_count": 12,
            "spending_pattern": "unusual"
        },
        {
            "amount": 50,
            "time": 14,
            "merchant_category": "grocery",
            "location": "local",
            "transaction_count": 1,
            "spending_pattern": "normal"
        },
        {
            "amount": 5000,
            "time": 2,
            "merchant_category": "cryptocurrency",
            "location": "online",
            "transaction_count": 8,
            "spending_pattern": "irregular"
        }
    ]
    
    print("Credit Card Fraud Detection System")
    print("=" * 50)
    
    for i, transaction in enumerate(test_transactions, 1):
        print(f"\nProcessing Transaction {i}:")
        print(f"Amount: ${transaction['amount']}")
        print(f"Time: {transaction['time']}:00")
        print(f"Merchant: {transaction['merchant_category']}")
        print(f"Location: {transaction['location']}")
        print(f"Frequency: {transaction['transaction_count']} transactions")
        print(f"Pattern: {transaction['spending_pattern']}")
        
        result = detector.process_transaction(transaction)
        
        print(f"\nFraud Assessment:")
        print(f"Fraud Score: {result['fraud_score']}")
        print(f"Risk Level: {result['risk_level']}")
        print(f"Action: {result['action']}")
        print(f"Recommendations: {', '.join(result['recommendations'])}")
        print("-" * 50)
    
    # Export report
    report_file = detector.export_fraud_report()
    print(f"\nFraud report exported to: {report_file}")


if __name__ == "__main__":
    main()
