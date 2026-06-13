"""
Eduora AI - Main Entry Point
Initialize and run the application.
"""

import sys
import logging
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / "src"))

from config import get_config
from src.discovery import SourceManager
from src.normalization import DataStandardizer, DataValidator
from src.classification import OpportunityClassifier
from src.ranking import OpportunityRanker
from src.reporting import ReportGenerator
from src.delivery import DeliveryDispatcher
from src.database import DatabaseQueries

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def main():
    """
    Main application entry point.
    Initialize all modules and run the discovery/delivery pipeline.
    """
    logger.info("Starting Eduora AI...")
    
    try:
        # Load configuration
        config = get_config()
        logger.info(f"Configuration loaded from environment")
        
        # Initialize modules
        logger.info("Initializing modules...")
        source_manager = SourceManager()
        standardizer = DataStandardizer()
        validator = DataValidator()
        classifier = OpportunityClassifier()
        ranker = OpportunityRanker()
        generator = ReportGenerator()
        dispatcher = DeliveryDispatcher()
        db = DatabaseQueries()
        
        logger.info("All modules initialized successfully")
        logger.info("Ready to process opportunities")
        
        # TODO: Implement main workflow
        # 1. Discover opportunities
        # 2. Normalize data
        # 3. Classify opportunities
        # 4. Rank for users
        # 5. Generate reports
        # 6. Deliver to users
        
    except Exception as e:
        logger.error(f"Application error: {e}", exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    main()
