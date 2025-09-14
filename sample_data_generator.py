#!/usr/bin/env python3
"""
Sample Data Generator for Credit Card Fraud Detection
This module generates realistic sample transaction data for testing the fraud detection system.
"""

import random
import pandas as pd
import json
from datetime import datetime, timedelta
from typing import List, Dict
import numpy as np

class TransactionDataGenerator:
    """
    Generates realistic sample transaction data for fraud detection testing
    """
    
    def __init__(self):
        """Initialize the data generator with realistic data patterns"""
        self.merchant_categories = {
            "low_risk": ["grocery", "gas station", "pharmacy", "restaurant", "retail"],
            "medium_risk": ["online", "atm", "hotel", "travel", "electronics"],
            "high_risk": ["casino", "gambling", "adult", "cryptocurrency", "wire transfer"]
        }
        
        self.locations = {
            "local": ["local", "nearby", "same city"],
            "domestic": ["different state", "domestic", "national"],
            "international": ["foreign country", "international", "overseas"]
        }
        
        self.spending_patterns = {
            "normal": ["normal", "regular", "expected"],
            "irregular": ["irregular", "unexpected", "sporadic"],
            "unusual": ["unusual", "suspicious", "anomalous"]
        }
        
        self.time_patterns = {
            "business_hours": list(range(9, 18)),
            "evening": list(range(18, 22)),
            "late_night": list(range(22, 24)) + list(range(0, 6)),
            "early_morning": list(range(6, 9))
        }
    
    def generate_legitimate_transaction(self) -> Dict:
        """
        Generate a legitimate transaction with normal patterns
        
        Returns:
            Dict: Legitimate transaction data
        """
        return {
            "amount": round(random.uniform(10, 500), 2),
            "time": random.choice(self.time_patterns["business_hours"]),
            "merchant_category": random.choice(self.merchant_categories["low_risk"]),
            "location": random.choice(self.locations["local"]),
            "transaction_count": random.randint(1, 3),
            "spending_pattern": random.choice(self.spending_patterns["normal"]),
            "is_fraud": False
        }
    
    def generate_suspicious_transaction(self) -> Dict:
        """
        Generate a suspicious transaction with some risk indicators
        
        Returns:
            Dict: Suspicious transaction data
        """
        return {
            "amount": round(random.uniform(1000, 5000), 2),
            "time": random.choice(self.time_patterns["late_night"]),
            "merchant_category": random.choice(self.merchant_categories["medium_risk"]),
            "location": random.choice(self.locations["domestic"]),
            "transaction_count": random.randint(4, 8),
            "spending_pattern": random.choice(self.spending_patterns["irregular"]),
            "is_fraud": False
        }
    
    def generate_fraudulent_transaction(self) -> Dict:
        """
        Generate a clearly fraudulent transaction
        
        Returns:
            Dict: Fraudulent transaction data
        """
        return {
            "amount": round(random.uniform(8000, 25000), 2),
            "time": random.choice(self.time_patterns["late_night"]),
            "merchant_category": random.choice(self.merchant_categories["high_risk"]),
            "location": random.choice(self.locations["international"]),
            "transaction_count": random.randint(10, 20),
            "spending_pattern": random.choice(self.spending_patterns["unusual"]),
            "is_fraud": True
        }
    
    def generate_mixed_dataset(self, num_legitimate: int = 100, 
                             num_suspicious: int = 30, 
                             num_fraudulent: int = 20) -> List[Dict]:
        """
        Generate a mixed dataset with different types of transactions
        
        Args:
            num_legitimate (int): Number of legitimate transactions
            num_suspicious (int): Number of suspicious transactions
            num_fraudulent (int): Number of fraudulent transactions
            
        Returns:
            List[Dict]: Mixed dataset of transactions
        """
        transactions = []
        
        # Generate legitimate transactions
        for _ in range(num_legitimate):
            transactions.append(self.generate_legitimate_transaction())
        
        # Generate suspicious transactions
        for _ in range(num_suspicious):
            transactions.append(self.generate_suspicious_transaction())
        
        # Generate fraudulent transactions
        for _ in range(num_fraudulent):
            transactions.append(self.generate_fraudulent_transaction())
        
        # Shuffle the dataset
        random.shuffle(transactions)
        
        # Add transaction IDs and timestamps
        for i, transaction in enumerate(transactions):
            transaction["transaction_id"] = f"TXN_{i+1:06d}"
            transaction["timestamp"] = (datetime.now() - timedelta(
                days=random.randint(0, 30),
                hours=random.randint(0, 23),
                minutes=random.randint(0, 59)
            )).isoformat()
        
        return transactions
    
    def generate_realistic_patterns(self, num_transactions: int = 200) -> List[Dict]:
        """
        Generate transactions with realistic patterns based on real-world data
        
        Args:
            num_transactions (int): Number of transactions to generate
            
        Returns:
            List[Dict]: Realistic transaction dataset
        """
        transactions = []
        
        for i in range(num_transactions):
            # Determine transaction type based on realistic distribution
            rand = random.random()
            
            if rand < 0.85:  # 85% legitimate
                transaction = self.generate_legitimate_transaction()
            elif rand < 0.95:  # 10% suspicious
                transaction = self.generate_suspicious_transaction()
            else:  # 5% fraudulent
                transaction = self.generate_fraudulent_transaction()
            
            # Add realistic variations
            transaction = self._add_realistic_variations(transaction)
            
            # Add metadata
            transaction["transaction_id"] = f"TXN_{i+1:06d}"
            transaction["timestamp"] = (datetime.now() - timedelta(
                days=random.randint(0, 30),
                hours=random.randint(0, 23),
                minutes=random.randint(0, 59)
            )).isoformat()
            
            transactions.append(transaction)
        
        return transactions
    
    def _add_realistic_variations(self, transaction: Dict) -> Dict:
        """
        Add realistic variations to transaction data
        
        Args:
            transaction (Dict): Base transaction data
            
        Returns:
            Dict: Transaction with realistic variations
        """
        # Add some randomness to amounts
        if transaction["amount"] > 1000:
            variation = random.uniform(0.8, 1.2)
            transaction["amount"] = round(transaction["amount"] * variation, 2)
        
        # Add realistic merchant variations
        if random.random() < 0.1:  # 10% chance of merchant variation
            transaction["merchant_category"] = random.choice(
                list(self.merchant_categories["low_risk"]) + 
                list(self.merchant_categories["medium_risk"])
            )
        
        # Add realistic time variations
        if random.random() < 0.05:  # 5% chance of unusual time
            transaction["time"] = random.choice(
                self.time_patterns["late_night"] + 
                self.time_patterns["early_morning"]
            )
        
        return transaction
    
    def save_dataset(self, transactions: List[Dict], filename: str = "transaction_dataset.json"):
        """
        Save transaction dataset to JSON file
        
        Args:
            transactions (List[Dict]): Transaction dataset
            filename (str): Output filename
        """
        with open(filename, 'w') as f:
            json.dump(transactions, f, indent=2)
        print(f"Dataset saved to {filename}")
    
    def save_dataset_csv(self, transactions: List[Dict], filename: str = "transaction_dataset.csv"):
        """
        Save transaction dataset to CSV file
        
        Args:
            transactions (List[Dict]): Transaction dataset
            filename (str): Output filename
        """
        df = pd.DataFrame(transactions)
        df.to_csv(filename, index=False)
        print(f"Dataset saved to {filename}")
    
    def analyze_dataset(self, transactions: List[Dict]) -> Dict:
        """
        Analyze the generated dataset
        
        Args:
            transactions (List[Dict]): Transaction dataset
            
        Returns:
            Dict: Dataset analysis
        """
        df = pd.DataFrame(transactions)
        
        analysis = {
            "total_transactions": len(transactions),
            "fraudulent_transactions": len(df[df["is_fraud"] == True]),
            "legitimate_transactions": len(df[df["is_fraud"] == False]),
            "fraud_rate": len(df[df["is_fraud"] == True]) / len(transactions) * 100,
            "average_amount": df["amount"].mean(),
            "median_amount": df["amount"].median(),
            "max_amount": df["amount"].max(),
            "min_amount": df["amount"].min(),
            "merchant_distribution": df["merchant_category"].value_counts().to_dict(),
            "time_distribution": df["time"].value_counts().sort_index().to_dict(),
            "location_distribution": df["location"].value_counts().to_dict()
        }
        
        return analysis


