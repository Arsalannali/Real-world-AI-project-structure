# 🔧 API Reference Documentation

This document provides comprehensive documentation for all API endpoints in the Chatbot API system.

## 🌐 Base URL

```
http://localhost:8000
```

## 📋 API Overview

The Chatbot API provides the following endpoint categories:
- **Health Monitoring**: System health and status checks
- **System Management**: System information and log management
- **Ollama Integration**: LLM interaction and model management
- **CrewAI Orchestration**: Agent management (Phase 3)

## 🔍 Authentication

Currently, the API operates without authentication. Future versions will include:
- API key authentication
- JWT token-based authentication
- Role-based access control

## 📊 Response Format

All API responses follow a consistent JSON format:

```json
{
  "status": "success|error",
  "data": {...},
  "message": "Human readable message",
  "timestamp": "ISO 8601 timestamp"
}
```

## 🏥 Health Endpoints

### GET `/health/`
**Fast health check endpoint**

**Response:**
```json
{
  "status": "healthy",
  "timestamp": "2025-08-29T06:24:06.858131",
  "service": "chatbot-api",
  "version": "1.0.0",
  "overall_health": true,
  "components": {
    "api": true,
    "server": true,
    "routing": true
  },
  "message": "Service is running and responding to requests"
}
```

### GET `/health/simple`
**Simplified health check**

**Response:**
```json
{
  "status": "healthy",
  "timestamp": "2025-08-29T06:24:06.858131",
  "message": "Service is healthy"
}
```

### GET `/health/detailed`
**Comprehensive health check with configuration validation**

**Response:**
```json
{
  "status": "healthy",
  "timestamp": "2025-08-29T06:24:06.858131",
  "service": "chatbot-api",
  "version": "1.0.0",
  "overall_health": true,
  "components": {
    "api": true,
    "server": true,
    "routing": true,
    "configuration": true,
    "ollama": true,
    "logging": true
  },
  "configuration": {
    "ollama_host": "localhost:11434",
    "ollama_model": "llama3:latest",
    "server_host": "0.0.0.0",
    "server_port": 8000,
    "log_level": "INFO"
  },
  "ollama_status": {
    "connected": true,
    "models_available": 5,
    "default_model": "llama3:latest"
  },
  "message": "All systems operational"
}
```

## 🖥️ System Endpoints

### GET `/`
**Root endpoint with system information**

**Response:**
```json
{
  "status": "success",
  "data": {
    "service": "Chatbot API",
    "version": "1.0.0",
    "description": "Intelligent chatbot with local LLM integration",
    "endpoints": {
      "health": "/health",
      "system": "/system",
      "ollama": "/ollama",
      "docs": "/docs"
    }
  },
  "message": "Welcome to Chatbot API",
  "timestamp": "2025-08-29T06:24:06.858131"
}
```

### GET `/system/info`
**System information and status**

**Response:**
```json
{
  "status": "success",
  "data": {
    "system_info": {
      "platform": "darwin",
      "python_version": "3.11.0",
      "fastapi_version": "0.104.1",
      "uvicorn_version": "0.24.0"
    },
    "application_info": {
      "name": "Chatbot API",
      "version": "1.0.0",
      "environment": "development",
      "debug_mode": true
    },
    "server_info": {
      "host": "0.0.0.0",
      "port": 8000,
      "startup_time": "2025-08-29T06:24:05.355"
    }
  },
  "message": "System information retrieved successfully",
  "timestamp": "2025-08-29T06:24:06.858131"
}
```

### GET `/system/logs/status`
**Log files status and information**

**Response:**
```json
{
  "status": "success",
  "data": {
    "log_directory": "./logs",
    "total_log_files": 4,
    "log_files": [
      {
        "name": "api.log",
        "size": "2.1KB",
        "last_modified": "2025-08-29T06:24:06.859",
        "status": "healthy"
      },
      {
        "name": "system.log",
        "size": "1.8KB",
        "last_modified": "2025-08-29T06:24:05.412",
        "status": "healthy"
      },
      {
        "name": "ollama.log",
        "size": "856B",
        "last_modified": "2025-08-29T06:24:47.374",
        "status": "healthy"
      },
      {
        "name": "error.log",
        "size": "0B",
        "last_modified": "2025-08-29T06:24:03.032",
        "status": "healthy"
      }
    ],
    "total_size": "4.7KB",
    "status": "healthy"
  },
  "message": "Log status retrieved successfully",
  "timestamp": "2025-08-29T06:24:06.858131"
}
```

### GET `/system/logs/summary`
**Log summary with recent activity**

