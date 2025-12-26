#!/usr/bin/env python3
"""
Log Monitoring Utility
"""

import os
import time
from pathlib import Path
from typing import Dict, List, Tuple
import sys

# Add project root to path for imports
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..'))

from backend.config.settings import settings
from backend.utils.logger import system_logger

class LogMonitor:
    """Monitor log files for size, rotation, and health"""
    
    def __init__(self):
        self.log_dir = Path(settings.log_file_path)
        self.log_files = [
            'chat.log',
            'system.log', 
            'error.log',
            'api.log',
            'ollama.log'
        ]
    
    def get_log_stats(self) -> Dict[str, Dict]:
        """Get statistics for all log files"""
        stats = {}
        
        for log_file in self.log_files:
            log_path = self.log_dir / log_file
            if log_path.exists():
                stat = log_path.stat()
                stats[log_file] = {
                    'size_bytes': stat.st_size,
                    'size_mb': round(stat.st_size / (1024 * 1024), 2),
                    'modified': time.ctime(stat.st_mtime),
                    'exists': True
                }
            else:
                stats[log_file] = {
                    'size_bytes': 0,
                    'size_mb': 0,
                    'modified': 'N/A',
                    'exists': False
                }
        
        return stats
    
    def check_log_health(self) -> Dict[str, bool]:
        """Check health of log files"""
        stats = self.get_log_stats()
        health = {}
        
        for log_file, stat in stats.items():
            if not stat['exists']:
                health[log_file] = False
                continue
            
            # Check if log file is too large (should be < 10MB)
            if stat['size_mb'] > 10:
                health[log_file] = False
                system_logger.warning(f"Log file {log_file} is large: {stat['size_mb']}MB")
            else:
                health[log_file] = True
        
        return health
    
    def get_total_log_size(self) -> Tuple[int, float]:
        """Get total size of all log files"""
        stats = self.get_log_stats()
        total_bytes = sum(stat['size_bytes'] for stat in stats.values())
        total_mb = round(total_bytes / (1024 * 1024), 2)
        return total_bytes, total_mb
    
    def cleanup_old_logs(self) -> int:
        """Clean up old log files (keep only the most recent 5)"""
        cleaned_count = 0
        
        for log_file in self.log_files:
            log_path = self.log_dir / log_file
            if log_path.exists():
                # Check for rotated log files
                rotated_files = []
                for i in range(1, 10):  # Check up to 9 rotated files
                    rotated_path = self.log_dir / f"{log_file}.{i}"
                    if rotated_path.exists():
                        rotated_files.append((rotated_path, rotated_path.stat().st_mtime))
                
                # Sort by modification time and keep only the most recent 5
                rotated_files.sort(key=lambda x: x[1], reverse=True)
                
                for rotated_path, _ in rotated_files[5:]:
                    try:
                        rotated_path.unlink()
                        cleaned_count += 1
                        system_logger.info(f"Cleaned up old log file: {rotated_path}")
                    except Exception as e:
                        system_logger.error(f"Failed to clean up {rotated_path}: {e}")
        
        return cleaned_count
    
    def log_summary(self):
        """Log a summary of log file status"""
        stats = self.get_log_stats()
        health = self.check_log_health()
        total_bytes, total_mb = self.get_total_log_size()
        
        system_logger.info("=== Log File Summary ===")
        system_logger.info(f"Total log size: {total_mb}MB")
        
        for log_file in self.log_files:
            stat = stats[log_file]
            status = "✅" if health.get(log_file, False) else "❌"
            size_info = f"{stat['size_mb']}MB" if stat['exists'] else "Missing"
            system_logger.info(f"{status} {log_file}: {size_info}")
        
        system_logger.info("=======================")

def get_log_monitor() -> LogMonitor:
    """Get log monitor instance"""
    return LogMonitor() 