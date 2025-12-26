# Chatbot with Web UI & CrewAI Integration

A web-based chatbot interface connected to a CrewAI-powered agent using a local Ollama model, with comprehensive logging capabilities.

## 🚀 Features

- **Web-based Chat Interface**: Modern, responsive UI for user interactions
- **CrewAI Integration**: Intelligent agent orchestration for complex tasks
- **Ollama LLM Support**: Local language model integration
- **Comprehensive Logging**: Detailed logging system with file rotation
- **FastAPI Backend**: High-performance Python web framework
- **RESTful API**: Clean, documented API endpoints

## 🏗️ Architecture

```
User → Web UI → FastAPI Backend → CrewAI Agent → Ollama LLM
                ↓
            Logging System
```

## 📋 Prerequisites

- Python 3.8+
- Ollama instance running at `192.168.1.7:11434`
- Network access to Ollama instance

## 🛠️ Installation

### 1. Clone the Repository
```bash
git clone <repository-url>
cd project_demo_aug
```

### 2. Set Up Virtual Environment
```bash
python3 -m venv venv
source venv/bin/activate  # On macOS/Linux
# or
venv\Scripts\activate     # On Windows
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Environment
Copy `.env.example` to `.env` and update the configuration:
```bash
cp .env.example .env
# Edit .env with your Ollama configuration
```

## 🚀 Quick Start

### 1. Test Ollama Connection
```bash
python scripts/test_ollama.py
```

### 2. Start the Backend Server
```bash
cd backend
python main.py
```

### 3. Access the API
- API Documentation: http://localhost:8000/docs
- Health Check: http://localhost:8000/health
- API Info: http://localhost:8000/info

## 📁 Project Structure

```
project_demo_aug/
├── backend/                 # Python backend code
│   ├── config/             # Configuration management
│   ├── models/             # Data models
│   ├── services/           # Business logic services
│   ├── utils/              # Utility functions
│   ├── routers/            # API route handlers
│   └── main.py             # Main application
├── frontend/               # Web UI files
│   ├── css/                # Stylesheets
│   ├── js/                 # JavaScript files
│   └── index.html          # Main HTML file
├── logs/                   # Log files
├── docs/                   # Documentation
├── tests/                  # Test files
├── config/                 # Configuration files
├── scripts/                # Utility scripts
├── requirements.txt        # Python dependencies
├── .env                    # Environment variables
└── README.md              # This file
```

## ⚙️ Configuration

### Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `OLLAMA_HOST` | Ollama server host | `192.168.1.7` |
| `OLLAMA_PORT` | Ollama server port | `11434` |
| `OLLAMA_MODEL` | Default model | `llama2` |
| `OLLAMA_TEMPERATURE` | Model temperature | `0.7` |
| `OLLAMA_MAX_TOKENS` | Max tokens | `2048` |
| `SERVER_HOST` | Server host | `0.0.0.0` |
| `SERVER_PORT` | Server port | `8000` |
| `DEBUG_MODE` | Debug mode | `true` |
| `LOG_LEVEL` | Log level | `INFO` |

## 🔧 Development

### Running Tests
```bash
# Test Ollama connection
python scripts/test_ollama.py

# Test configuration
python backend/config/settings.py

# Test logging
python backend/utils/logger.py
```

### Code Style
- Follow PEP 8 guidelines
- Use type hints
- Document all functions and classes

## 📊 Logging

The application uses a comprehensive logging system with separate log files:

- `chat.log` - User queries and agent responses
- `system.log` - System operations and API calls
- `error.log` - Errors and exceptions
- `api.log` - API endpoint access
- `ollama.log` - Ollama API interactions

Logs are automatically rotated when they reach 10MB and keep 5 backup files.

## 🚧 Development Status

- [x] Phase 1: Project Setup & Environment Configuration
- [ ] Phase 2: Backend Foundation
- [ ] Phase 3: CrewAI Agent Development
- [ ] Phase 4: API Endpoints & Backend Logic
- [ ] Phase 5: Frontend Web UI Development
- [ ] Phase 6: Integration & Testing
- [ ] Phase 7: Documentation & Deployment

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Support

If you encounter issues:

1. Check the troubleshooting section in the documentation
2. Review the logs in the `logs/` directory
3. Ensure Ollama is running and accessible
4. Verify environment variable configuration

## 🔗 Links

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [CrewAI Documentation](https://docs.crewai.com/)
- [Ollama API Reference](https://github.com/ollama/ollama/blob/main/docs/api.md) 