**Response:**
```json
{
  "status": "success",
  "data": {
    "summary": {
      "total_requests": 15,
      "successful_requests": 15,
      "error_requests": 0,
      "average_response_time": "0.045s",
      "last_request": "2025-08-29T06:24:47.366"
    },
    "recent_activity": [
      {
        "timestamp": "2025-08-29T06:24:47.366",
        "endpoint": "POST /ollama/chat",
        "status": "200",
        "response_time": "35.756s"
      },
      {
        "timestamp": "2025-08-29T06:24:06.856",
        "endpoint": "GET /health/",
        "status": "200",
        "response_time": "0.003s"
      }
    ]
  },
  "message": "Log summary retrieved successfully",
  "timestamp": "2025-08-29T06:24:06.858131"
}
```

### GET `/system/endpoints`
**List of all available API endpoints**

**Response:**
```json
{
  "status": "success",
  "data": {
    "endpoints": [
      {
        "path": "/",
        "method": "GET",
        "description": "Root endpoint with system information",
        "tags": ["System"]
      },
      {
        "path": "/health",
        "method": "GET",
        "description": "Health check endpoint",
        "tags": ["Health"]
      },
      {
        "path": "/health/",
        "method": "GET",
        "description": "Detailed health check",
        "tags": ["Health"]
      },
      {
        "path": "/health/simple",
        "method": "GET",
        "description": "Simple health check",
        "tags": ["Health"]
      },
      {
        "path": "/health/detailed",
        "method": "GET",
        "description": "Comprehensive health check",
        "tags": ["Health"]
      },
      {
        "path": "/system/info",
        "method": "GET",
        "description": "System information",
        "tags": ["System"]
      },
      {
        "path": "/system/logs/status",
        "method": "GET",
        "description": "Log files status",
        "tags": ["System"]
      },
      {
        "path": "/system/logs/summary",
        "method": "GET",
        "description": "Log summary",
        "tags": ["System"]
      },
      {
        "path": "/system/endpoints",
        "method": "GET",
        "description": "List all endpoints",
        "tags": ["System"]
      },
      {
        "path": "/ollama/status",
        "method": "GET",
        "description": "Ollama service status",
        "tags": ["Ollama"]
      },
      {
        "path": "/ollama/models",
        "method": "GET",
        "description": "List available models",
        "tags": ["Ollama"]
      },
      {
        "path": "/ollama/models/{model_name}",
        "method": "GET",
        "description": "Get specific model info",
        "tags": ["Ollama"]
      },
      {
        "path": "/ollama/info",
        "method": "GET",
        "description": "Ollama service information",
        "tags": ["Ollama"]
      },
      {
        "path": "/ollama/generate",
        "method": "POST",
        "description": "Generate text with Ollama",
        "tags": ["Ollama"]
      },
      {
        "path": "/ollama/chat",
        "method": "POST",
        "description": "Chat completion with Ollama",
        "tags": ["Ollama"]
      }
    ],
    "total_endpoints": 15
  },
  "message": "Endpoints list retrieved successfully",
  "timestamp": "2025-08-29T06:24:06.858131"
}
```

## 🤖 Ollama Endpoints

### GET `/ollama/status`
**Check Ollama service health**

**Response:**
```json
{
  "status": "success",
  "data": {
    "ollama_status": {
      "connected": true,
      "host": "localhost:11434",
      "response_time": "0.045s",
      "models_available": 5,
      "default_model": "llama3:latest"
    },
    "models": [
      "deepseek-coder-v2:lite",
      "mistral:latest",
      "llama3:latest",
      "llama3.1:latest",
      "nomic-embed-text:latest"
    ]
  },
  "message": "Ollama service is healthy",
  "timestamp": "2025-08-29T06:24:06.858131"
}
```

### GET `/ollama/models`
**List all available Ollama models**

**Response:**
```json
{
  "status": "success",
  "data": {
    "models": [
      {
        "name": "deepseek-coder-v2:lite",
        "model": "deepseek-coder-v2:lite",
        "modified_at": "2025-08-13T22:44:03.277210928+05:00",
        "size": 8905126121,
        "digest": "63fb193b3a9b4322a18e8c6b250ca2e70a5ff531e962dbf95ba089b2566f2fa5",
        "details": {
          "parent_model": "",
          "format": "gguf",
          "family": "deepseek2",
          "families": ["deepseek2"],
          "parameter_size": "15.7B",
          "quantization_level": "Q4_0"
        }
      },
      {
        "name": "llama3:latest",
        "model": "llama3:latest",
        "modified_at": "2025-02-04T23:46:08.160854691+05:00",
        "size": 4661224676,
        "digest": "365c0bd3c000a25d28ddbf732fe1c6add414de7275464c4e4d1c3b5fcb5d8ad1",
        "details": {
          "parent_model": "",
          "format": "gguf",
          "family": "llama",
          "families": ["llama"],
          "parameter_size": "8.0B",
          "quantization_level": "Q4_0"
        }
      }
    ],
    "total_models": 5,
    "default_model": "llama3:latest"
  },
  "message": "Models retrieved successfully",
  "timestamp": "2025-08-29T06:24:06.858131"
}
```

### GET `/ollama/models/{model_name}`
**Get information about a specific model**

