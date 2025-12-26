#!/usr/bin/env python3
"""
Configuration management for the Chatbot API
"""

from pydantic_settings import BaseSettings
from pydantic import Field, validator
from typing import Optional
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Settings(BaseSettings):
    """Application settings loaded from environment variables"""
    
    # Ollama Configuration
    ollama_host: str = Field(
        default="192.168.1.7",
        description="Ollama server host address"
    )
    ollama_port: int = Field(
        default=11434,
        description="Ollama server port"
    )
    ollama_model: str = Field(
        default="llama3:latest",
        description="Default Ollama model to use"
    )
    ollama_temperature: float = Field(
        default=0.7,
        ge=0.0,
        le=2.0,
        description="Model temperature (0.0 to 2.0)"
    )
    ollama_max_tokens: int = Field(
        default=2048,
        ge=1,
        le=8192,
        description="Maximum tokens to generate (1 to 8192)"
    )
    
    # Server Configuration
    server_host: str = Field(
        default="0.0.0.0",
        description="Server host address"
    )
    server_port: int = Field(
        default=8000,
        ge=1,
        le=65535,
        description="Server port (1 to 65535)"
    )
    debug_mode: bool = Field(
        default=True,
        description="Enable debug mode"
    )
    
    # Logging Configuration
    log_level: str = Field(
        default="INFO",
        description="Logging level"
    )
    log_file_path: str = Field(
        default="./logs",
        description="Path to log files directory"
    )
    log_max_size: str = Field(
        default="10MB",
        description="Maximum log file size"
    )
    log_backup_count: int = Field(
        default=5,
        ge=0,
        description="Number of backup log files to keep"
    )
    
    @validator('log_level')
    def validate_log_level(cls, v):
        """Validate log level"""
        valid_levels = ['DEBUG', 'INFO', 'WARNING', 'ERROR', 'CRITICAL']
        if v.upper() not in valid_levels:
            raise ValueError(f'Log level must be one of: {valid_levels}')
        return v.upper()
    
    @validator('ollama_temperature')
    def validate_temperature(cls, v):
        """Validate temperature range"""
        if not 0.0 <= v <= 2.0:
            raise ValueError('Temperature must be between 0.0 and 2.0')
        return v
    
    @validator('ollama_max_tokens')
    def validate_max_tokens(cls, v):
        """Validate max tokens range"""
        if not 1 <= v <= 8192:
            raise ValueError('Max tokens must be between 1 and 8192')
        return v
    
    @property
    def ollama_url(self) -> str:
        """Get full Ollama URL"""
        return f"http://{self.ollama_host}:{self.ollama_port}"
    
    @property
    def server_url(self) -> str:
        """Get full server URL"""
        return f"http://{self.server_host}:{self.server_port}"
    
    class Config:
        env_file = ".env"
        case_sensitive = False
        env_prefix = ""

# Create global settings instance
settings = Settings()

def get_settings() -> Settings:
    """Get application settings"""
    return settings

def validate_settings() -> bool:
    """Validate all settings and return True if valid"""
    try:
        # Test if settings can be created
        test_settings = Settings()
        
        # Additional validation can be added here
        print("✅ Settings validation passed")
        print(f"🌐 Ollama URL: {test_settings.ollama_url}")
        print(f"🚀 Server URL: {test_settings.server_url}")
        print(f"🤖 Default Model: {test_settings.ollama_model}")
        print(f"🌡️  Temperature: {test_settings.ollama_temperature}")
        print(f"📝 Max Tokens: {test_settings.ollama_max_tokens}")
        
        return True
    except Exception as e:
        print(f"❌ Settings validation failed: {e}")
        return False

if __name__ == "__main__":
    # Test settings when run directly
    print("🔧 Testing configuration settings...")
    if validate_settings():
        print("🎉 Configuration is valid!")
    else:
        print("⚠️  Configuration has issues!") 