"""
Configuration module for WarelessAI.
Loads settings from environment with sensible defaults.
"""
import os
from pathlib import Path
from enum import Enum


class LogLevel(str, Enum):
    """Logging levels."""
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"


class Settings:
    """Application configuration."""
    
    def __init__(self):
        # Determine base directories
        self.PROJECT_ROOT = Path(__file__).parent.parent
        self.DATA_DIR = Path(os.getenv("DATA_DIR", self.PROJECT_ROOT / "data"))
        self.MODEL_DIR = Path(os.getenv("MODEL_DIR", self.PROJECT_ROOT / "models"))
        self.LOG_DIR = Path(os.getenv("LOG_DIR", self.PROJECT_ROOT / "logs"))
        
        # Ensure directories exist
        self.DATA_DIR.mkdir(parents=True, exist_ok=True)
        self.MODEL_DIR.mkdir(parents=True, exist_ok=True)
        self.LOG_DIR.mkdir(parents=True, exist_ok=True)
        
        # Logging
        self.LOG_LEVEL = LogLevel(os.getenv("LOG_LEVEL", "INFO"))
        
        # Application modes
        self.DEMO_MODE = os.getenv("DEMO_MODE", "1").lower() in ("1", "true", "yes")
        self.DEBUG = os.getenv("DEBUG", "0").lower() in ("1", "true", "yes")
        
        # Analytics configuration
        self.BASELINE_PERIOD_DAYS = int(os.getenv("BASELINE_PERIOD_DAYS", "30"))
        self.RECENT_PERIOD_DAYS = int(os.getenv("RECENT_PERIOD_DAYS", "7"))
        self.TREND_WINDOW_DAYS = int(os.getenv("TREND_WINDOW_DAYS", "7"))
        
        # Anomaly detection
        self.ANOMALY_ZSCORE_THRESHOLD = float(os.getenv("ANOMALY_ZSCORE_THRESHOLD", "2.5"))
        self.ANOMALY_MIN_SAMPLES = int(os.getenv("ANOMALY_MIN_SAMPLES", "5"))
        
        # Data validation
        self.MAX_HR = int(os.getenv("MAX_HR", "220"))
        self.MIN_HR = int(os.getenv("MIN_HR", "30"))
        self.MAX_STEPS_PER_DAY = int(os.getenv("MAX_STEPS_PER_DAY", "50000"))
        self.MAX_SLEEP_HOURS = int(os.getenv("MAX_SLEEP_HOURS", "14"))
        self.MIN_SLEEP_HOURS = float(os.getenv("MIN_SLEEP_HOURS", "1"))
        
        # Data quality thresholds
        self.DATA_QUALITY_COMPLETENESS_WEIGHT = 0.4
        self.DATA_QUALITY_RECENCY_WEIGHT = 0.3
        self.DATA_QUALITY_CONSISTENCY_WEIGHT = 0.2
        self.DATA_QUALITY_VALIDITY_WEIGHT = 0.1
        
        # Wellness scoring weights
        self.WELLNESS_SLEEP_WEIGHT = 0.3
        self.WELLNESS_ACTIVITY_WEIGHT = 0.25
        self.WELLNESS_RECOVERY_WEIGHT = 0.25
        self.WELLNESS_CONSISTENCY_WEIGHT = 0.2
        
        # Default demo settings
        self.DEMO_USERS = ["Alice", "Bob", "Charlie"]
        self.DEMO_DAYS = 30


# Global settings instance
settings = Settings()
