#!/usr/bin/env python3
"""
Enhanced Ollama Service for LLM Integration
"""

import requests
import json
import time
from typing import Dict, List, Optional, Any, Tuple
from datetime import datetime
import logging
import sys
import os

# Add project root to path for imports
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..'))

from backend.config.settings import settings
from backend.utils.logger import ollama_logger, error_logger

class OllamaService:
    """Enhanced service for interacting with Ollama API"""
    
    def __init__(self):
        self.base_url = f"http://{settings.ollama_host}:{settings.ollama_port}"
        self.default_model = settings.ollama_model
        self.default_temperature = settings.ollama_temperature
        self.default_max_tokens = settings.ollama_max_tokens
        self.session = requests.Session()
        
        # Configure session timeout
        self.session.timeout = 30
        
        ollama_logger.info(f"Ollama service initialized for {self.base_url}")
    
    def _make_request(self, method: str, endpoint: str, **kwargs) -> Tuple[bool, Any, Optional[str]]:
        """Make HTTP request to Ollama API with error handling"""
        url = f"{self.base_url}{endpoint}"
        
        try:
            ollama_logger.debug(f"Making {method} request to {url}")
            
            response = self.session.request(method, url, **kwargs)
            
            if response.status_code == 200:
                ollama_logger.debug(f"Request successful: {method} {endpoint}")
                return True, response.json() if response.content else None, None
            else:
                error_msg = f"HTTP {response.status_code}: {response.text}"
                ollama_logger.warning(f"Request failed: {method} {endpoint} - {error_msg}")
                return False, None, error_msg
                
        except requests.exceptions.Timeout:
            error_msg = "Request timeout"
            ollama_logger.error(f"Request timeout: {method} {endpoint}")
            return False, None, error_msg
            
        except requests.exceptions.ConnectionError:
            error_msg = "Connection error - Ollama service may be down"
            ollama_logger.error(f"Connection error: {method} {endpoint}")
            return False, None, error_msg
            
        except requests.exceptions.RequestException as e:
            error_msg = f"Request error: {str(e)}"
            ollama_logger.error(f"Request error: {method} {endpoint} - {error_msg}")
            return False, None, error_msg
            
        except Exception as e:
            error_msg = f"Unexpected error: {str(e)}"
            error_logger.error(f"Unexpected error in Ollama service: {error_msg}", exc_info=True)
            return False, None, error_msg
    
    def get_models(self) -> Tuple[bool, List[Dict], Optional[str]]:
        """Get list of available models"""
        success, data, error = self._make_request("GET", "/api/tags")
        
        if success and data:
            models = data.get('models', [])
            ollama_logger.info(f"Retrieved {len(models)} models from Ollama")
            return True, models, None
        else:
            return False, [], error
    
    def get_model_info(self, model_name: str = None) -> Tuple[bool, Dict, Optional[str]]:
        """Get information about a specific model"""
        if not model_name:
            model_name = self.default_model
            
        success, data, error = self._make_request("POST", "/api/show", json={"name": model_name})
        
        if success and data:
            ollama_logger.info(f"Retrieved model info for {model_name}")
            return True, data, None
        else:
            return False, {}, error
    
    def generate_text(
        self, 
        prompt: str, 
        model: str = None, 
        temperature: float = None,
        max_tokens: int = None,
        stream: bool = False
    ) -> Tuple[bool, Dict, Optional[str]]:
        """Generate text using Ollama model"""
        
        if not model:
            model = self.default_model
        if temperature is None:
            temperature = self.default_temperature
        if max_tokens is None:
            max_tokens = self.default_max_tokens
            
        payload = {
            "model": model,
            "prompt": prompt,
            "stream": stream,
            "options": {
                "temperature": temperature,
                "num_predict": max_tokens
            }
        }
        
        ollama_logger.info(f"Generating text with model {model} (temp: {temperature}, max_tokens: {max_tokens})")
        
        success, data, error = self._make_request("POST", "/api/generate", json=payload)
        
        if success and data:
            ollama_logger.info(f"Text generation successful with model {model}")
            return True, data, None
        else:
            return False, {}, error
    
    def chat_completion(
        self,
        messages: List[Dict],
        model: str = None,
        temperature: float = None,
        max_tokens: int = None
    ) -> Tuple[bool, Dict, Optional[str]]:
        """Generate chat completion using Ollama model"""
        
        if not model:
            model = self.default_model
        if temperature is None:
            temperature = self.default_temperature
        if max_tokens is None:
            max_tokens = self.default_max_tokens
            
        # Convert messages to Ollama format
        prompt = self._format_messages_to_prompt(messages)
        
        return self.generate_text(
            prompt=prompt,
            model=model,
            temperature=temperature,
            max_tokens=max_tokens,
            stream=False
        )
    
    def _format_messages_to_prompt(self, messages: List[Dict]) -> str:
        """Convert chat messages to a single prompt string"""
        prompt_parts = []
        
        for message in messages:
            role = message.get('role', 'user')
            content = message.get('content', '')
            
            if role == 'system':
                prompt_parts.append(f"System: {content}")
            elif role == 'user':
                prompt_parts.append(f"User: {content}")
            elif role == 'assistant':
                prompt_parts.append(f"Assistant: {content}")
        
        return "\n".join(prompt_parts)
    
    def health_check(self) -> Dict[str, Any]:
        """Check Ollama service health"""
        health_status = {
            "timestamp": datetime.now().isoformat(),
            "service": "ollama",
            "base_url": self.base_url,
            "status": "unknown",
            "models_available": 0,
            "default_model": self.default_model,
            "response_time": None,
            "error": None
        }
        
        try:
            start_time = time.time()
            success, data, error = self._make_request("GET", "/api/tags")
            response_time = time.time() - start_time
            
            health_status["response_time"] = round(response_time, 3)
            
            if success and data:
                models = data.get('models', [])
                health_status.update({
                    "status": "healthy",
                    "models_available": len(models),
                    "models": [model.get('name', 'unknown') for model in models]
                })
                ollama_logger.info(f"Health check passed - {len(models)} models available")
            else:
                health_status.update({
                    "status": "unhealthy",
                    "error": error
                })
                ollama_logger.warning(f"Health check failed: {error}")
                
        except Exception as e:
            health_status.update({
                "status": "error",
                "error": str(e)
            })
            error_logger.error(f"Health check error: {str(e)}", exc_info=True)
        
        return health_status
    
    def test_connection(self) -> Tuple[bool, str]:
        """Test basic connection to Ollama service"""
        success, data, error = self._make_request("GET", "/api/tags")
        
        if success:
            return True, "Connection successful"
        else:
            return False, f"Connection failed: {error}"
    
    def get_service_info(self) -> Dict[str, Any]:
        """Get comprehensive service information"""
        return {
            "service": "Ollama LLM Service",
            "version": "1.0.0",
            "base_url": self.base_url,
            "default_model": self.default_model,
            "default_temperature": self.default_temperature,
            "default_max_tokens": self.default_max_tokens,
            "features": [
                "Text generation",
                "Chat completion",
                "Model management",
                "Health monitoring",
                "Error handling"
            ],
            "timestamp": datetime.now().isoformat()
        }

def get_ollama_service() -> OllamaService:
    """Get Ollama service instance"""
    return OllamaService() 