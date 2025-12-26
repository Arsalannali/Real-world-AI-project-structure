#!/usr/bin/env python3
"""
Ollama Service Router
"""

from fastapi import APIRouter, HTTPException, Body
from datetime import datetime
from typing import Dict, List, Optional, Any
from pydantic import BaseModel, Field
import sys
import os

# Add project root to path for imports
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..'))

from backend.services.ollama_service import get_ollama_service
from backend.utils.logger import api_logger, ollama_logger

router = APIRouter(prefix="/ollama", tags=["Ollama"])

# Pydantic models for request/response
class TextGenerationRequest(BaseModel):
    prompt: str = Field(..., description="Text prompt for generation")
    model: Optional[str] = Field(None, description="Model to use for generation")
    temperature: Optional[float] = Field(None, ge=0.0, le=2.0, description="Generation temperature")
    max_tokens: Optional[int] = Field(None, ge=1, le=8192, description="Maximum tokens to generate")
    stream: bool = Field(False, description="Whether to stream the response")

class ChatMessage(BaseModel):
    role: str = Field(..., description="Message role (system, user, assistant)")
    content: str = Field(..., description="Message content")

class ChatCompletionRequest(BaseModel):
    messages: List[ChatMessage] = Field(..., description="List of chat messages")
    model: Optional[str] = Field(None, description="Model to use for completion")
    temperature: Optional[float] = Field(None, ge=0.0, le=2.0, description="Generation temperature")
    max_tokens: Optional[int] = Field(None, ge=1, le=8192, description="Maximum tokens to generate")

@router.get("/status")
async def ollama_status():
    """Check Ollama service health"""
    api_logger.info("Ollama health check requested")
    
    try:
        ollama_service = get_ollama_service()
        health_status = ollama_service.health_check()
        
        api_logger.info(f"Ollama health check completed - Status: {health_status['status']}")
        return health_status
        
    except Exception as e:
        api_logger.error(f"Ollama health check failed: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to check Ollama health")

@router.get("/models")
async def get_models():
    """Get list of available Ollama models"""
    api_logger.info("Ollama models list requested")
    
    try:
        ollama_service = get_ollama_service()
        success, models, error = ollama_service.get_models()
        
        if success:
            response = {
                "timestamp": datetime.now().isoformat(),
                "models": models,
                "count": len(models)
            }
            api_logger.info(f"Retrieved {len(models)} models from Ollama")
            return response
        else:
            raise HTTPException(status_code=500, detail=f"Failed to get models: {error}")
            
    except HTTPException:
        raise
    except Exception as e:
        api_logger.error(f"Failed to get Ollama models: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to get models")

@router.get("/models/{model_name}")
async def get_model_info(model_name: str):
    """Get information about a specific model"""
    api_logger.info(f"Model info requested for: {model_name}")
    
    try:
        ollama_service = get_ollama_service()
        success, model_info, error = ollama_service.get_model_info(model_name)
        
        if success:
            response = {
                "timestamp": datetime.now().isoformat(),
                "model_name": model_name,
                "info": model_info
            }
            api_logger.info(f"Retrieved model info for {model_name}")
            return response
        else:
            raise HTTPException(status_code=404, detail=f"Model not found: {error}")
            
    except HTTPException:
        raise
    except Exception as e:
        api_logger.error(f"Failed to get model info for {model_name}: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to get model info")

@router.post("/generate")
async def generate_text(request: TextGenerationRequest):
    """Generate text using Ollama model"""
    api_logger.info(f"Text generation requested with model: {request.model or 'default'}")
    
    try:
        ollama_service = get_ollama_service()
        success, response_data, error = ollama_service.generate_text(
            prompt=request.prompt,
            model=request.model,
            temperature=request.temperature,
            max_tokens=request.max_tokens,
            stream=request.stream
        )
        
        if success:
            response = {
                "timestamp": datetime.now().isoformat(),
                "model": request.model or "default",
                "prompt": request.prompt,
                "response": response_data,
                "success": True
            }
            api_logger.info("Text generation completed successfully")
            return response
        else:
            raise HTTPException(status_code=500, detail=f"Text generation failed: {error}")
            
    except HTTPException:
        raise
    except Exception as e:
        api_logger.error(f"Text generation failed: {str(e)}")
        raise HTTPException(status_code=500, detail="Text generation failed")

@router.post("/chat")
async def chat_completion(request: ChatCompletionRequest):
    """Generate chat completion using Ollama model"""
    api_logger.info(f"Chat completion requested with model: {request.model or 'default'}")
    
    try:
        ollama_service = get_ollama_service()
        success, response_data, error = ollama_service.chat_completion(
            messages=[msg.dict() for msg in request.messages],
            model=request.model,
            temperature=request.temperature,
            max_tokens=request.max_tokens
        )
        
        if success:
            response = {
                "timestamp": datetime.now().isoformat(),
                "model": request.model or "default",
                "messages": [msg.dict() for msg in request.messages],
                "response": response_data,
            "success": True
            }
            api_logger.info("Chat completion completed successfully")
            return response
        else:
            raise HTTPException(status_code=500, detail=f"Chat completion failed: {error}")
            
    except HTTPException:
        raise
    except Exception as e:
        api_logger.error(f"Chat completion failed: {str(e)}")
        raise HTTPException(status_code=500, detail="Chat completion failed")

@router.get("/info")
async def get_ollama_info():
    """Get Ollama service information"""
    api_logger.info("Ollama service info requested")
    
    try:
        ollama_service = get_ollama_service()
        service_info = ollama_service.get_service_info()
        
        api_logger.info("Ollama service info provided")
        return service_info
        
    except Exception as e:
        api_logger.error(f"Failed to get Ollama service info: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to get service info")

@router.get("/test")
async def test_ollama_connection():
    """Test Ollama connection"""
    api_logger.info("Ollama connection test requested")
    
    try:
        ollama_service = get_ollama_service()
        success, message = ollama_service.test_connection()
        
        response = {
            "timestamp": datetime.now().isoformat(),
            "connection_test": success,
            "message": message
        }
        
        if success:
            api_logger.info("Ollama connection test passed")
        else:
            api_logger.warning(f"Ollama connection test failed: {message}")
            
        return response
        
    except Exception as e:
        api_logger.error(f"Ollama connection test failed: {str(e)}")
        raise HTTPException(status_code=500, detail="Connection test failed") 