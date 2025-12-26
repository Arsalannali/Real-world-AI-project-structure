#!/usr/bin/env python3
"""
Enhanced Main FastAPI Application for Chatbot with Web UI & CrewAI Integration
"""

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse
import uvicorn
import logging
from datetime import datetime
import os
import sys
from dotenv import load_dotenv

# Add project root to path for imports
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

# Import our enhanced components
from middleware.manager import setup_all_middleware
from utils.logger import log_startup, log_shutdown, system_logger
from config.health_check import get_config_health_checker
from utils.log_monitor import get_log_monitor

# Import routers
from routers import health, system, ollama

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(
    level=getattr(logging, os.getenv('LOG_LEVEL', 'INFO')),
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Create FastAPI app
app = FastAPI(
    title="Chatbot API",
    description="Web-based chatbot interface with CrewAI integration",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Setup all middleware
setup_all_middleware(app)

# Include routers
app.include_router(health.router)
app.include_router(system.router)
app.include_router(ollama.router)

@app.on_event("startup")
async def startup_event():
    """Application startup event"""
    log_startup()
    
    # Run configuration health check
    health_checker = get_config_health_checker()
    health_status = health_checker.run_full_health_check()
    
    if not health_status.get('overall_health', False):
        system_logger.warning("Configuration health check found issues")
        system_logger.info(health_checker.get_health_summary())
    else:
        system_logger.info("✅ Configuration health check passed")
    
    # Log startup completion
    system_logger.info("🚀 Chatbot API startup complete")

@app.on_event("shutdown")
async def shutdown_event():
    """Application shutdown event"""
    log_shutdown()
    
    # Log final log summary
    log_monitor = get_log_monitor()
    log_monitor.log_summary()

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Chatbot API is running",
        "version": "1.0.0",
        "timestamp": datetime.now().isoformat(),
        "status": "active",
        "docs": "/docs",
        "health": "/health",
        "system": "/system",
        "ollama": "/ollama"
    }

@app.get("/info")
async def info():
    """API information endpoint"""
    return {
        "name": "Chatbot API",
        "version": "1.0.0",
        "description": "Web-based chatbot interface with CrewAI integration",
        "features": [
            "FastAPI backend with enhanced middleware",
            "CrewAI agent integration",
            "Ollama LLM support",
            "Comprehensive logging with monitoring",
            "Configuration health checking",
            "RESTful API endpoints"
        ],
        "endpoints": {
            "root": "/",
            "health": "/health",
            "system": "/system",
            "ollama": "/ollama",
            "docs": "/docs"
        },
        "timestamp": datetime.now().isoformat()
    }

if __name__ == "__main__":
    # Get configuration from environment variables
    host = os.getenv('SERVER_HOST', '0.0.0.0')
    port = int(os.getenv('SERVER_PORT', '8000'))
    debug = os.getenv('DEBUG_MODE', 'true').lower() == 'true'
    
    logger.info(f"Starting server on {host}:{port}")
    logger.info(f"Debug mode: {debug}")
    
    # Start the server
    uvicorn.run(
        "main:app",
        host=host,
        port=port,
        reload=debug,
        log_level="info"
    ) 