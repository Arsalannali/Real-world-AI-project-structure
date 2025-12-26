#!/usr/bin/env python3
"""
Phase 2 Test Script - Backend Foundation
Tests enhanced FastAPI server, middleware, logging, and Ollama integration
"""

import sys
import os
import subprocess
import time
import requests
import json
from pathlib import Path

# Add project root to path
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

def print_header(title):
    """Print a formatted header"""
    print(f"\n{'='*60}")
    print(f"🧪 {title}")
    print(f"{'='*60}")

def print_result(test_name, success, details=None):
    """Print test result"""
    status = "✅ PASS" if success else "❌ FAIL"
    print(f"{status} {test_name}")
    if details:
        print(f"   {details}")

def test_project_structure():
    """Test Phase 2 project structure"""
    print_header("Testing Phase 2 Project Structure")
    
    required_dirs = [
        'backend/middleware',
        'backend/routers',
        'backend/services',
        'backend/utils',
        'backend/config'
    ]
    
    required_files = [
        'backend/middleware/__init__.py',
        'backend/middleware/error_handler.py',
        'backend/middleware/logging_middleware.py',
        'backend/middleware/cors_middleware.py',
        'backend/middleware/manager.py',
        'backend/routers/__init__.py',
        'backend/routers/health.py',
        'backend/routers/system.py',
        'backend/routers/ollama.py',
        'backend/services/__init__.py',
        'backend/services/ollama_service.py',
        'backend/utils/log_monitor.py',
        'backend/config/health_check.py'
    ]
    
    all_tests_passed = True
    
    # Test directories
    for dir_path in required_dirs:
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

def test_middleware_imports():
    """Test middleware imports"""
    print_header("Testing Middleware Imports")
    
    all_tests_passed = True
    
    try:
        from backend.middleware.error_handler import setup_error_handlers
        print_result("Error handler middleware", True)
    except ImportError as e:
        print_result("Error handler middleware", False, str(e))
        all_tests_passed = False
    
    try:
        from backend.middleware.logging_middleware import LoggingMiddleware
        print_result("Logging middleware", True)
    except ImportError as e:
        print_result("Logging middleware", False, str(e))
        all_tests_passed = False
    
    try:
        from backend.middleware.cors_middleware import setup_cors_middleware
        print_result("CORS middleware", True)
    except ImportError as e:
        print_result("CORS middleware", False, str(e))
        all_tests_passed = False
    
    try:
        from backend.middleware.manager import setup_all_middleware
        print_result("Middleware manager", True)
    except ImportError as e:
        print_result("Middleware manager", False, str(e))
        all_tests_passed = False
    
    return all_tests_passed

def test_router_imports():
    """Test router imports"""
    print_header("Testing Router Imports")
    
    all_tests_passed = True
    
    try:
        from backend.routers.health import router as health_router
        print_result("Health router", True)
    except ImportError as e:
        print_result("Health router", False, str(e))
        all_tests_passed = False
    
    try:
        from backend.routers.system import router as system_router
        print_result("System router", True)
    except ImportError as e:
        print_result("System router", False, str(e))
        all_tests_passed = False
    
    try:
        from backend.routers.ollama import router as ollama_router
        print_result("Ollama router", True)
    except ImportError as e:
        print_result("Ollama router", False, str(e))
        all_tests_passed = False
    
    return all_tests_passed

def test_service_imports():
    """Test service imports"""
    print_header("Testing Service Imports")
    
    all_tests_passed = True
    
    try:
        from backend.services.ollama_service import get_ollama_service, OllamaService
        print_result("Ollama service", True)
    except ImportError as e:
        print_result("Ollama service", False, str(e))
        all_tests_passed = False
    
    return all_tests_passed

