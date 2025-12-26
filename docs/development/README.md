# 📋 Development Guide

This guide provides comprehensive information for developers working on the Chatbot API project, including code structure, conventions, testing procedures, and contributing guidelines.

## 📋 Table of Contents

1. [Project Structure](#project-structure)
2. [Development Environment](#development-environment)
3. [Code Conventions](#code-conventions)
4. [Testing Procedures](#testing-procedures)
5. [Development Workflow](#development-workflow)
6. [Contributing Guidelines](#contributing-guidelines)
7. [Code Review Process](#code-review-process)
8. [Troubleshooting](#troubleshooting)

## 🏗️ Project Structure

### Directory Layout
```
project_demo_aug/
├── backend/                    # Backend application
│   ├── __init__.py            # Package marker
│   ├── main.py                # FastAPI application entry point
│   ├── config/                # Configuration management
│   │   ├── __init__.py
│   │   ├── settings.py        # Environment-based settings
│   │   └── health_check.py    # Configuration validation
│   ├── middleware/            # FastAPI middleware
│   │   ├── __init__.py
│   │   ├── manager.py         # Middleware orchestration
│   │   ├── cors_middleware.py # CORS configuration
│   │   ├── logging_middleware.py # Request/response logging
│   │   └── error_handler.py   # Exception handling
│   ├── models/                # Data models and schemas
│   │   ├── __init__.py
│   │   ├── requests.py        # Request models
│   │   ├── responses.py       # Response models
│   │   └── common.py          # Shared models
│   ├── routers/               # API route definitions
│   │   ├── __init__.py
│   │   ├── health.py          # Health monitoring endpoints
│   │   ├── system.py          # System management endpoints
│   │   └── ollama.py          # Ollama integration endpoints
│   ├── services/              # Business logic layer
│   │   ├── __init__.py
│   │   ├── ollama_service.py  # Ollama API integration
│   │   └── crewai_service.py  # CrewAI agent orchestration
│   └── utils/                 # Utility functions
│       ├── __init__.py
│       ├── logger.py          # Logging configuration
│       └── log_monitor.py     # Log file management
├── docs/                      # Documentation
│   ├── README.md              # Main documentation index
│   ├── architecture/          # Architecture documentation
│   ├── api/                   # API reference
│   ├── deployment/            # Deployment guides
│   └── development/           # Development guides
├── scripts/                   # Utility scripts
│   ├── test_ollama.py        # Ollama connectivity test
│   ├── test_phase1.py        # Phase 1 comprehensive test
│   └── test_phase2.py        # Phase 2 comprehensive test
├── tasks/                     # Project management
│   ├── 01-phase-wise-task-plan.md
│   ├── 02-daily-task-tracking.md
│   ├── 03-technical-implementation-checklist.md
│   └── 04-quick-start-guide.md
├── logs/                      # Application logs
├── .env                       # Environment variables
├── .gitignore                 # Git ignore patterns
├── requirements.txt            # Python dependencies
└── README.md                  # Project overview
```

### Key Components

#### 1. **Main Application (`backend/main.py`)**
- FastAPI application initialization
- Middleware setup and configuration
- Router registration
- Application lifecycle management

#### 2. **Configuration (`backend/config/`)**
- Environment-based settings management
- Configuration validation and health checks
- Pydantic models for type safety

#### 3. **Middleware (`backend/middleware/`)**
- CORS configuration for cross-origin requests
- Request/response logging for monitoring
- Centralized error handling and formatting

#### 4. **Routers (`backend/routers/`)**
- API endpoint definitions
- Request/response validation
- Business logic orchestration

#### 5. **Services (`backend/services/`)**
- External service integration (Ollama, CrewAI)
- Business logic implementation
- Data transformation and validation

#### 6. **Utilities (`backend/utils/`)**
- Logging configuration and management
- Common utility functions
- System monitoring tools

## 🛠️ Development Environment

### Prerequisites
```bash
# Python 3.8+
python --version

# pip package manager
pip --version

# Git version control
git --version

# Virtual environment support
python -m venv --help
```

### Setup Commands
```bash
# Clone repository
git clone <repository-url>
cd project_demo_aug

# Create virtual environment
python -m venv .venv

# Activate virtual environment
source .venv/bin/activate  # macOS/Linux
# .venv\Scripts\activate   # Windows

# Install dependencies
pip install -r requirements.txt

# Install development dependencies
pip install -r requirements-dev.txt  # If available
```

### IDE Configuration

#### VS Code
```json
// .vscode/settings.json
{
    "python.defaultInterpreterPath": "./.venv/bin/python",
    "python.linting.enabled": true,
    "python.linting.pylintEnabled": true,
    "python.formatting.provider": "black",
    "python.sortImports.args": ["--profile", "black"],
    "editor.formatOnSave": true,
    "editor.codeActionsOnSave": {
        "source.organizeImports": true
    }
}
```

#### PyCharm
- Set project interpreter to `.venv/bin/python`
- Enable auto-import organization
- Configure code style to match project standards

### Environment Variables
```bash
# Copy environment template
cp .env.example .env

# Edit environment variables
nano .env

# Required variables for development
OLLAMA_HOST=localhost
OLLAMA_PORT=11434
OLLAMA_MODEL=llama3:latest
SERVER_HOST=0.0.0.0
SERVER_PORT=8000
DEBUG_MODE=true
LOG_LEVEL=DEBUG
```

## 📝 Code Conventions

### Python Style Guide
- **PEP 8**: Follow Python style guide
- **Type Hints**: Use type annotations for all functions
- **Docstrings**: Include docstrings for all public functions
- **Line Length**: Maximum 88 characters (Black formatter)

### Import Organization
```python
# Standard library imports
import os
import sys
from typing import Optional, List

# Third-party imports
import fastapi
from pydantic import BaseModel

# Local imports
from backend.config.settings import settings
from backend.utils.logger import get_logger
```

### Naming Conventions
```python
# Variables and functions: snake_case
user_name = "john_doe"
def get_user_info():
    pass

# Classes: PascalCase
class UserProfile(BaseModel):
    pass

# Constants: UPPER_SNAKE_CASE
MAX_RETRY_ATTEMPTS = 3
DEFAULT_TIMEOUT = 30

# Private functions: _leading_underscore
def _internal_helper():
    pass
```

### Function Structure
```python
async def process_user_request(
    user_id: int,
    request_data: UserRequest,
    timeout: Optional[int] = None
) -> UserResponse:
    """
    Process a user request and return the response.
    
    Args:
        user_id: Unique identifier for the user
        request_data: User's request data
        timeout: Optional timeout in seconds
        
    Returns:
        UserResponse: Processed response
        
    Raises:
        UserNotFoundError: If user doesn't exist
        ValidationError: If request data is invalid
    """
    # Input validation
    if not user_id or user_id <= 0:
        raise ValidationError("Invalid user ID")
    
    # Business logic
    user = await get_user(user_id)
    if not user:
        raise UserNotFoundError(f"User {user_id} not found")
    
    # Process request
    result = await _process_request(user, request_data, timeout)
    
    # Return response
    return UserResponse(
        user_id=user_id,
        result=result,
        timestamp=datetime.utcnow()
    )
```

### Error Handling
```python
from fastapi import HTTPException
from backend.utils.logger import error_logger

async def safe_operation():
    try:
        result = await risky_operation()
        return result
    except SpecificError as e:
        error_logger.error(f"Specific error occurred: {e}")
        raise HTTPException(
            status_code=400,
            detail="Operation failed due to specific error"
        )
    except Exception as e:
        error_logger.error(f"Unexpected error: {e}", exc_info=True)
        raise HTTPException(
            status_code=500,
            detail="Internal server error"
        )
```

## 🧪 Testing Procedures

### Testing Strategy
- **Unit Tests**: Test individual components in isolation
- **Integration Tests**: Test component interactions
- **End-to-End Tests**: Test complete user workflows
- **Performance Tests**: Test system performance under load

### Test Structure
```python
# tests/test_ollama_service.py
import pytest
from unittest.mock import Mock, patch
from backend.services.ollama_service import OllamaService

class TestOllamaService:
    """Test cases for OllamaService."""
    
    @pytest.fixture
    def ollama_service(self):
        """Create OllamaService instance for testing."""
        return OllamaService()
    
    @pytest.fixture
    def mock_response(self):
        """Mock API response."""
        return {
            "response": "Hello, how are you?",
            "model": "llama3:latest"
        }
    
    async def test_generate_text_success(self, ollama_service, mock_response):
        """Test successful text generation."""
        with patch('requests.post') as mock_post:
            mock_post.return_value.json.return_value = mock_response
            mock_post.return_value.status_code = 200
            
            result = await ollama_service.generate_text("Hello")
            
            assert result["response"] == "Hello, how are you?"
            assert result["model"] == "llama3:latest"
    
    async def test_generate_text_failure(self, ollama_service):
        """Test text generation failure."""
        with patch('requests.post') as mock_post:
            mock_post.side_effect = Exception("Connection failed")
            
            with pytest.raises(Exception):
                await ollama_service.generate_text("Hello")
```

### Running Tests
```bash
# Install testing dependencies
pip install pytest pytest-asyncio pytest-cov

# Run all tests
pytest

# Run with coverage
pytest --cov=backend --cov-report=html

# Run specific test file
pytest tests/test_ollama_service.py

# Run with verbose output
pytest -v

# Run tests in parallel
pytest -n auto
```

### Test Configuration
```ini
# pytest.ini
[tool:pytest]
testpaths = tests
python_files = test_*.py
python_classes = Test*
python_functions = test_*
addopts = 
    -v
    --tb=short
    --strict-markers
    --disable-warnings
markers =
    slow: marks tests as slow
    integration: marks tests as integration tests
    unit: marks tests as unit tests
```

### Mocking and Fixtures
```python
import pytest
from unittest.mock import Mock, patch

@pytest.fixture
def mock_ollama_client():
    """Mock Ollama client for testing."""
    with patch('backend.services.ollama_service.OllamaClient') as mock:
        client = Mock()
        mock.return_value = client
        yield client

@pytest.fixture
def sample_user_data():
    """Sample user data for testing."""
    return {
        "id": 1,
        "name": "Test User",
        "email": "test@example.com"
    }
```

## 🔄 Development Workflow

### Git Workflow
```bash
# Create feature branch
git checkout -b feature/new-endpoint

# Make changes and commit
git add .
git commit -m "feat: add new user endpoint

- Add POST /users endpoint
- Implement user creation logic
- Add input validation
- Include comprehensive tests"

# Push branch
git push origin feature/new-endpoint

# Create pull request
# Merge after code review
```

### Commit Message Convention
```
type(scope): description

[optional body]

[optional footer]
```

**Types:**
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `style`: Code style changes
- `refactor`: Code refactoring
- `test`: Test additions/changes
- `chore`: Maintenance tasks

**Examples:**
```bash
git commit -m "feat(auth): add JWT token authentication"
git commit -m "fix(ollama): resolve connection timeout issue"
git commit -m "docs(api): update endpoint documentation"
git commit -m "test(services): add comprehensive test coverage"
```

### Code Review Checklist
- [ ] Code follows project conventions
- [ ] All tests pass
- [ ] Documentation is updated
- [ ] Error handling is appropriate
- [ ] Performance considerations addressed
- [ ] Security implications considered
- [ ] Logging is adequate
- [ ] No debugging code left in

### Pre-commit Hooks
```bash
# Install pre-commit
pip install pre-commit

# Install git hooks
pre-commit install

# Run on all files
pre-commit run --all-files
```

**Configuration (.pre-commit-config.yaml):**
```yaml
repos:
  - repo: https://github.com/psf/black
    rev: 23.3.0
    hooks:
      - id: black
        language_version: python3
  - repo: https://github.com/pycqa/isort
    rev: 5.12.0
    hooks:
      - id: isort
  - repo: https://github.com/pycqa/flake8
    rev: 6.0.0
    hooks:
      - id: flake8
```

## 🤝 Contributing Guidelines

### Getting Started
1. **Fork the repository**
2. **Create a feature branch**
3. **Make your changes**
4. **Write tests**
5. **Update documentation**
6. **Submit a pull request**

### Development Standards
- **Code Quality**: Maintain high code quality standards
- **Testing**: Ensure adequate test coverage (>80%)
- **Documentation**: Keep documentation up-to-date
- **Performance**: Consider performance implications
- **Security**: Follow security best practices

### Pull Request Process
1. **Description**: Clear description of changes
2. **Testing**: Evidence that tests pass
3. **Documentation**: Updated documentation
4. **Review**: Address review comments
5. **Merge**: Merge after approval

### Code Review Guidelines
- **Be constructive**: Provide helpful feedback
- **Be specific**: Point to specific issues
- **Be respectful**: Maintain professional tone
- **Be thorough**: Review all aspects of the code

## 🔍 Code Review Process

### Review Checklist
- [ ] **Functionality**: Does the code work as intended?
- [ ] **Code Quality**: Is the code clean and maintainable?
- [ ] **Testing**: Are there adequate tests?
- [ ] **Documentation**: Is documentation updated?
- [ ] **Performance**: Are there performance implications?
- [ ] **Security**: Are there security concerns?
- [ ] **Error Handling**: Is error handling appropriate?
- [ ] **Logging**: Is logging adequate?

### Review Comments
```python
# Good comment example
# Consider adding input validation here to prevent SQL injection
user_input = request.query_params.get("user_id")

# Better comment example
# TODO: Add input validation to prevent SQL injection
# Consider using Pydantic models for validation
user_input = request.query_params.get("user_id")
```

### Review Workflow
1. **Initial Review**: First pass for major issues
2. **Detailed Review**: In-depth code analysis
3. **Testing Review**: Verify test coverage and quality
4. **Documentation Review**: Check documentation updates
5. **Final Approval**: Approve or request changes

## 🔧 Troubleshooting

### Common Development Issues

#### Import Errors
```bash
# Check Python path
python -c "import sys; print(sys.path)"

# Check virtual environment
which python
pip list

# Install missing packages
pip install -r requirements.txt
```

#### Test Failures
```bash
# Run tests with verbose output
pytest -v

# Run specific test
pytest tests/test_specific.py::test_function -v

# Check test coverage
pytest --cov=backend --cov-report=term-missing
```

#### Server Issues
```bash
# Check if server is running
lsof -i :8000

# Check logs
tail -f logs/*.log

# Restart server
pkill -f "python main.py"
python backend/main.py
```

#### Ollama Issues
```bash
# Check Ollama service
ps aux | grep ollama

# Test Ollama directly
curl http://localhost:11434/api/tags

# Restart Ollama
ollama serve
```

### Debug Mode
```bash
# Enable debug logging
export LOG_LEVEL=DEBUG
export DEBUG_MODE=true

# Start with verbose output
python -v backend/main.py

# Use Python debugger
import pdb; pdb.set_trace()
```

### Performance Profiling
```bash
# Install profiling tools
pip install cProfile-Viewer memory-profiler

# Profile specific function
python -m cProfile -o profile.stats backend/main.py

# Analyze profile
python -c "
import pstats
p = pstats.Stats('profile.stats')
p.sort_stats('cumulative').print_stats(10)
"
```

## 📚 Additional Resources

### Documentation
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Pydantic Documentation](https://pydantic-docs.helpmanual.io/)
- [Python Testing with pytest](https://pytest.org/)

### Tools
- **Code Quality**: Black, isort, flake8, mypy
- **Testing**: pytest, pytest-asyncio, pytest-cov
- **Linting**: pylint, ruff
- **Formatting**: Black, isort
- **Type Checking**: mypy

### Best Practices
- **SOLID Principles**: Follow software design principles
- **DRY**: Don't Repeat Yourself
- **KISS**: Keep It Simple, Stupid
- **YAGNI**: You Aren't Gonna Need It

---

*This development guide is part of the Chatbot API project documentation.*
*For deployment information, see the [Deployment Guide](../deployment/README.md).* 