#!/usr/bin/env python3
"""
Configuration Health Check Utility
"""

import os
import socket
import requests
from typing import Dict, List, Tuple
import sys

# Add project root to path for imports
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..'))

from backend.config.settings import settings
from backend.utils.logger import system_logger
from pathlib import Path

class ConfigHealthChecker:
    """Check health of configuration and external services"""
    
    def __init__(self):
        self.health_status = {}
    
    def check_environment_variables(self) -> Dict[str, bool]:
        """Check if all required environment variables are set"""
        required_vars = [
            'OLLAMA_HOST',
            'OLLAMA_PORT', 
            'OLLAMA_MODEL',
            'SERVER_HOST',
            'SERVER_PORT',
            'LOG_LEVEL'
        ]
        
        results = {}
        for var in required_vars:
            value = getattr(settings, var.lower(), None)
            results[var] = value is not None and str(value).strip() != ""
        
        return results
    
    def check_ollama_connection(self) -> Dict[str, bool]:
        """Check Ollama service connectivity"""
        try:
            url = f"http://{settings.ollama_host}:{settings.ollama_port}/api/tags"
            response = requests.get(url, timeout=5)
            
            if response.status_code == 200:
                return {
                    'connection': True,
                    'status_code': response.status_code,
                    'response_time': response.elapsed.total_seconds()
                }
            else:
                return {
                    'connection': False,
                    'status_code': response.status_code,
                    'response_time': None
                }
        except Exception as e:
            return {
                'connection': False,
                'error': str(e),
                'status_code': None,
                'response_time': None
            }
    
    def check_network_configuration(self) -> Dict[str, bool]:
        """Check network configuration validity"""
        results = {}
        
        # Check if server port is valid
        try:
            port = int(settings.server_port)
            results['server_port_valid'] = 1 <= port <= 65535
        except ValueError:
            results['server_port_valid'] = False
        
        # Check if Ollama port is valid
        try:
            port = int(settings.ollama_port)
            results['ollama_port_valid'] = 1 <= port <= 65535
        except ValueError:
            results['ollama_port_valid'] = False
        
        # Check if host addresses are valid
        results['server_host_valid'] = self._is_valid_host(settings.server_host)
        results['ollama_host_valid'] = self._is_valid_host(settings.ollama_host)
        
        return results
    
    def _is_valid_host(self, host: str) -> bool:
        """Check if host address is valid"""
        if host in ['localhost', '127.0.0.1', '0.0.0.0']:
            return True
        
        try:
            socket.gethostbyname(host)
            return True
        except socket.gaierror:
            return False
    
    def check_model_configuration(self) -> Dict[str, bool]:
        """Check Ollama model configuration"""
        results = {}
        
        # Check temperature range
        temp = float(settings.ollama_temperature)
        results['temperature_valid'] = 0.0 <= temp <= 2.0
        
        # Check max tokens range
        tokens = int(settings.ollama_max_tokens)
        results['max_tokens_valid'] = 1 <= tokens <= 8192
        
        # Check if model name is not empty
        results['model_name_valid'] = bool(settings.ollama_model and settings.ollama_model.strip())
        
        return results
    
    def check_logging_configuration(self) -> Dict[str, bool]:
        """Check logging configuration"""
        results = {}
        
        # Check log level
        valid_levels = ['DEBUG', 'INFO', 'WARNING', 'ERROR', 'CRITICAL']
        results['log_level_valid'] = settings.log_level.upper() in valid_levels
        
        # Check log directory
        log_dir = Path(settings.log_file_path)
        results['log_dir_exists'] = log_dir.exists()
        results['log_dir_writable'] = os.access(log_dir, os.W_OK) if log_dir.exists() else False
        
        # Check log file size configuration
        results['max_size_valid'] = settings.log_backup_count >= 0
        
        return results
    
    def run_full_health_check(self) -> Dict[str, Dict]:
        """Run complete configuration health check"""
        system_logger.info("Running configuration health check...")
        
        self.health_status = {
            'environment_variables': self.check_environment_variables(),
            'ollama_connection': self.check_ollama_connection(),
            'network_configuration': self.check_network_configuration(),
            'model_configuration': self.check_model_configuration(),
            'logging_configuration': self.check_logging_configuration()
        }
        
        # Calculate overall health
        all_checks = []
        for category, checks in self.health_status.items():
            if isinstance(checks, dict):
                all_checks.extend(checks.values())
        
        overall_health = all(all_checks)
        self.health_status['overall_health'] = overall_health
        
        # Log results
        if overall_health:
            system_logger.info("✅ Configuration health check passed")
        else:
            system_logger.warning("⚠️ Configuration health check found issues")
        
        return self.health_status
    
    def get_health_summary(self) -> str:
        """Get a human-readable health summary"""
        if not self.health_status:
            return "Health check not run yet"
        
        summary_lines = ["Configuration Health Summary:"]
        
        for category, checks in self.health_status.items():
            if category == 'overall_health':
                continue
                
            summary_lines.append(f"\n{category.replace('_', ' ').title()}:")
            
            if isinstance(checks, dict):
                for check_name, result in checks.items():
                    status = "✅" if result else "❌"
                    summary_lines.append(f"  {status} {check_name.replace('_', ' ')}")
            else:
                status = "✅" if checks else "❌"
                summary_lines.append(f"  {status} {category}")
        
        overall = self.health_status.get('overall_health', False)
        summary_lines.append(f"\nOverall Status: {'✅ HEALTHY' if overall else '❌ ISSUES FOUND'}")
        
        return "\n".join(summary_lines)

def get_config_health_checker() -> ConfigHealthChecker:
    """Get configuration health checker instance"""
    return ConfigHealthChecker() 