def main():
    """Main function for generating sample data"""
    print("Credit Card Fraud Detection - Sample Data Generator")
    print("=" * 60)
    
    # Initialize generator
    generator = TransactionDataGenerator()
    
    # Generate mixed dataset
    print("Generating mixed dataset...")
    mixed_data = generator.generate_mixed_dataset(
        num_legitimate=100,
        num_suspicious=30,
        num_fraudulent=20
    )
    
    # Generate realistic dataset
    print("Generating realistic dataset...")
    realistic_data = generator.generate_realistic_patterns(num_transactions=200)
    
    # Save datasets
    generator.save_dataset(mixed_data, "mixed_transaction_dataset.json")
    generator.save_dataset_csv(mixed_data, "mixed_transaction_dataset.csv")
    
    generator.save_dataset(realistic_data, "realistic_transaction_dataset.json")
    generator.save_dataset_csv(realistic_data, "realistic_transaction_dataset.csv")
    
    # Analyze datasets
    print("\nMixed Dataset Analysis:")
    print("-" * 30)
    mixed_analysis = generator.analyze_dataset(mixed_data)
    for key, value in mixed_analysis.items():
        if isinstance(value, float):
            print(f"{key}: {value:.2f}")
        else:
            print(f"{key}: {value}")
    
    print("\nRealistic Dataset Analysis:")
    print("-" * 30)
    realistic_analysis = generator.analyze_dataset(realistic_data)
    for key, value in realistic_analysis.items():
        if isinstance(value, float):
            print(f"{key}: {value:.2f}")
        else:
            print(f"{key}: {value}")
    
    print(f"\nSample transactions from mixed dataset:")
    print("-" * 40)
    for i, transaction in enumerate(mixed_data[:5]):
        print(f"Transaction {i+1}:")
        for key, value in transaction.items():
            print(f"  {key}: {value}")
        print()


if __name__ == "__main__":
    main()
