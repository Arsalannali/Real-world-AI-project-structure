#!/usr/bin/env python3
"""
Phase 1 Test Script
Tests all components implemented in Phase 1
"""

import sys
import os
import subprocess
import time
from pathlib import Path

# Add backend to Python path
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

def print_header(title):
    """Print a formatted header"""
    print("\n" + "=" * 60)
    print(f"🧪 {title}")
    print("=" * 60)

def print_result(test_name, success, details=""):
    """Print test result"""
    status = "✅ PASS" if success else "❌ FAIL"
    print(f"{status} {test_name}")
    if details:
        print(f"   📝 {details}")

def test_project_structure():
    """Test if all required directories and files exist"""
    print_header("Testing Project Structure")
    
    required_dirs = [
        'backend',
        'frontend',
        'logs',
        'docs',
        'tests',
        'config',
        'scripts'
    ]
    
    required_backend_dirs = [
        'backend/models',
        'backend/services',
        'backend/utils',
        'backend/config',
        'backend/routers'
    ]
    
    required_files = [
        'requirements.txt',
        '.env',
        '.gitignore',
        'README.md',
        'backend/main.py',
        'backend/config/settings.py',
        'backend/utils/logger.py',
        'scripts/test_ollama.py'
    ]
    
    all_tests_passed = True
    
    # Test directories
    for dir_path in required_dirs + required_backend_dirs:
        if os.path.exists(dir_path):
            print_result(f"Directory: {dir_path}", True)
        else:
            print_result(f"Directory: {dir_path}", False)
            all_tests_passed = False
    
    # Test files
    for file_path in required_files:
        if os.path.exists(file_path):
            print_result(f"File: {file_path}", True)
        else:
            print_result(f"File: {file_path}", False)
            all_tests_passed = False
    
    return all_tests_passed

def test_virtual_environment():
    """Test if virtual environment is properly set up"""
    print_header("Testing Virtual Environment")
    
    # Check if we're in a virtual environment
    in_venv = hasattr(sys, 'real_prefix') or (hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix)
    
    if in_venv:
        print_result("Virtual Environment Active", True, f"Python: {sys.executable}")
    else:
        print_result("Virtual Environment Active", False, "Not in virtual environment")
        return False
    
    # Check if required packages are installed
    required_packages = ['fastapi', 'uvicorn', 'requests', 'pydantic']
    
    all_packages_installed = True
    for package in required_packages:
        try:
            __import__(package)
            print_result(f"Package: {package}", True)
        except ImportError:
            print_result(f"Package: {package}", False)
            all_packages_installed = False
    
    # Check python-dotenv separately
    try:
        import dotenv
        print_result("Package: python-dotenv", True)
    except ImportError:
        print_result("Package: python-dotenv", False)
        all_packages_installed = False
    
    return all_packages_installed

def test_environment_variables():
    """Test if environment variables are properly loaded"""
    print_header("Testing Environment Variables")
    
    try:
        from backend.config.settings import settings, validate_settings
        
        # Test settings validation
        if validate_settings():
            print_result("Settings Validation", True)
        else:
            print_result("Settings Validation", False)
            return False
        
        # Test specific environment variables
        print_result("OLLAMA_HOST", True, f"Value: {settings.ollama_host}")
        print_result("OLLAMA_PORT", True, f"Value: {settings.ollama_port}")
        print_result("OLLAMA_MODEL", True, f"Value: {settings.ollama_model}")
        print_result("SERVER_PORT", True, f"Value: {settings.server_port}")
        print_result("DEBUG_MODE", True, f"Value: {settings.debug_mode}")
        
        return True
        
    except Exception as e:
        print_result("Environment Variables", False, f"Error: {e}")
        return False

