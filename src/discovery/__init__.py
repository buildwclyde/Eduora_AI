"""
Discovery Module
Responsible for discovering opportunities from various sources.
Uses Scrapy and Playwright for web scraping and data collection.
"""

from .scrapers import OpportunityScraper
from .sources import SourceManager

__all__ = ["OpportunityScraper", "SourceManager"]
