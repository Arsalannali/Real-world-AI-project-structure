# 🔧 Troubleshooting Guide

This guide provides solutions for common issues encountered when deploying and running the Chatbot API.

## 📋 Table of Contents

1. [Server Issues](#server-issues)
2. [Ollama Integration Issues](#ollama-integration-issues)
3. [Configuration Issues](#configuration-issues)
4. [Import and Module Issues](#import-and-module-issues)
5. [Performance Issues](#performance-issues)
6. [Logging Issues](#logging-issues)
7. [Network and Connectivity Issues](#network-and-connectivity-issues)
8. [Development Environment Issues](#development-environment-issues)

## 🚨 Server Issues

### Problem: Server Won't Start

**Symptoms:**
- FastAPI server fails to start
- Port already in use errors
- Import errors during startup

**Diagnostic Commands:**
```bash
# Check if port is already in use
lsof -i :8000
netstat -tlnp | grep :8000

# Check Python version and environment
python --version
which python
pip list | grep fastapi

# Check for syntax errors
python -m py_compile backend/main.py
```

**Solutions:**

#### 1. Port Already in Use
```bash
# Kill existing process
sudo lsof -ti:8000 | xargs kill -9

# Or find and kill specific process
ps aux | grep "python main.py"
kill -9 <process_id>

# Alternative: Use different port
export SERVER_PORT=8001
python backend/main.py
```

#### 2. Import Errors
```bash
# Check Python path
python -c "import sys; print(sys.path)"

# Install missing dependencies
pip install -r requirements.txt

# Check virtual environment
source .venv/bin/activate
pip list
```

#### 3. Permission Issues
```bash
# Check file permissions
ls -la backend/main.py

# Fix permissions if needed
chmod +x backend/main.py

# Run with appropriate user
sudo -u www-data python backend/main.py
```

### Problem: Server Crashes on Startup

**Symptoms:**
- Server starts but immediately crashes
- Error messages in console
- No response from health endpoints

**Diagnostic Commands:**
```bash
# Check startup logs
tail -f logs/system.log

# Run with verbose output
python -v backend/main.py

# Check configuration
python -c "from backend.config.settings import settings; print(settings)"
```

**Solutions:**

#### 1. Configuration Errors
```bash
# Validate environment variables
cat .env

# Check required variables
python -c "
from backend.config.settings import settings
print(f'Server: {settings.server_host}:{settings.server_port}')
print(f'Ollama: {settings.ollama_host}:{settings.ollama_port}')
print(f'Model: {settings.ollama_model}')
"
```

#### 2. Middleware Issues
```bash
# Test middleware individually
python -c "
from backend.middleware.cors_middleware import setup_cors
from backend.middleware.logging_middleware import setup_logging_middleware
print('Middleware imports successful')
"
```

## 🤖 Ollama Integration Issues

### Problem: Ollama Connection Failed

**Symptoms:**
- `/ollama/status` returns error
- Connection timeout errors
- Model not found errors

**Diagnostic Commands:**
```bash
# Check if Ollama is running
ps aux | grep ollama

# Test Ollama directly
curl http://localhost:11434/api/tags

# Check Ollama logs
ollama logs

# Test specific model
ollama list
```

**Solutions:**

#### 1. Ollama Service Not Running
```bash
# Start Ollama service
ollama serve

# Check service status
sudo systemctl status ollama

# Enable auto-start
sudo systemctl enable ollama
```

#### 2. Model Not Available
```bash
# List available models
ollama list

# Pull required model
ollama pull llama3:latest

# Check model status
ollama show llama3:latest
```

#### 3. Connection Timeout
```bash
# Check firewall settings
sudo ufw status

# Allow Ollama port
sudo ufw allow 11434

# Test connectivity
telnet localhost 11434
```

### Problem: Model Generation Fails

**Symptoms:**
- Text generation returns errors
- Chat completion fails
- Model inference errors

**Diagnostic Commands:**
```bash
# Test model directly
ollama run llama3:latest "Hello, how are you?"

# Check model parameters
ollama show llama3:latest

# Test with different parameters
curl -X POST http://localhost:11434/api/generate \
  -H "Content-Type: application/json" \
  -d '{"model": "llama3:latest", "prompt": "Hello", "stream": false}'
```

**Solutions:**

#### 1. Model Loading Issues
```bash
# Restart Ollama service
sudo systemctl restart ollama

# Clear model cache
ollama rm llama3:latest
ollama pull llama3:latest

# Check system resources
free -h
df -h
```

#### 2. Memory Issues
```bash
# Check available memory
free -h

# Reduce model size
ollama pull llama3:latest:q4_0

# Monitor memory usage
htop
```

## ⚙️ Configuration Issues

### Problem: Environment Variables Not Loaded

**Symptoms:**
- Configuration values are defaults
- Environment-specific settings not applied
- Configuration validation fails

**Diagnostic Commands:**
```bash
# Check environment file
cat .env

# Verify variable loading
python -c "
import os
print(f'OLLAMA_HOST: {os.getenv(\"OLLAMA_HOST\", \"NOT_SET\")}')
print(f'SERVER_PORT: {os.getenv(\"SERVER_PORT\", \"NOT_SET\")}')
"

# Check Python-dotenv
python -c "import dotenv; print('dotenv available')"
```

**Solutions:**

#### 1. Missing .env File
```bash
# Create .env file
cp .env.example .env

# Edit environment variables
nano .env

# Verify file permissions
ls -la .env
```

#### 2. Python-dotenv Not Installed
```bash
# Install python-dotenv
pip install python-dotenv

# Or install all requirements
pip install -r requirements.txt
```

#### 3. Environment File Location
```bash
# Check current directory
pwd

# Ensure .env is in project root
ls -la .env

# Set absolute path if needed
export DOTENV_PATH=/absolute/path/to/.env
```

### Problem: Configuration Validation Fails

**Symptoms:**
- Health check fails on configuration
- Settings validation errors
- Invalid configuration values

**Diagnostic Commands:**
```bash
# Test configuration loading
python -c "
from backend.config.settings import settings
print('Configuration loaded successfully')
print(f'Server: {settings.server_host}:{settings.server_port}')
print(f'Ollama: {settings.ollama_host}:{settings.ollama_port}')
"
```

**Solutions:**

#### 1. Invalid Configuration Values
```bash
# Check configuration constraints
python -c "
from backend.config.settings import settings
from pydantic import ValidationError

try:
    print('Configuration valid')
except ValidationError as e:
    print(f'Configuration error: {e}')
"
```

#### 2. Missing Required Variables
```bash
# Set required variables
export OLLAMA_HOST=localhost
export OLLAMA_PORT=11434
export OLLAMA_MODEL=llama3:latest

# Restart application
python backend/main.py
```

## 📦 Import and Module Issues

### Problem: ModuleNotFoundError

**Symptoms:**
- Import errors during startup
- Module not found errors
- Path-related import issues

**Diagnostic Commands:**
```bash
# Check Python path
python -c "import sys; print('\n'.join(sys.path))"

# Check current working directory
pwd

# Test specific imports
python -c "from backend.config.settings import settings; print('Import successful')"
```

**Solutions:**

#### 1. Python Path Issues
```bash
# Add project root to Python path
export PYTHONPATH="${PYTHONPATH}:$(pwd)"

# Or modify sys.path in code
python -c "
import sys
sys.path.append('$(pwd)')
from backend.config.settings import settings
print('Import successful')
"
```

#### 2. Virtual Environment Issues
```bash
# Activate virtual environment
source .venv/bin/activate

# Verify activation
which python
pip list

# Reinstall packages if needed
pip install -r requirements.txt
```

#### 3. File Structure Issues
```bash
# Check file structure
tree backend/

# Verify __init__.py files
find backend/ -name "__init__.py"

# Check file permissions
ls -la backend/
```

## ⚡ Performance Issues

### Problem: Slow Response Times

**Symptoms:**
- API responses are slow
- High latency on requests
- Timeout errors

**Diagnostic Commands:**
```bash
# Test response times
time curl http://localhost:8000/health/

# Monitor system resources
htop
iostat 1

# Check application logs
tail -f logs/api.log | grep "Time:"
```

**Solutions:**

#### 1. System Resource Constraints
```bash
# Check CPU usage
top -p $(pgrep -f "python main.py")

# Check memory usage
free -h
ps aux | grep "python main.py"

# Check disk I/O
iostat -x 1
```

#### 2. Ollama Performance Issues
```bash
# Check Ollama performance
time ollama run llama3:latest "Test prompt"

# Monitor Ollama resources
ps aux | grep ollama

# Optimize model parameters
export OLLAMA_MAX_TOKENS=512
export OLLAMA_TEMPERATURE=0.7
```

#### 3. Database/External Service Issues
```bash
# Check external service response times
time curl http://localhost:11434/api/tags

# Monitor network latency
ping localhost

# Check connection pooling
netstat -an | grep :11434
```

### Problem: High Memory Usage

**Symptoms:**
- Application consumes excessive memory
- Out of memory errors
- System becomes unresponsive

**Diagnostic Commands:**
```bash
# Check memory usage
free -h
ps aux --sort=-%mem | head -10

# Monitor memory over time
watch -n 1 'free -h'

# Check for memory leaks
python -c "
import psutil
process = psutil.Process()
print(f'Memory usage: {process.memory_info().rss / 1024 / 1024:.2f} MB')
"
```

**Solutions:**

#### 1. Memory Leaks
```bash
# Restart application periodically
pkill -f "python main.py"
python backend/main.py

# Monitor memory usage
watch -n 5 'ps aux | grep "python main.py"'
```

#### 2. Large Model Loading
```bash
# Use smaller model variants
ollama pull llama3:latest:q4_0

# Limit concurrent requests
export MAX_CONCURRENT_REQUESTS=5

# Implement request queuing
```

## 📝 Logging Issues

### Problem: Logs Not Generated

**Symptoms:**
- No log files created
- Missing log entries
- Log directory issues

**Diagnostic Commands:**
```bash
# Check log directory
ls -la logs/

# Check log file permissions
ls -la logs/*.log

# Test logging manually
python -c "
from backend.utils.logger import system_logger
system_logger.info('Test log entry')
"
```

**Solutions:**

#### 1. Log Directory Issues
```bash
# Create log directory
mkdir -p logs

# Set proper permissions
chmod 755 logs
chown $USER:$USER logs

# Check disk space
df -h
```

#### 2. Log File Permissions
```bash
# Fix log file permissions
chmod 644 logs/*.log

# Set proper ownership
chown $USER:$USER logs/*.log

# Check file system permissions
ls -la logs/
```

#### 3. Logging Configuration
```bash
# Check logging level
export LOG_LEVEL=DEBUG

# Verify logging configuration
python -c "
from backend.utils.logger import system_logger
print(f'Logger level: {system_logger.level}')
print(f'Logger handlers: {len(system_logger.handlers)}')
"
```

### Problem: Excessive Log Output

**Symptoms:**
- Too many log entries
- Log files grow rapidly
- Performance impact from logging

**Solutions:**

#### 1. Adjust Log Levels
```bash
# Set appropriate log level
export LOG_LEVEL=INFO

# Restart application
python backend/main.py
```

#### 2. Implement Log Rotation
```bash
# Configure log rotation
sudo tee /etc/logrotate.d/chatbot-api > /dev/null << 'EOF'
/path/to/project/logs/*.log {
    daily
    missingok
    rotate 7
    compress
    delaycompress
    notifempty
    create 644 $USER $USER
}
EOF
```

## 🌐 Network and Connectivity Issues

### Problem: CORS Errors

**Symptoms:**
- Browser CORS errors
- Cross-origin request failures
- Preflight request failures

**Diagnostic Commands:**
```bash
# Check CORS configuration
python -c "
from backend.middleware.cors_middleware import setup_cors
print('CORS middleware available')
"

# Test CORS headers
curl -H "Origin: http://localhost:3000" \
     -H "Access-Control-Request-Method: GET" \
     -H "Access-Control-Request-Headers: X-Requested-With" \
     -X OPTIONS http://localhost:8000/health/
```

**Solutions:**

#### 1. CORS Configuration
```bash
# Update CORS settings
export ALLOWED_ORIGINS="http://localhost:3000,http://localhost:8080"

# Restart application
python backend/main.py
```

#### 2. Browser CORS Issues
```bash
# Test with different origins
curl -H "Origin: http://localhost:3000" http://localhost:8000/health/

# Check CORS headers in response
curl -v -H "Origin: http://localhost:3000" http://localhost:8000/health/
```

### Problem: Network Timeouts

**Symptoms:**
- Connection timeouts
- Slow network responses
- Network-related errors

**Diagnostic Commands:**
```bash
# Check network connectivity
ping localhost
telnet localhost 8000

# Test network performance
iperf -c localhost -p 8000

# Check firewall settings
sudo ufw status
```

**Solutions:**

#### 1. Firewall Configuration
```bash
# Allow application ports
sudo ufw allow 8000/tcp
sudo ufw allow 11434/tcp

# Enable firewall
sudo ufw enable

# Check status
sudo ufw status
```

#### 2. Network Configuration
```bash
# Check network interfaces
ip addr show

# Test localhost binding
netstat -tlnp | grep :8000

# Verify binding address
python -c "
from backend.config.settings import settings
print(f'Server binding to: {settings.server_host}:{settings.server_port}')
"
```

## 🛠️ Development Environment Issues

### Problem: Virtual Environment Issues

**Symptoms:**
- Wrong Python version
- Missing packages
- Path conflicts

**Diagnostic Commands:**
```bash
# Check Python version
python --version
which python

# Check virtual environment
echo $VIRTUAL_ENV

# List installed packages
pip list
```

**Solutions:**

#### 1. Virtual Environment Setup
```bash
# Create new virtual environment
python -m venv .venv

# Activate environment
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Verify installation
pip list
```

#### 2. Package Conflicts
```bash
# Check for conflicts
pip check

# Upgrade pip
pip install --upgrade pip

# Reinstall packages
pip uninstall -r requirements.txt -y
pip install -r requirements.txt
```

### Problem: IDE Configuration Issues

**Symptoms:**
- Import errors in IDE
- Wrong Python interpreter
- Code completion not working

**Solutions:**

#### 1. VS Code Configuration
```json
// .vscode/settings.json
{
    "python.defaultInterpreterPath": "./.venv/bin/python",
    "python.linting.enabled": true,
    "python.linting.pylintEnabled": true,
    "python.formatting.provider": "black"
}
```

#### 2. PyCharm Configuration
- Set project interpreter to `.venv/bin/python`
- Enable auto-import organization
- Configure code style to match project standards

## 🚀 Quick Fix Commands

### Emergency Restart
```bash
# Kill all related processes
pkill -f "python main.py"
pkill -f "ollama"

# Restart services
ollama serve &
cd backend && python main.py
```

### Configuration Reset
```bash
# Reset to default configuration
cp .env.example .env

# Restart application
python backend/main.py
```

### Complete Reset
```bash
# Stop all services
pkill -f "python main.py"
pkill -f "ollama"

# Clear logs
rm -rf logs/*

# Restart from scratch
ollama serve &
cd backend && python main.py
```

## 📞 Getting Help

### 1. Check Logs First
```bash
# Check all log files
tail -f logs/*.log

# Search for errors
grep -i error logs/*.log

# Check recent activity
tail -100 logs/api.log
```

### 2. Common Debug Commands
```bash
# System status
systemctl status ollama
ps aux | grep -E "(python|ollama)"
netstat -tlnp | grep -E "(8000|11434)"

# Application status
curl -s http://localhost:8000/health/ | jq
curl -s http://localhost:8000/ollama/status | jq
```

### 3. Contact Information
- Check project documentation
- Review GitHub issues
- Contact development team
- Check community forums

---

*This troubleshooting guide is part of the Chatbot API project documentation.*
*For deployment information, see the [Deployment Guide](./README.md).* 