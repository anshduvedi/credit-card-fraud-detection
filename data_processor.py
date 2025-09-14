#!/usr/bin/env python3
"""
Data Processor for Credit Card Fraud Detection
This module provides utilities for processing and analyzing transaction data.
"""

import pandas as pd
import numpy as np
import json
from typing import List, Dict, Tuple, Optional
from datetime import datetime, timedelta
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, confusion_matrix, roc_auc_score
import warnings
warnings.filterwarnings('ignore')

class TransactionDataProcessor:
    """
    Data processor for credit card fraud detection
    """
    
    def __init__(self):
        """Initialize the data processor"""
        self.scaler = StandardScaler()
        self.label_encoders = {}
        self.feature_columns = []
        self.target_column = 'is_fraud'
        
    def load_data(self, file_path: str) -> pd.DataFrame:
        """
        Load transaction data from JSON or CSV file
        
        Args:
            file_path (str): Path to data file
            
        Returns:
            pd.DataFrame: Loaded transaction data
        """
        if file_path.endswith('.json'):
            with open(file_path, 'r') as f:
                data = json.load(f)
            df = pd.DataFrame(data)
        elif file_path.endswith('.csv'):
            df = pd.read_csv(file_path)
        else:
            raise ValueError("Unsupported file format. Use JSON or CSV.")
        
        # Convert timestamp to datetime
        if 'timestamp' in df.columns:
            df['timestamp'] = pd.to_datetime(df['timestamp'])
        
        return df
    
    def preprocess_data(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Preprocess transaction data for analysis
        
        Args:
            df (pd.DataFrame): Raw transaction data
            
        Returns:
            pd.DataFrame: Preprocessed data
        """
        df_processed = df.copy()
        
        # Handle missing values
        df_processed = df_processed.fillna({
            'amount': df_processed['amount'].median(),
            'time': df_processed['time'].mode()[0] if not df_processed['time'].isna().all() else 12,
            'merchant_category': 'unknown',
            'location': 'unknown',
            'transaction_count': 1,
            'spending_pattern': 'normal'
        })
        
        # Create additional features
        df_processed = self._create_features(df_processed)
        
        # Encode categorical variables
        categorical_columns = ['merchant_category', 'location', 'spending_pattern']
        for col in categorical_columns:
            if col in df_processed.columns:
                le = LabelEncoder()
                df_processed[f'{col}_encoded'] = le.fit_transform(df_processed[col].astype(str))
                self.label_encoders[col] = le
        
        return df_processed
    
    def _create_features(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Create additional features for fraud detection
        
        Args:
            df (pd.DataFrame): Input data
            
        Returns:
            pd.DataFrame: Data with additional features
        """
        # Time-based features
        if 'time' in df.columns:
            df['is_late_night'] = ((df['time'] >= 22) | (df['time'] <= 5)).astype(int)
            df['is_business_hours'] = ((df['time'] >= 9) & (df['time'] <= 17)).astype(int)
            df['is_weekend'] = 0  # Would need actual date for this
        
        # Amount-based features
        if 'amount' in df.columns:
            df['amount_log'] = np.log1p(df['amount'])
            df['is_high_amount'] = (df['amount'] > df['amount'].quantile(0.95)).astype(int)
            df['is_low_amount'] = (df['amount'] < df['amount'].quantile(0.05)).astype(int)
        
        # Frequency features
        if 'transaction_count' in df.columns:
            df['is_high_frequency'] = (df['transaction_count'] > 5).astype(int)
            df['is_very_high_frequency'] = (df['transaction_count'] > 10).astype(int)
        
        # Risk scoring features
        df['merchant_risk_score'] = df['merchant_category'].map({
            'casino': 40, 'gambling': 40, 'adult': 35, 'cryptocurrency': 30,
            'wire_transfer': 25, 'online': 8, 'atm': 5, 'gas_station': 3,
            'grocery': 1, 'pharmacy': 2, 'restaurant': 2, 'retail': 2
        }).fillna(10)
        
        df['location_risk_score'] = df['location'].map({
            'foreign_country': 20, 'international': 20, 'high_crime_area': 25,
            'online': 8, 'atm': 5, 'local': 2, 'nearby': 2, 'same_city': 2
        }).fillna(5)
        
        df['pattern_risk_score'] = df['spending_pattern'].map({
            'unusual': 35, 'suspicious': 35, 'anomalous': 35,
            'irregular': 25, 'unexpected': 25, 'sporadic': 25,
            'normal': 1, 'regular': 1, 'expected': 1
        }).fillna(10)
        
        # Combined risk score
        df['combined_risk_score'] = (
            df['merchant_risk_score'] + 
            df['location_risk_score'] + 
            df['pattern_risk_score']
        )
        
        return df
    
    def prepare_features(self, df: pd.DataFrame) -> Tuple[pd.DataFrame, List[str]]:
        """
        Prepare features for machine learning
        
        Args:
            df (pd.DataFrame): Preprocessed data
            
        Returns:
            Tuple[pd.DataFrame, List[str]]: Feature matrix and feature names
        """
        # Select numerical features
        numerical_features = [
            'amount', 'time', 'transaction_count', 'amount_log',
            'is_late_night', 'is_business_hours', 'is_high_amount',
            'is_low_amount', 'is_high_frequency', 'is_very_high_frequency',
            'merchant_risk_score', 'location_risk_score', 'pattern_risk_score',
            'combined_risk_score'
        ]
        
        # Select encoded categorical features
        categorical_features = [
            'merchant_category_encoded', 'location_encoded', 'spending_pattern_encoded'
        ]
        
        # Combine all features
        all_features = [f for f in numerical_features + categorical_features if f in df.columns]
        
        # Create feature matrix
        X = df[all_features].fillna(0)
        
        # Scale numerical features
        numerical_cols = [f for f in numerical_features if f in X.columns]
        if numerical_cols:
            X[numerical_cols] = self.scaler.fit_transform(X[numerical_cols])
        
        self.feature_columns = all_features
        
        return X, all_features
    
    def split_data(self, X: pd.DataFrame, y: pd.Series, 
                   test_size: float = 0.2, random_state: int = 42) -> Tuple:
        """
        Split data into training and testing sets
        
        Args:
            X (pd.DataFrame): Feature matrix
            y (pd.Series): Target variable
            test_size (float): Test set size
            random_state (int): Random state for reproducibility
            
        Returns:
            Tuple: (X_train, X_test, y_train, y_test)
        """
        return train_test_split(X, y, test_size=test_size, random_state=random_state, stratify=y)
    
    def analyze_data(self, df: pd.DataFrame) -> Dict:
        """
        Perform comprehensive data analysis
        
        Args:
            df (pd.DataFrame): Transaction data
            
        Returns:
            Dict: Analysis results
        """
        analysis = {}
        
        # Basic statistics
        analysis['basic_stats'] = {
            'total_transactions': len(df),
            'fraudulent_transactions': df['is_fraud'].sum() if 'is_fraud' in df.columns else 0,
            'fraud_rate': df['is_fraud'].mean() * 100 if 'is_fraud' in df.columns else 0,
            'unique_merchants': df['merchant_category'].nunique() if 'merchant_category' in df.columns else 0,
            'unique_locations': df['location'].nunique() if 'location' in df.columns else 0
        }
        
        # Amount analysis
        if 'amount' in df.columns:
            analysis['amount_stats'] = {
                'mean_amount': df['amount'].mean(),
                'median_amount': df['amount'].median(),
                'std_amount': df['amount'].std(),
                'min_amount': df['amount'].min(),
                'max_amount': df['amount'].max(),
                'q25_amount': df['amount'].quantile(0.25),
                'q75_amount': df['amount'].quantile(0.75)
            }
        
        # Time analysis
        if 'time' in df.columns:
            analysis['time_stats'] = {
                'most_common_hour': df['time'].mode()[0] if not df['time'].mode().empty else 0,
                'late_night_transactions': ((df['time'] >= 22) | (df['time'] <= 5)).sum(),
                'business_hours_transactions': ((df['time'] >= 9) & (df['time'] <= 17)).sum()
            }
        
        # Merchant analysis
        if 'merchant_category' in df.columns:
            analysis['merchant_analysis'] = df['merchant_category'].value_counts().to_dict()
        
        # Location analysis
        if 'location' in df.columns:
            analysis['location_analysis'] = df['location'].value_counts().to_dict()
        
        return analysis
    
    def create_visualizations(self, df: pd.DataFrame, save_path: str = "fraud_analysis_plots.png"):
        """
        Create visualizations for fraud analysis
        
        Args:
            df (pd.DataFrame): Transaction data
            save_path (str): Path to save plots
        """
        fig, axes = plt.subplots(2, 3, figsize=(18, 12))
        fig.suptitle('Credit Card Fraud Detection Analysis', fontsize=16)
        
        # Fraud distribution
        if 'is_fraud' in df.columns:
            df['is_fraud'].value_counts().plot(kind='bar', ax=axes[0, 0])
            axes[0, 0].set_title('Fraud Distribution')
            axes[0, 0].set_xlabel('Is Fraud')
            axes[0, 0].set_ylabel('Count')
        
        # Amount distribution
        if 'amount' in df.columns:
            df['amount'].hist(bins=50, ax=axes[0, 1])
            axes[0, 1].set_title('Transaction Amount Distribution')
            axes[0, 1].set_xlabel('Amount ($)')
            axes[0, 1].set_ylabel('Frequency')
        
        # Time distribution
        if 'time' in df.columns:
            df['time'].hist(bins=24, ax=axes[0, 2])
            axes[0, 2].set_title('Transaction Time Distribution')
            axes[0, 2].set_xlabel('Hour of Day')
            axes[0, 2].set_ylabel('Frequency')
        
        # Merchant category distribution
        if 'merchant_category' in df.columns:
            df['merchant_category'].value_counts().head(10).plot(kind='bar', ax=axes[1, 0])
            axes[1, 0].set_title('Top 10 Merchant Categories')
            axes[1, 0].set_xlabel('Merchant Category')
            axes[1, 0].set_ylabel('Count')
            axes[1, 0].tick_params(axis='x', rotation=45)
        
        # Fraud by merchant category
        if 'merchant_category' in df.columns and 'is_fraud' in df.columns:
            fraud_by_merchant = df.groupby('merchant_category')['is_fraud'].mean().sort_values(ascending=False)
            fraud_by_merchant.head(10).plot(kind='bar', ax=axes[1, 1])
            axes[1, 1].set_title('Fraud Rate by Merchant Category')
            axes[1, 1].set_xlabel('Merchant Category')
            axes[1, 1].set_ylabel('Fraud Rate')
            axes[1, 1].tick_params(axis='x', rotation=45)
        
        # Amount vs Fraud
        if 'amount' in df.columns and 'is_fraud' in df.columns:
            df.boxplot(column='amount', by='is_fraud', ax=axes[1, 2])
            axes[1, 2].set_title('Transaction Amount by Fraud Status')
            axes[1, 2].set_xlabel('Is Fraud')
            axes[1, 2].set_ylabel('Amount ($)')
        
        plt.tight_layout()
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        plt.show()
        
        print(f"Visualizations saved to {save_path}")
    
    def generate_report(self, df: pd.DataFrame, output_file: str = "fraud_analysis_report.txt"):
        """
        Generate a comprehensive fraud analysis report
        
        Args:
            df (pd.DataFrame): Transaction data
            output_file (str): Output file path
        """
        analysis = self.analyze_data(df)
        
        with open(output_file, 'w') as f:
            f.write("Credit Card Fraud Detection Analysis Report\n")
            f.write("=" * 50 + "\n\n")
            
            f.write(f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
            
            # Basic statistics
            f.write("BASIC STATISTICS\n")
            f.write("-" * 20 + "\n")
            for key, value in analysis['basic_stats'].items():
                f.write(f"{key.replace('_', ' ').title()}: {value}\n")
            f.write("\n")
            
            # Amount statistics
            if 'amount_stats' in analysis:
                f.write("AMOUNT STATISTICS\n")
                f.write("-" * 20 + "\n")
                for key, value in analysis['amount_stats'].items():
                    f.write(f"{key.replace('_', ' ').title()}: ${value:.2f}\n")
                f.write("\n")
            
            # Time statistics
            if 'time_stats' in analysis:
                f.write("TIME STATISTICS\n")
                f.write("-" * 20 + "\n")
                for key, value in analysis['time_stats'].items():
                    f.write(f"{key.replace('_', ' ').title()}: {value}\n")
                f.write("\n")
            
            # Merchant analysis
            if 'merchant_analysis' in analysis:
                f.write("MERCHANT CATEGORY ANALYSIS\n")
                f.write("-" * 30 + "\n")
                for merchant, count in list(analysis['merchant_analysis'].items())[:10]:
                    f.write(f"{merchant}: {count} transactions\n")
                f.write("\n")
            
            # Location analysis
            if 'location_analysis' in analysis:
                f.write("LOCATION ANALYSIS\n")
                f.write("-" * 20 + "\n")
                for location, count in list(analysis['location_analysis'].items())[:10]:
                    f.write(f"{location}: {count} transactions\n")
                f.write("\n")
        
        print(f"Analysis report saved to {output_file}")


def main():
    """Main function for testing the data processor"""
    print("Credit Card Fraud Detection - Data Processor")
    print("=" * 50)
    
    # Initialize processor
    processor = TransactionDataProcessor()
    
    # Generate sample data
    from sample_data_generator import TransactionDataGenerator
    generator = TransactionDataGenerator()
    sample_data = generator.generate_realistic_patterns(100)
    
    # Convert to DataFrame
    df = pd.DataFrame(sample_data)
    
    # Preprocess data
    print("Preprocessing data...")
    df_processed = processor.preprocess_data(df)
    
    # Analyze data
    print("Analyzing data...")
    analysis = processor.analyze_data(df_processed)
    
    # Print analysis results
    print("\nData Analysis Results:")
    print("-" * 30)
    for category, stats in analysis.items():
        print(f"\n{category.upper()}:")
        for key, value in stats.items():
            if isinstance(value, float):
                print(f"  {key}: {value:.2f}")
            else:
                print(f"  {key}: {value}")
    
    # Generate report
    processor.generate_report(df_processed)
    
    # Create visualizations
    try:
        processor.create_visualizations(df_processed)
    except ImportError:
        print("Matplotlib not available. Skipping visualizations.")
    
    print("\nData processing complete!")


if __name__ == "__main__":
    main()
