#!/usr/bin/env python3
"""
Configuration file for Credit Card Fraud Detection System
"""

import os
from typing import Dict, Any

class Config:
    """Base configuration class"""
    
    # Flask configuration
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'fraud_detection_secret_key_2024'
    DEBUG = os.environ.get('FLASK_DEBUG', 'False').lower() == 'true'
    HOST = os.environ.get('FLASK_HOST', '0.0.0.0')
    PORT = int(os.environ.get('FLASK_PORT', 5000))
    
    # File paths
    AIML_FILE_PATH = 'fraud_detection.aiml'
    DATA_DIR = 'data'
    REPORTS_DIR = 'reports'
    TEMPLATES_DIR = 'templates'
    
    # Fraud detection thresholds
    FRAUD_THRESHOLDS = {
        'HIGH_RISK': 80,
        'MEDIUM_RISK': 60,
        'LOW_RISK': 40,
        'MINIMAL_RISK': 0
    }
    
    # Risk scoring weights
    RISK_WEIGHTS = {
        'amount': {
            'high': 30,
            'medium': 15,
            'low': 5,
            'minimal': 0
        },
        'time': {
            'late_night': 25,
            'early_morning': 20,
            'business_hours': 2
        },
        'merchant': {
            'casino': 40,
            'gambling': 40,
            'adult': 35,
            'cryptocurrency': 30,
            'wire_transfer': 25,
            'online': 8,
            'atm': 5,
            'gas_station': 3,
            'grocery': 1,
            'default': 10
        },
        'location': {
            'foreign_country': 20,
            'high_crime_area': 25,
            'atm': 5,
            'online': 8,
            'local': 2,
            'default': 5
        },
        'frequency': {
            'very_high': 50,
            'high': 30,
            'moderate': 15,
            'normal': 2
        },
        'pattern': {
            'unusual': 35,
            'irregular': 25,
            'normal': 1,
            'default': 10
        }
    }
    
    # Amount thresholds
    AMOUNT_THRESHOLDS = {
        'high': 10000,
        'medium': 5000,
        'low': 1000
    }
    
    # Time patterns
    TIME_PATTERNS = {
        'late_night': (22, 23),
        'early_morning': (0, 5),
        'business_hours': (9, 17)
    }
    
    # Merchant categories
    MERCHANT_CATEGORIES = {
        'low_risk': ['grocery', 'gas_station', 'pharmacy', 'restaurant', 'retail'],
        'medium_risk': ['online', 'atm', 'hotel', 'travel', 'electronics'],
        'high_risk': ['casino', 'gambling', 'adult', 'cryptocurrency', 'wire_transfer']
    }
    
    # Location categories
    LOCATION_CATEGORIES = {
        'local': ['local', 'nearby', 'same_city'],
        'domestic': ['different_state', 'domestic', 'national'],
        'international': ['foreign_country', 'international', 'overseas']
    }
    
    # Spending patterns
    SPENDING_PATTERNS = {
        'normal': ['normal', 'regular', 'expected'],
        'irregular': ['irregular', 'unexpected', 'sporadic'],
        'unusual': ['unusual', 'suspicious', 'anomalous']
    }
    
    # Database configuration (if needed in future)
    DATABASE_URL = os.environ.get('DATABASE_URL') or 'sqlite:///fraud_detection.db'
    
    # Logging configuration
    LOG_LEVEL = os.environ.get('LOG_LEVEL', 'INFO')
    LOG_FILE = os.environ.get('LOG_FILE', 'fraud_detection.log')
    
    # API configuration
    API_RATE_LIMIT = os.environ.get('API_RATE_LIMIT', '1000/hour')
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max file size
    
    # Security configuration
    SESSION_COOKIE_SECURE = os.environ.get('SESSION_COOKIE_SECURE', 'False').lower() == 'true'
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = 'Lax'
    
    @staticmethod
    def init_app(app):
        """Initialize application with configuration"""
        # Create necessary directories
        os.makedirs(Config.DATA_DIR, exist_ok=True)
        os.makedirs(Config.REPORTS_DIR, exist_ok=True)
        os.makedirs(Config.TEMPLATES_DIR, exist_ok=True)

class DevelopmentConfig(Config):
    """Development configuration"""
    DEBUG = True
    TESTING = False

class ProductionConfig(Config):
    """Production configuration"""
    DEBUG = False
    TESTING = False
    SESSION_COOKIE_SECURE = True

class TestingConfig(Config):
    """Testing configuration"""
    TESTING = True
    DEBUG = True

# Configuration dictionary
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'testing': TestingConfig,
    'default': DevelopmentConfig
}

def get_config(config_name: str = None) -> Config:
    """
    Get configuration class based on environment
    
    Args:
        config_name (str): Configuration name
        
    Returns:
        Config: Configuration class
    """
    if config_name is None:
        config_name = os.environ.get('FLASK_ENV', 'default')
    
    return config.get(config_name, config['default'])
