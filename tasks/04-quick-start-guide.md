# Quick Start Guide: Chatbot with Web UI & CrewAI Integration

## 🚀 Get Started in 30 Minutes

This guide will help you set up the basic project structure and get your first endpoint running.

---

## Step 1: Project Setup (5 minutes)

### Create Project Structure
```bash
# Create main project directory
mkdir -p project_demo_aug/{backend,frontend,logs,docs,tests,config,scripts}

# Navigate to project directory
cd project_demo_aug

# Create Python virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate  # On macOS/Linux
# or
venv\Scripts\activate     # On Windows
```

### Install Basic Dependencies
```bash
# Upgrade pip
pip install --upgrade pip

# Install core packages
pip install fastapi uvicorn python-dotenv requests pydantic

# Create requirements.txt
pip freeze > requirements.txt
```

---

## Step 2: Verify Ollama Connection (5 minutes)

### Create Connection Test Script
Create `scripts/test_ollama.py`:
```python
import requests
import json

def test_ollama_connection():
    url = "http://192.168.1.7:11434/api/tags"
    try:
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            print("✅ Ollama connection successful")
            models = response.json()
            print(f"Available models: {[m['name'] for m in models['models']]}")
            return True
        else:
            print(f"❌ Ollama connection failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Ollama connection error: {e}")
        return False

if __name__ == "__main__":
    test_ollama_connection()
```

### Test Connection
```bash
# Run the test script
python scripts/test_ollama.py
```

**Expected Output:**
```
✅ Ollama connection successful
Available models: ['llama2', 'mistral', ...]
```

---

## Step 3: Create Basic FastAPI Server (10 minutes)

### Create Main Application File
Create `backend/main.py`:
```python
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from datetime import datetime
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="Chatbot API", version="1.0.0")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
async def health_check():
    return {"status": "healthy", "timestamp": datetime.now().isoformat()}

@app.get("/")
async def root():
    return {"message": "Chatbot API is running"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
```

### Create Environment File
Create `.env`:
```bash
# Ollama Configuration
OLLAMA_HOST=192.168.1.7
OLLAMA_PORT=11434
OLLAMA_MODEL=llama2
OLLAMA_TEMPERATURE=0.7
OLLAMA_MAX_TOKENS=2048

# Server Configuration
SERVER_HOST=0.0.0.0
SERVER_PORT=8000
DEBUG_MODE=true
```

---

## Step 4: Test Your First Endpoint (5 minutes)

### Start the Server
```bash
# Make sure you're in the project directory with venv activated
cd backend
python main.py
```

**Expected Output:**
```
INFO:     Started server process [12345]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
```

### Test the API
Open a new terminal and test the endpoints:
```bash
# Test health endpoint
curl http://localhost:8000/health

# Test root endpoint
curl http://localhost:8000/
```

**Expected Responses:**
```json
{"status": "healthy", "timestamp": "2024-01-15T10:30:00.000000"}
{"message": "Chatbot API is running"}
```

---

## Step 5: Create Basic Logging (5 minutes)

### Create Logging Utility
Create `backend/utils/logger.py`:
```python
import logging
import logging.handlers
import os

def setup_logger(name: str, log_file: str, level=logging.INFO):
    """Set up logger with rotating file handler"""
    
    # Create logs directory if it doesn't exist
    os.makedirs(os.path.dirname(log_file), exist_ok=True)
    
    # Create formatter
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    
    # Create rotating file handler
    handler = logging.handlers.RotatingFileHandler(
        log_file, maxBytes=10*1024*1024, backupCount=5
    )
    handler.setFormatter(formatter)
    
    # Create logger
    logger = logging.getLogger(name)
    logger.setLevel(level)
    logger.addHandler(handler)
    
    return logger

# Create specific loggers
chat_logger = setup_logger('chat', 'logs/chat.log')
system_logger = setup_logger('system', 'logs/system.log')
```

### Test Logging
Add this to your `main.py`:
```python
from backend.utils.logger import system_logger

@app.get("/test-log")
async def test_log():
    system_logger.info("Test log message from API")
    return {"message": "Log entry created"}
```

Test it:
```bash
curl http://localhost:8000/test-log
```

Check the log file:
```bash
cat logs/system.log
```

---

## 🎯 What You've Accomplished

✅ **Project structure created**  
✅ **Python environment set up**  
✅ **Ollama connection verified**  
✅ **Basic FastAPI server running**  
✅ **Health endpoint working**  
✅ **Logging system functional**  
✅ **CORS configured for frontend**  

---

## 🚀 Next Steps

### Immediate Next Actions (Today)
1. **Install CrewAI**: `pip install crewai`
2. **Create Ollama client**: Implement basic Ollama integration
3. **Test CrewAI agent**: Create simple agent with Ollama

### This Week's Goals
- Complete Phase 1 (Environment & Setup)
- Begin Phase 2 (Backend Foundation)
- Implement CrewAI agent integration

---

## 🔧 Troubleshooting

### Common Issues

**Ollama Connection Failed:**
```bash
# Check if Ollama is running on the target machine
ssh user@192.168.1.7 "systemctl status ollama"

# Test network connectivity
ping 192.168.1.7
telnet 192.168.1.7 11434
```

**Port Already in Use:**
```bash
# Find process using port 8000
lsof -i :8000

# Kill the process
kill -9 <PID>
```

**Import Errors:**
```bash
# Make sure virtual environment is activated
source venv/bin/activate

# Reinstall packages
pip install -r requirements.txt
```

---

## 📚 Resources

- **FastAPI Documentation**: https://fastapi.tiangolo.com/
- **CrewAI Documentation**: https://docs.crewai.com/
- **Ollama API Reference**: https://github.com/ollama/ollama/blob/main/docs/api.md
- **Project Task Plan**: `tasks/01-phase-wise-task-plan.md`

---

## 🎉 Congratulations!

You now have a working foundation for your chatbot project! The basic FastAPI server is running, logging is working, and you're ready to start building the CrewAI agent.

**Next milestone**: Implement the CrewAI agent with Ollama integration.

---

## 📞 Need Help?

If you encounter issues:
1. Check the troubleshooting section above
2. Review the detailed task plan in `tasks/01-phase-wise-task-plan.md`
3. Check the technical checklist in `tasks/03-technical-implementation-checklist.md`
4. Ensure all dependencies are installed correctly

**Remember**: Each phase builds on the previous one, so make sure each step is working before moving to the next! 