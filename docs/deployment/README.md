# 🚀 Deployment Guide

This guide provides comprehensive instructions for deploying the Chatbot API in various environments, from development to production.

## 📋 Table of Contents

1. [Prerequisites](#prerequisites)
2. [Development Environment Setup](#development-environment-setup)
3. [Production Deployment](#production-deployment)
4. [Configuration Management](#configuration-management)
5. [Service Management](#service-management)
6. [Monitoring and Logging](#monitoring-and-logging)
7. [Troubleshooting](#troubleshooting)
8. [Security Considerations](#security-considerations)

## 🔧 Prerequisites

### System Requirements
- **Operating System**: macOS 10.15+, Ubuntu 18.04+, or Windows 10+
- **Python**: 3.8 or higher
- **Memory**: Minimum 4GB RAM (8GB+ recommended)
- **Storage**: 10GB+ free space for models and logs
- **Network**: Internet access for package installation

### Software Dependencies
- **Python 3.8+**: Core runtime environment
- **pip**: Python package manager
- **git**: Version control system
- **Ollama**: Local LLM inference engine

## 🛠️ Development Environment Setup

### 1. Clone the Repository
```bash
git clone <repository-url>
cd project_demo_aug
```

### 2. Create Virtual Environment
```bash
# Create virtual environment
python -m venv .venv

# Activate virtual environment
# On macOS/Linux:
source .venv/bin/activate
# On Windows:
.venv\Scripts\activate
```

### 3. Install Dependencies
```bash
# Upgrade pip
pip install --upgrade pip

# Install project dependencies
pip install -r requirements.txt
```

### 4. Install Ollama
```bash
# macOS
brew install ollama

# Linux
curl -fsSL https://ollama.ai/install.sh | sh

# Windows
# Download from https://ollama.ai/download
```

### 5. Start Ollama Service
```bash
# Start Ollama service
ollama serve

# In another terminal, pull a model
ollama pull llama3:latest
```

### 6. Configure Environment
```bash
# Copy environment template
cp .env.example .env

# Edit environment variables
nano .env
```

**Required Environment Variables:**
```bash
# Ollama Configuration
OLLAMA_HOST=localhost
OLLAMA_PORT=11434
OLLAMA_MODEL=llama3:latest
OLLAMA_TEMPERATURE=0.7
OLLAMA_MAX_TOKENS=2048

# Server Configuration
SERVER_HOST=0.0.0.0
SERVER_PORT=8000
DEBUG_MODE=true

# Logging Configuration
LOG_LEVEL=INFO
LOG_FILE_PATH=./logs
LOG_MAX_SIZE=10MB
LOG_BACKUP_COUNT=5
```

### 7. Start Development Server
```bash
# Navigate to backend directory
cd backend

# Start FastAPI server
python main.py
```

**Expected Output:**
```
2025-08-29 06:24:03 - system - INFO - Setting up middleware...
2025-08-29 06:24:03 - system - INFO - ✅ CORS middleware configured
2025-08-29 06:24:03 - system - INFO - ✅ Logging middleware configured
2025-08-29 06:24:03 - system - INFO - ✅ Error handlers configured
2025-08-29 06:24:03 - system - INFO - All middleware setup complete
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
```

### 8. Verify Installation
```bash
# Test health endpoint
curl http://localhost:8000/health/

# Test Ollama integration
curl http://localhost:8000/ollama/status

# Open interactive docs
open http://localhost:8000/docs
```

## 🚀 Production Deployment

### 1. Production Environment Setup

#### Ubuntu/Debian Server
```bash
# Update system
sudo apt update && sudo apt upgrade -y

# Install Python and dependencies
sudo apt install python3 python3-pip python3-venv nginx supervisor -y

# Install Ollama
curl -fsSL https://ollama.ai/install.sh | sh
```

#### Docker Deployment
```bash
# Create Dockerfile
cat > Dockerfile << 'EOF'
FROM python:3.11-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Install Ollama
RUN curl -fsSL https://ollama.ai/install.sh | sh

# Copy application
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

# Expose ports
EXPOSE 8000 11434

# Start services
CMD ["sh", "-c", "ollama serve & python backend/main.py"]
EOF

# Build and run
docker build -t chatbot-api .
docker run -p 8000:8000 -p 11434:11434 chatbot-api
```

### 2. Production Configuration

#### Environment Variables
```bash
# Production environment
DEBUG_MODE=false
LOG_LEVEL=WARNING
SERVER_HOST=0.0.0.0
SERVER_PORT=8000

# Security
ALLOWED_ORIGINS=https://yourdomain.com
API_KEY_REQUIRED=true
```

#### Nginx Configuration
```nginx
server {
    listen 80;
    server_name yourdomain.com;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

#### Supervisor Configuration
```ini
[program:chatbot-api]
command=/path/to/venv/bin/python /path/to/project/backend/main.py
directory=/path/to/project
user=www-data
autostart=true
autorestart=true
stderr_logfile=/var/log/chatbot-api.err.log
stdout_logfile=/var/log/chatbot-api.out.log
environment=PYTHONPATH="/path/to/project"
```

### 3. SSL/TLS Configuration

#### Let's Encrypt Setup
```bash
# Install Certbot
sudo apt install certbot python3-certbot-nginx -y

# Obtain SSL certificate
sudo certbot --nginx -d yourdomain.com

# Auto-renewal
sudo crontab -e
# Add: 0 12 * * * /usr/bin/certbot renew --quiet
```

## ⚙️ Configuration Management

### 1. Environment-Specific Configs

#### Development
```bash
# .env.development
DEBUG_MODE=true
LOG_LEVEL=DEBUG
OLLAMA_MODEL=llama3:latest
```

#### Staging
```bash
# .env.staging
DEBUG_MODE=false
LOG_LEVEL=INFO
OLLAMA_MODEL=llama3.1:latest
```

#### Production
```bash
# .env.production
DEBUG_MODE=false
LOG_LEVEL=WARNING
OLLAMA_MODEL=llama3.1:latest
```

### 2. Configuration Validation
```bash
# Test configuration
python -c "
from backend.config.settings import settings
print(f'Configuration loaded: {settings.server_host}:{settings.server_port}')
print(f'Ollama: {settings.ollama_host}:{settings.ollama_port}')
print(f'Model: {settings.ollama_model}')
"
```

## 🎛️ Service Management

### 1. Systemd Service (Linux)
```bash
# Create service file
sudo tee /etc/systemd/system/chatbot-api.service > /dev/null << 'EOF'
[Unit]
Description=Chatbot API
After=network.target

[Service]
Type=simple
User=www-data
WorkingDirectory=/path/to/project
Environment=PATH=/path/to/venv/bin
ExecStart=/path/to/venv/bin/python backend/main.py
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
EOF

# Enable and start service
sudo systemctl enable chatbot-api
sudo systemctl start chatbot-api
sudo systemctl status chatbot-api
```

### 2. Process Management
```bash
# Check running processes
ps aux | grep "python main.py"
ps aux | grep ollama

# Check ports
netstat -tlnp | grep :8000
netstat -tlnp | grep :11434

# Check logs
tail -f logs/*.log
```

## 📊 Monitoring and Logging

### 1. Health Monitoring
```bash
# Health check script
cat > health_check.sh << 'EOF'
#!/bin/bash
HEALTH_URL="http://localhost:8000/health/"
OLLAMA_URL="http://localhost:8000/ollama/status"

echo "Checking Chatbot API health..."
curl -s $HEALTH_URL | jq '.status'

echo "Checking Ollama integration..."
curl -s $OLLAMA_URL | jq '.data.ollama_status.connected'
EOF

chmod +x health_check.sh
./health_check.sh
```

### 2. Log Management
```bash
# Log rotation configuration
sudo tee /etc/logrotate.d/chatbot-api > /dev/null << 'EOF'
/path/to/project/logs/*.log {
    daily
    missingok
    rotate 7
    compress
    delaycompress
    notifempty
    create 644 www-data www-data
    postrotate
        systemctl reload chatbot-api
    endscript
}
EOF
```

### 3. Performance Monitoring
```bash
# Monitor system resources
htop
iotop
nethogs

# Monitor application performance
curl -w "@curl-format.txt" -o /dev/null -s "http://localhost:8000/health/"
```

## 🔧 Troubleshooting

### 1. Common Issues

#### Server Won't Start
```bash
# Check Python version
python --version

# Check dependencies
pip list | grep fastapi

# Check port availability
lsof -i :8000

# Check logs
tail -f logs/error.log
```

#### Ollama Connection Issues
```bash
# Check Ollama service
ps aux | grep ollama

# Test Ollama directly
curl http://localhost:11434/api/tags

# Check firewall
sudo ufw status

# Restart Ollama
sudo systemctl restart ollama
```

#### Import Errors
```bash
# Check Python path
python -c "import sys; print(sys.path)"

# Install missing packages
pip install -r requirements.txt

# Check virtual environment
which python
pip list
```

### 2. Debug Mode
```bash
# Enable debug logging
export LOG_LEVEL=DEBUG
export DEBUG_MODE=true

# Start with verbose output
python -v backend/main.py
```

### 3. Log Analysis
```bash
# Search for errors
grep -i error logs/*.log

# Search for specific patterns
grep "Ollama" logs/*.log

# Monitor real-time logs
tail -f logs/api.log | grep -E "(ERROR|WARNING)"
```

## 🔒 Security Considerations

### 1. Network Security
```bash
# Configure firewall
sudo ufw allow 8000/tcp
sudo ufw allow 11434/tcp
sudo ufw enable

# Restrict access to localhost only (development)
export SERVER_HOST=127.0.0.1
```

### 2. API Security
```bash
# Enable API key authentication
export API_KEY_REQUIRED=true
export API_KEYS="key1,key2,key3"

# Rate limiting (future implementation)
export RATE_LIMIT_REQUESTS=100
export RATE_LIMIT_WINDOW=3600
```

### 3. Data Security
```bash
# Secure log files
chmod 600 logs/*.log
chown www-data:www-data logs/

# Secure configuration files
chmod 600 .env
chown www-data:www-data .env
```

## 📈 Performance Optimization

### 1. Ollama Optimization
```bash
# Model optimization
ollama pull llama3:latest
ollama run llama3:latest "Optimize this model for speed"

# Memory management
export OLLAMA_HOST=localhost
export OLLAMA_MODEL=llama3:latest
```

### 2. Application Optimization
```bash
# Enable async processing
export ASYNC_PROCESSING=true

# Connection pooling
export CONNECTION_POOL_SIZE=10

# Caching (future)
export REDIS_URL=redis://localhost:6379
```

## 🚀 Deployment Checklist

### Pre-Deployment
- [ ] All tests passing
- [ ] Environment variables configured
- [ ] Dependencies installed
- [ ] Ollama service running
- [ ] Ports available
- [ ] Log directories created

### Deployment
- [ ] Application starts successfully
- [ ] Health endpoints responding
- [ ] Ollama integration working
- [ ] Logging functioning
- [ ] Error handling working
- [ ] Performance acceptable

### Post-Deployment
- [ ] Monitoring configured
- [ ] Alerts set up
- [ ] Backup strategy implemented
- [ ] Documentation updated
- [ ] Team notified

## 📞 Support and Resources

### Documentation
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Ollama Documentation](https://ollama.ai/docs)
- [Project README](../README.md)

### Community
- [FastAPI Community](https://github.com/tiangolo/fastapi/discussions)
- [Ollama Community](https://github.com/ollama/ollama/discussions)

### Monitoring Tools
- [Prometheus](https://prometheus.io/)
- [Grafana](https://grafana.com/)
- [ELK Stack](https://www.elastic.co/what-is/elk-stack)

---

*This deployment guide is part of the Chatbot API project documentation.*
*For API details, see the [API Reference](../api/README.md).* 