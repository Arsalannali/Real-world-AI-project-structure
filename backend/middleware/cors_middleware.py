#!/usr/bin/env python3
"""
CORS Configuration Middleware
"""

from fastapi.middleware.cors import CORSMiddleware
import sys
import os

# Add project root to path for imports
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..'))

from backend.config.settings import settings

def setup_cors_middleware(app):
    """Setup CORS middleware for the FastAPI app"""
    
    # CORS configuration
    cors_config = {
        "allow_origins": ["*"] if settings.debug_mode else ["http://localhost:3000", "http://localhost:8000"],
        "allow_credentials": True,
        "allow_methods": ["GET", "POST", "PUT", "DELETE", "OPTIONS"],
        "allow_headers": ["*"],
        "expose_headers": ["X-Process-Time", "X-Total-Count"],
        "max_age": 600,  # Cache preflight requests for 10 minutes
    }
    
    app.add_middleware(
        CORSMiddleware,
        **cors_config
    )
    
    return app 