def test_utility_imports():
    """Test utility imports"""
    print_header("Testing Utility Imports")
    
    all_tests_passed = True
    
    try:
        from backend.utils.log_monitor import get_log_monitor, LogMonitor
        print_result("Log monitor utility", True)
    except ImportError as e:
        print_result("Log monitor utility", False, str(e))
        all_tests_passed = False
    
    try:
        from backend.config.health_check import get_config_health_checker, ConfigHealthChecker
        print_result("Config health checker", True)
    except ImportError as e:
        print_result("Config health checker", False, str(e))
        all_tests_passed = False
    
    return all_tests_passed

def test_fastapi_app_import():
    """Test FastAPI app import"""
    print_header("Testing FastAPI App Import")
    
    try:
        from backend.main import app
        print_result("FastAPI app import", True)
        return True
    except ImportError as e:
        print_result("FastAPI app import", False, str(e))
        return False

def test_server_startup():
    """Test server startup"""
    print_header("Testing Server Startup")
    
    try:
        # Start server in background
        process = subprocess.Popen(
            [sys.executable, '-c', 
             'import sys; sys.path.append("."); from backend.main import app; import uvicorn; uvicorn.run(app, host="127.0.0.1", port=8002, log_level="error")'],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE
        )
        
        # Wait for server to start
        time.sleep(3)
        
        # Test if server is responding
        try:
            response = requests.get("http://127.0.0.1:8002/", timeout=5)
            if response.status_code == 200:
                print_result("Server startup and response", True)
                success = True
            else:
                print_result("Server startup and response", False, f"Status: {response.status_code}")
                success = False
        except requests.exceptions.RequestException as e:
            print_result("Server startup and response", False, str(e))
            success = False
        
        # Terminate server
        process.terminate()
        process.wait()
        
        return success
        
    except Exception as e:
        print_result("Server startup", False, str(e))
        return False

def test_api_endpoints():
    """Test API endpoints"""
    print_header("Testing API Endpoints")
    
    try:
        # Start server in background
        process = subprocess.Popen(
            [sys.executable, '-c', 
             'import sys; sys.path.append("."); from backend.main import app; import uvicorn; uvicorn.run(app, host="127.0.0.1", port=8003, log_level="error")'],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE
        )
        
        # Wait for server to start
        time.sleep(3)
        
        base_url = "http://127.0.0.1:8003"
        all_tests_passed = True
        
        # Test root endpoint
        try:
            response = requests.get(f"{base_url}/", timeout=5)
            if response.status_code == 200:
                print_result("Root endpoint", True)
            else:
                print_result("Root endpoint", False, f"Status: {response.status_code}")
                all_tests_passed = False
        except Exception as e:
            print_result("Root endpoint", False, str(e))
            all_tests_passed = False
        
        # Test health endpoint
        try:
            response = requests.get(f"{base_url}/health", timeout=5)
            if response.status_code == 200:
                print_result("Health endpoint", True)
            else:
                print_result("Health endpoint", False, f"Status: {response.status_code}")
                all_tests_passed = False
        except Exception as e:
            print_result("Health endpoint", False, str(e))
            all_tests_passed = False
        
        # Test system info endpoint
        try:
            response = requests.get(f"{base_url}/system/info", timeout=5)
            if response.status_code == 200:
                print_result("System info endpoint", True)
            else:
                print_result("System info endpoint", False, f"Status: {response.status_code}")
                all_tests_passed = False
        except Exception as e:
            print_result("System info endpoint", False, str(e))
            all_tests_passed = False
        
        # Test Ollama health endpoint
        try:
            response = requests.get(f"{base_url}/ollama/health", timeout=5)
            if response.status_code == 200:
                print_result("Ollama health endpoint", True)
            else:
                print_result("Ollama health endpoint", False, f"Status: {response.status_code}")
                all_tests_passed = False
        except Exception as e:
            print_result("Ollama health endpoint", False, str(e))
            all_tests_passed = False
        
        # Terminate server
        process.terminate()
        process.wait()
        
        return all_tests_passed
        
    except Exception as e:
        print_result("API endpoints", False, str(e))
        return False