def test_logging_system():
    """Test if logging system is working"""
    print_header("Testing Logging System")
    
    try:
        from backend.utils.logger import test_logging, log_startup, log_shutdown
        
        # Test logging functionality
        if test_logging():
            print_result("Logging System", True)
        else:
            print_result("Logging System", False)
            return False
        
        # Test startup/shutdown logging
        log_startup()
        log_shutdown()
        print_result("Startup/Shutdown Logging", True)
        
        # Check if log files were created
        log_files = ['chat.log', 'system.log', 'error.log', 'api.log', 'ollama.log']
        all_logs_created = True
        
        for log_file in log_files:
            log_path = f"logs/{log_file}"
            if os.path.exists(log_path):
                print_result(f"Log File: {log_file}", True)
            else:
                print_result(f"Log File: {log_file}", False)
                all_logs_created = False
        
        return all_logs_created
        
    except Exception as e:
        print_result("Logging System", False, f"Error: {e}")
        return False

def test_fastapi_app():
    """Test if FastAPI application can be imported and configured"""
    print_header("Testing FastAPI Application")
    
    try:
        from backend.main import app
        
        # Check if app is properly configured
        if hasattr(app, 'title') and app.title == "Chatbot API":
            print_result("FastAPI App Title", True)
        else:
            print_result("FastAPI App Title", False)
            return False
        
        if hasattr(app, 'version') and app.version == "1.0.0":
            print_result("FastAPI App Version", True)
        else:
            print_result("FastAPI App Version", False)
            return False
        
        # Check if CORS middleware is configured
        cors_configured = any(
            middleware.cls.__name__ == 'CORSMiddleware' 
            for middleware in app.user_middleware
        )
        
        if cors_configured:
            print_result("CORS Middleware", True)
        else:
            print_result("CORS Middleware", False)
            return False
        
        return True
        
    except Exception as e:
        print_result("FastAPI Application", False, f"Error: {e}")
        return False

def test_ollama_connection():
    """Test Ollama connection"""
    print_header("Testing Ollama Connection")
    
    try:
        # Run the Ollama test script
        result = subprocess.run(
            [sys.executable, 'scripts/test_ollama.py'],
            capture_output=True,
            text=True,
            timeout=60
        )
        
        if result.returncode == 0:
            print_result("Ollama Connection", True)
            print("📄 Test Output:")
            for line in result.stdout.split('\n'):
                if line.strip():
                    print(f"   {line}")
        else:
            print_result("Ollama Connection", False, f"Exit code: {result.returncode}")
            if result.stderr:
                print(f"   Error: {result.stderr}")
            return False
        
        return True
        
    except subprocess.TimeoutExpired:
        print_result("Ollama Connection", False, "Test timed out")
        return False
    except Exception as e:
        print_result("Ollama Connection", False, f"Error: {e}")
        return False

def main():
    """Main test function"""
    print("🚀 Phase 1 Testing Suite")
    print("Testing all components implemented in Phase 1")
    
    tests = [
        ("Project Structure", test_project_structure),
        ("Virtual Environment", test_virtual_environment),
        ("Environment Variables", test_environment_variables),
        ("Logging System", test_logging_system),
        ("FastAPI Application", test_fastapi_app),
        ("Ollama Connection", test_ollama_connection)
    ]
    
    results = []
    
    for test_name, test_func in tests:
        try:
            success = test_func()
            results.append((test_name, success))
        except Exception as e:
            print(f"❌ {test_name} test failed with exception: {e}")
            results.append((test_name, False))
    
    # Summary
    print_header("Test Summary")
    
    passed = sum(1 for _, success in results if success)
    total = len(results)
    
    for test_name, success in results:
        status = "✅ PASS" if success else "❌ FAIL"
        print(f"{status} {test_name}")
    
    print(f"\n📊 Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n🎉 All Phase 1 tests passed! Ready to proceed to Phase 2.")
        return True
    else:
        print(f"\n⚠️  {total - passed} test(s) failed. Please fix issues before proceeding.")
        return False

if __name__ == "__main__":
    success = main()
    exit(0 if success else 1) 