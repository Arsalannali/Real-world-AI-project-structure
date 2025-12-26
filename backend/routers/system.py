#!/usr/bin/env python3
"""
System Management Router
"""

from fastapi import APIRouter, HTTPException
from datetime import datetime
from typing import Dict, Any
import sys
import os

# Add project root to path for imports
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..'))

from backend.utils.log_monitor import get_log_monitor
from backend.utils.logger import api_logger, system_logger

router = APIRouter(prefix="/system", tags=["System"])

@router.get("/info")
async def system_info():
    """Get system information"""
    api_logger.info("System info requested")
    
    try:
        response = {
            "timestamp": datetime.now().isoformat(),
            "service": "chatbot-api",
            "version": "1.0.0",
            "status": "running",
            "features": [
                "FastAPI backend with enhanced middleware",
                "CrewAI agent integration",
                "Ollama LLM support",
                "Comprehensive logging with monitoring",
                "Configuration health checking",
                "RESTful API endpoints"
            ]
        }
        
        api_logger.info("System info provided")
        return response
        
    except Exception as e:
        api_logger.error(f"System info failed: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to get system info")

@router.get("/logs/status")
async def logs_status():
    """Get log files status and health"""
    api_logger.info("Logs status requested")
    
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
        
        api_logger.info("Logs status provided")
        return response
        
    except Exception as e:
        api_logger.error(f"Logs status failed: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to get logs status")

@router.post("/logs/cleanup")
async def cleanup_logs():
    """Clean up old log files"""
    api_logger.info("Log cleanup requested")
    
    try:
        log_monitor = get_log_monitor()
        cleaned_count = log_monitor.cleanup_old_logs()
        
        response = {
            "message": f"Log cleanup completed",
            "cleaned_files": cleaned_count,
            "timestamp": datetime.now().isoformat()
        }
        
        system_logger.info(f"Log cleanup completed - {cleaned_count} files cleaned")
        api_logger.info(f"Log cleanup completed - {cleaned_count} files cleaned")
        
        return response
        
    except Exception as e:
        api_logger.error(f"Log cleanup failed: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to cleanup logs")

@router.get("/logs/summary")
async def logs_summary():
    """Get logs summary and health status"""
    api_logger.info("Logs summary requested")
    
    try:
        log_monitor = get_log_monitor()
        
        # Get detailed stats
        stats = log_monitor.get_log_stats()
        health = log_monitor.check_log_health()
        total_bytes, total_mb = log_monitor.get_total_log_size()
        
        # Create summary
        summary = {
            "timestamp": datetime.now().isoformat(),
            "overall_health": all(health.values()),
            "total_size_mb": total_mb,
            "files": {}
        }
        
        for log_file in log_monitor.log_files:
            if log_file in stats:
                stat = stats[log_file]
                summary["files"][log_file] = {
                    "exists": stat["exists"],
                    "size_mb": stat["size_mb"],
                    "modified": stat["modified"],
                    "healthy": health.get(log_file, False)
                }
        
        api_logger.info("Logs summary provided")
        return summary
        
    except Exception as e:
        api_logger.error(f"Logs summary failed: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to get logs summary")

@router.get("/endpoints")
async def list_endpoints():
    """List all available API endpoints"""
    api_logger.info("Endpoints list requested")
    
    try:
        response = {
            "timestamp": datetime.now().isoformat(),
            "endpoints": {
                "root": {
                    "path": "/",
                    "method": "GET",
                    "description": "Root endpoint with API information"
                },
                "health": {
                    "path": "/health",
                    "method": "GET",
                    "description": "Comprehensive health check"
                },
                "health_simple": {
                    "path": "/health/simple",
                    "method": "GET",
                    "description": "Simple health check for load balancers"
                },
                "health_config": {
                    "path": "/health/config",
                    "method": "GET",
                    "description": "Configuration health check"
                },
                "health_logs": {
                    "path": "/health/logs",
                    "method": "GET",
                    "description": "Logs health check"
                },
                "system_info": {
                    "path": "/system/info",
                    "method": "GET",
                    "description": "System information"
                },
                "logs_status": {
                    "path": "/system/logs/status",
                    "method": "GET",
                    "description": "Log files status and health"
                },
                "logs_cleanup": {
                    "path": "/system/logs/cleanup",
                    "method": "POST",
                    "description": "Clean up old log files"
                },
                "logs_summary": {
                    "path": "/system/logs/summary",
                    "method": "GET",
                    "description": "Logs summary and health status"
                },
                "endpoints": {
                    "path": "/system/endpoints",
                    "method": "GET",
                    "description": "List all available endpoints"
                },
                "docs": {
                    "path": "/docs",
                    "method": "GET",
                    "description": "Interactive API documentation"
                },
                "redoc": {
                    "path": "/redoc",
                    "method": "GET",
                    "description": "Alternative API documentation"
                }
            }
        }
        
        api_logger.info("Endpoints list provided")
        return response
        
    except Exception as e:
        api_logger.error(f"Endpoints list failed: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to get endpoints list") 