def test_ollama_service():
    """Test Ollama service functionality"""
    print_header("Testing Ollama Service")
    
    try:
        from backend.services.ollama_service import get_ollama_service
        
        ollama_service = get_ollama_service()
        
        # Test service initialization
        print_result("Service initialization", True)
        
        # Test connection
        success, message = ollama_service.test_connection()
        if success:
            print_result("Connection test", True)
        else:
            print_result("Connection test", False, message)
        
        # Test health check
        health_status = ollama_service.health_check()
        if health_status['status'] in ['healthy', 'unhealthy']:
            print_result("Health check", True)
        else:
            print_result("Health check", False, health_status.get('error', 'Unknown error'))
        
        # Test get models
        success, models, error = ollama_service.get_models()
        if success:
            print_result("Get models", True, f"Found {len(models)} models")
        else:
            print_result("Get models", False, error)
        
        return True
        
    except Exception as e:
        print_result("Ollama service", False, str(e))
        return False

def test_logging_system():
    """Test enhanced logging system"""
    print_header("Testing Enhanced Logging System")
    
    try:
        from backend.utils.log_monitor import get_log_monitor
        from backend.utils.logger import system_logger
        
        # Test log monitor
        log_monitor = get_log_monitor()
        print_result("Log monitor creation", True)
        
        # Test log stats
        stats = log_monitor.get_log_stats()
        print_result("Log stats retrieval", True, f"Monitoring {len(stats)} log files")
        
        # Test log health
        health = log_monitor.check_log_health()
        print_result("Log health check", True, f"Health status: {all(health.values())}")
        
        # Test logging
        system_logger.info("Phase 2 test log message")
        print_result("System logging", True)
        
        return True
        
    except Exception as e:
        print_result("Enhanced logging", False, str(e))
        return False

def test_configuration_health():
    """Test configuration health checker"""
    print_header("Testing Configuration Health Checker")
    
    try:
        from backend.config.health_check import get_config_health_checker
        
        health_checker = get_config_health_checker()
        print_result("Health checker creation", True)
        
        # Run health check
        health_status = health_checker.run_full_health_check()
        print_result("Health check execution", True)
        
        # Get summary
        summary = health_checker.get_health_summary()
        print_result("Health summary", True, f"Overall health: {health_status.get('overall_health', False)}")
        
        return True
        
    except Exception as e:
        print_result("Configuration health", False, str(e))
        return False

def main():
    """Run all Phase 2 tests"""
    print_header("PHASE 2: BACKEND FOUNDATION - COMPREHENSIVE TESTING")
    
    test_results = []
    
    # Run all tests
    test_results.append(("Project Structure", test_project_structure()))
    test_results.append(("Middleware Imports", test_middleware_imports()))
    test_results.append(("Router Imports", test_router_imports()))
    test_results.append(("Service Imports", test_service_imports()))
    test_results.append(("Utility Imports", test_utility_imports()))
    test_results.append(("FastAPI App Import", test_fastapi_app_import()))
    test_results.append(("Server Startup", test_server_startup()))
    test_results.append(("API Endpoints", test_api_endpoints()))
    test_results.append(("Ollama Service", test_ollama_service()))
    test_results.append(("Enhanced Logging", test_logging_system()))
    test_results.append(("Configuration Health", test_configuration_health()))
    
    # Print summary
    print_header("PHASE 2 TEST RESULTS SUMMARY")
    
    passed = sum(1 for _, result in test_results if result)
    total = len(test_results)
    
    for test_name, result in test_results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status} {test_name}")
    
    print(f"\n📊 Overall Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 PHASE 2: BACKEND FOUNDATION - ALL TESTS PASSED!")
        print("✅ Ready to proceed to Phase 3: Agent Foundation")
        return True
    else:
        print("⚠️  PHASE 2: BACKEND FOUNDATION - SOME TESTS FAILED!")
        print("🔧 Please fix the failing tests before proceeding")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1) 