**Parameters:**
- `model_name` (path): Name of the model

**Response:**
```json
{
  "status": "success",
  "data": {
    "model": {
      "name": "llama3:latest",
      "model": "llama3:latest",
      "modified_at": "2025-02-04T23:46:08.160854691+05:00",
      "size": 4661224676,
      "digest": "365c0bd3c000a25d28ddbf732fe1c6add414de7275464c4e4d1c3b5fcb5d8ad1",
      "details": {
        "parent_model": "",
        "format": "gguf",
        "family": "llama",
        "families": ["llama"],
        "parameter_size": "8.0B",
        "quantization_level": "Q4_0"
      }
    }
  },
  "message": "Model information retrieved successfully",
  "timestamp": "2025-08-29T06:24:06.858131"
}
```

### GET `/ollama/info`
**Get Ollama service information**

**Response:**
```json
{
  "status": "success",
  "data": {
    "ollama_info": {
      "version": "0.1.29",
      "host": "localhost:11434",
      "models_directory": "/Users/macbook/.ollama/models",
      "total_models": 5,
      "total_size": "22.8GB"
    }
  },
  "message": "Ollama information retrieved successfully",
  "timestamp": "2025-08-29T06:24:06.858131"
}
```

### POST `/ollama/generate`
**Generate text with Ollama**

**Request Body:**
```json
{
  "prompt": "Hello, how are you?",
  "model": "llama3:latest",
  "temperature": 0.7,
  "max_tokens": 150,
  "stream": false
}
```

**Response:**
```json
{
  "status": "success",
  "data": {
    "generated_text": "Hello! I'm doing well, thank you for asking. I'm here to help you with any questions or tasks you might have. How can I assist you today?",
    "model": "llama3:latest",
    "prompt_tokens": 7,
    "completion_tokens": 25,
    "total_tokens": 32,
    "response_time": "2.45s"
  },
  "message": "Text generated successfully",
  "timestamp": "2025-08-29T06:24:06.858131"
}
```

### POST `/ollama/chat`
**Chat completion with Ollama**

**Request Body:**
```json
{
  "messages": [
    {
      "role": "user",
      "content": "Hello, how are you?"
    }
  ],
  "model": "llama3:latest",
  "temperature": 0.7,
  "max_tokens": 150,
  "stream": false
}
```

**Response:**
```json
{
  "status": "success",
  "data": {
    "response": {
      "role": "assistant",
      "content": "Hello! I'm doing well, thank you for asking. I'm here to help you with any questions or tasks you might have. How can I assist you today?"
    },
    "model": "llama3:latest",
    "usage": {
      "prompt_tokens": 7,
      "completion_tokens": 25,
      "total_tokens": 32
    },
    "response_time": "2.45s"
  },
  "message": "Chat completion successful",
  "timestamp": "2025-08-29T06:24:06.858131"
}
```

## ❌ Error Responses

### Standard Error Format
```json
{
  "status": "error",
  "error": {
    "type": "ValidationError",
    "message": "Invalid input data",
    "details": "Field 'prompt' is required"
  },
  "timestamp": "2025-08-29T06:24:06.858131"
}
```

### Common HTTP Status Codes
- **200**: Success
- **400**: Bad Request (validation error)
- **404**: Not Found (endpoint or resource not found)
- **422**: Unprocessable Entity (request validation failed)
- **500**: Internal Server Error

## 📝 Request/Response Examples

### cURL Examples

**Health Check:**
```bash
curl http://localhost:8000/health/
```

**System Information:**
```bash
curl http://localhost:8000/system/info
```

**Ollama Status:**
```bash
curl http://localhost:8000/ollama/status
```

**Text Generation:**
```bash
curl -X POST http://localhost:8000/ollama/generate \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "Hello, how are you?",
    "model": "llama3:latest",
    "temperature": 0.7,
    "max_tokens": 150
  }'
```

**Chat Completion:**
```bash
curl -X POST http://localhost:8000/ollama/chat \
  -H "Content-Type: application/json" \
  -d '{
    "messages": [
      {
        "role": "user",
        "content": "Hello, how are you?"
      }
    ],
    "model": "llama3:latest",
    "temperature": 0.7,
    "max_tokens": 150
  }'
```

## 🔄 Rate Limiting

Currently, the API operates without rate limiting. Future versions will include:
- Request rate limiting per client
- Token-based rate limiting
- Burst handling

## 📊 API Monitoring

The API provides built-in monitoring through:
- Health check endpoints
- Request/response logging
- Performance metrics
- Error tracking

## 🔗 Interactive Documentation

Access the interactive API documentation at:
```
http://localhost:8000/docs
```

This provides:
- Interactive endpoint testing
- Request/response schemas
- Authentication testing
- Example requests

---

*This API documentation is part of the Chatbot API project.*
*For architecture details, see the [Architecture Overview](../architecture/README.md).* 