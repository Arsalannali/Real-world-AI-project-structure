#!/usr/bin/env python3
"""
Middleware Manager for FastAPI Application
"""

from fastapi import FastAPI
import sys
import os

# Add project root to path for imports
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..'))

from backend.middleware.cors_middleware import setup_cors_middleware
from backend.middleware.logging_middleware import setup_logging_middleware
from backend.middleware.error_handler import setup_error_handlers
from backend.utils.logger import system_logger

def setup_all_middleware(app: FastAPI):
    """Setup all middleware for the FastAPI application"""
    
    system_logger.info("Setting up middleware...")
    
    # Setup CORS middleware (must be first)
    setup_cors_middleware(app)
    system_logger.info("✅ CORS middleware configured")
    
    # Setup logging middleware
    setup_logging_middleware(app)
    system_logger.info("✅ Logging middleware configured")
    
    # Setup error handlers
    setup_error_handlers(app)
    system_logger.info("✅ Error handlers configured")
    
    system_logger.info("All middleware setup complete")
    
    return app 