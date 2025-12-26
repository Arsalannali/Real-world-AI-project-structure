#!/usr/bin/env python3
"""
Enhanced Logging System for Chatbot Application
"""

import logging
import logging.handlers
import os
import sys
from datetime import datetime
from pathlib import Path

# Add project root to path for imports
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..'))

from backend.config.settings import settings

def setup_logger(name: str, log_file: str, level=logging.INFO, max_bytes=None, backup_count=None):
    """Setup a logger with rotating file handler"""
    
    # Create logs directory if it doesn't exist
    log_dir = Path(settings.log_file_path)
    log_dir.mkdir(parents=True, exist_ok=True)
    
    # Create logger
    logger = logging.getLogger(name)
    logger.setLevel(level)
    
    # Avoid adding handlers multiple times
    if logger.handlers:
        return logger
    
    # Create formatter
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    
    # Create rotating file handler
    if max_bytes is None:
        max_bytes = int(settings.log_max_size.replace('MB', '')) * 1024 * 1024
    
    if backup_count is None:
        backup_count = settings.log_backup_count
    
    file_handler = logging.handlers.RotatingFileHandler(
        log_dir / log_file,
        maxBytes=max_bytes,
        backupCount=backup_count
    )
    file_handler.setLevel(level)
    file_handler.setFormatter(formatter)
    
    # Create console handler for debug mode
    if settings.debug_mode:
        console_handler = logging.StreamHandler()
        console_handler.setLevel(level)
        console_handler.setFormatter(formatter)
        logger.addHandler(console_handler)
    
    # Add file handler
    logger.addHandler(file_handler)
    
    return logger

def create_loggers():
    """Create all application loggers"""
    
    # Get log level from settings
    log_level = getattr(logging, settings.log_level.upper(), logging.INFO)
    
    # Create loggers
    loggers = {}
    
    # Chat logger for user queries and agent responses
    loggers['chat'] = setup_logger(
        'chat',
        'chat.log',
        level=log_level,
        max_bytes=int(settings.log_max_size.replace('MB', '')) * 1024 * 1024,
        backup_count=settings.log_backup_count
    )
    
    # System logger for system operations and API calls
    loggers['system'] = setup_logger(
        'system',
        'system.log',
        level=log_level,
        max_bytes=int(settings.log_max_size.replace('MB', '')) * 1024 * 1024,
        backup_count=settings.log_backup_count
    )
    
    # Error logger for errors and exceptions
    loggers['error'] = setup_logger(
        'error',
        'error.log',
        level=logging.ERROR,
        max_bytes=int(settings.log_max_size.replace('MB', '')) * 1024 * 1024,
        backup_count=settings.log_backup_count
    )
    
    # API logger for API endpoint access
    loggers['api'] = setup_logger(
        'api',
        'api.log',
        level=log_level,
        max_bytes=int(settings.log_max_size.replace('MB', '')) * 1024 * 1024,
        backup_count=settings.log_backup_count
    )
    
    # Ollama logger for Ollama API interactions
    loggers['ollama'] = setup_logger(
        'ollama',
        'ollama.log',
        level=log_level,
        max_bytes=int(settings.log_max_size.replace('MB', '')) * 1024 * 1024,
        backup_count=settings.log_backup_count
    )
    
    return loggers

# Create all loggers
loggers = create_loggers()

# Export logger instances
chat_logger = loggers['chat']
system_logger = loggers['system']
error_logger = loggers['error']
api_logger = loggers['api']
ollama_logger = loggers['ollama']

def log_startup():
    """Log application startup information"""
    system_logger.info("🚀 Chatbot API starting up...")
    system_logger.info(f"📊 Environment: {'Development' if settings.debug_mode else 'Production'}")
    system_logger.info(f"🌐 Server will run on {settings.server_host}:{settings.server_port}")
    system_logger.info(f"🔧 Debug mode: {settings.debug_mode}")
    system_logger.info(f"📝 Log level: {settings.log_level}")
    system_logger.info(f"🤖 Ollama host: {settings.ollama_host}:{settings.ollama_port}")
    system_logger.info(f"🧠 Default model: {settings.ollama_model}")

def log_shutdown():
    """Log application shutdown information"""
    system_logger.info("🛑 Chatbot API shutting down...")
    system_logger.info("Cleaning up resources...")

def test_logging():
    """Test all loggers to ensure they're working"""
    print("Testing logging system...")
    
    # Test each logger
    chat_logger.info("Chat logger test message")
    system_logger.info("System logger test message")
    error_logger.error("Error logger test message")
    api_logger.info("API logger test message")
    ollama_logger.info("Ollama logger test message")
    
    print("✅ All loggers tested successfully")
    print("Check the logs/ directory for log files")

if __name__ == "__main__":
    test_logging() 