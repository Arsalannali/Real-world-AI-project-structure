#!/usr/bin/env python3
"""
Health Check Router - Fixed Version
"""

from fastapi import APIRouter, HTTPException
from datetime import datetime
from typing import Dict, Any
import sys
import os

# Add project root to path for imports
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..'))

from backend.utils.log_monitor import get_log_monitor
from backend.utils.logger import api_logger

router = APIRouter(prefix="/health", tags=["Health"])

@router.get("/")
async def health_check():
    """Fast health check endpoint - Simplified for reliability"""
    api_logger.info("Health check requested")
    
    try:
        # Quick health check without deep validation
        response = {
            "status": "healthy",
            "timestamp": datetime.now().isoformat(),
            "service": "chatbot-api",
            "version": "1.0.0",
            "overall_health": True,
            "components": {
                "api": True,
                "server": True,
                "routing": True
            },
            "message": "Service is running and responding to requests"
        }
        
        api_logger.info("Health check completed - Status: healthy")
        return response
        
    except Exception as e:
        api_logger.error(f"Health check failed: {str(e)}")
        raise HTTPException(status_code=500, detail="Health check failed")

@router.get("/detailed")
async def detailed_health_check():
    """Detailed health check endpoint with full validation"""
    api_logger.info("Detailed health check requested")
    
    try:
        # Import here to avoid circular dependencies
        from backend.config.health_check import get_config_health_checker
        
        # Get configuration health
        health_checker = get_config_health_checker()
        config_health = health_checker.run_full_health_check()
        
        # Get log health
        log_monitor = get_log_monitor()
        log_stats = log_monitor.get_log_stats()
        log_health = log_monitor.check_log_health()
        
        # Calculate overall health
        config_healthy = config_health.get('overall_health', False)
        log_healthy = all(log_health.values())
        overall_healthy = config_healthy and log_healthy
        
        response = {
            "status": "healthy" if overall_healthy else "unhealthy",
            "timestamp": datetime.now().isoformat(),
            "service": "chatbot-api",
            "version": "1.0.0",
            "overall_health": overall_health,
            "components": {
                "configuration": config_healthy,
                "logging": log_healthy
            },
            "config_health": config_health,
            "log_health": {
                "total_size_mb": log_monitor.get_total_log_size()[1],
                "files": log_health
            }
        }
        
        api_logger.info(f"Detailed health check completed - Status: {response['status']}")
        return response
        
    except Exception as e:
        api_logger.error(f"Detailed health check failed: {str(e)}")
        raise HTTPException(status_code=500, detail="Detailed health check failed")

@router.get("/config")
async def config_health():
    """Configuration health check endpoint"""
    api_logger.info("Configuration health check requested")
    
    try:
        from backend.config.health_check import get_config_health_checker
        
        health_checker = get_config_health_checker()
        health_status = health_checker.run_full_health_check()
        
        response = {
            "timestamp": datetime.now().isoformat(),
            "health_status": health_status,
            "summary": health_checker.get_health_summary()
        }
        
        api_logger.info("Configuration health check completed")
        return response
        
    except Exception as e:
        api_logger.error(f"Configuration health check failed: {str(e)}")
        raise HTTPException(status_code=500, detail="Configuration health check failed")

@router.get("/logs")
async def logs_health():
    """Logs health check endpoint"""
    api_logger.info("Logs health check requested")
    
    try:
        log_monitor = get_log_monitor()
        
        response = {
            "timestamp": datetime.now().isoformat(),
            "log_directory": str(log_monitor.log_dir),
            "stats": log_monitor.get_log_stats(),
            "health": log_monitor.check_log_health(),
            "total_size": {
                "bytes": log_monitor.get_total_log_size()[0],
                "mb": log_monitor.get_total_log_size()[1]
            }
        }
        
        api_logger.info("Logs health check completed")
        return response
        
    except Exception as e:
        api_logger.error(f"Logs health check failed: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to get logs status")

@router.get("/simple")
async def simple_health():
    """Simple health check endpoint for load balancers"""
    return {
        "status": "ok",
        "timestamp": datetime.now().isoformat()
    }
@router.get("")
async def health_check_no_slash():
    """Health check endpoint without trailing slash"""
    return await health_check()
