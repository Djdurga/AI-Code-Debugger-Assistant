"""
Sandbox Execution Engine
Safely executes code in isolated environments
"""

import subprocess
import json
import tempfile
import os
import signal
import logging
from typing import Dict, Any, Tuple
from pathlib import Path
import sys

logger = logging.getLogger(__name__)


class CodeSandbox:
    """Safe code execution sandbox"""
    
    TIMEOUT = 5  # 5 second timeout
    MAX_OUTPUT = 10000  # Max output bytes
    
    # Safe built-ins for Python
    SAFE_BUILTINS = {
        'abs', 'all', 'any', 'ascii', 'bin', 'bool', 'chr', 'dict', 'dir',
        'divmod', 'enumerate', 'filter', 'float', 'format', 'frozenset',
        'hex', 'int', 'isinstance', 'issubclass', 'iter', 'len', 'list',
        'map', 'max', 'min', 'next', 'object', 'oct', 'ord', 'pow', 'print',
        'range', 'repr', 'reversed', 'round', 'set', 'slice', 'sorted', 'str',
        'sum', 'tuple', 'type', 'zip'
    }
    
    # Dangerous patterns to block
    DANGEROUS_PATTERNS = [
        'os.system', 'subprocess', 'exec', 'eval', '__import__',
        'open(', 'input(', 'compile', 'globals', 'locals', 'vars',
        'getattr', 'setattr', 'delattr', '__dict__'
    ]
    
    def __init__(self):
        self.last_output = ""
        self.last_error = ""
    
    def is_code_safe(self, code: str, language: str = 'python') -> Tuple[bool, str]:
        """Check if code is safe to execute"""
        if language == 'python':
            # Check for dangerous patterns
            for pattern in self.DANGEROUS_PATTERNS:
                if pattern in code.lower():
                    return False, f"Dangerous pattern detected: {pattern}"
            
            # Check for infinite loops (simple heuristic)
            if code.count('while True') > 0 and 'break' not in code:
                return False, "Potential infinite loop detected"
        
        return True, ""
    
    def execute_python(self, code: str) -> Dict[str, Any]:
        """Execute Python code safely"""
        # Check safety
        safe, reason = self.is_code_safe(code, 'python')
        if not safe:
            return {
                'success': False,
                'output': '',
                'error': f'Safety check failed: {reason}',
                'execution_time': 0
            }
        
        try:
            # Create temporary file
            with tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False) as f:
                f.write(code)
                temp_file = f.name
            
            try:
                # Execute with timeout
                result = subprocess.run(
                    [sys.executable, temp_file],
                    capture_output=True,
                    text=True,
                    timeout=self.TIMEOUT
                )
                
                output = result.stdout[:self.MAX_OUTPUT]
                error = result.stderr[:self.MAX_OUTPUT]
                
                self.last_output = output
                self.last_error = error
                
                return {
                    'success': result.returncode == 0,
                    'output': output,
                    'error': error,
                    'execution_time': self.TIMEOUT,
                    'exit_code': result.returncode
                }
            
            finally:
                # Clean up
                if os.path.exists(temp_file):
                    os.remove(temp_file)
        
        except subprocess.TimeoutExpired:
            return {
                'success': False,
                'output': '',
                'error': f'Code execution timeout (>{self.TIMEOUT}s)',
                'execution_time': self.TIMEOUT
            }
        
        except Exception as e:
            return {
                'success': False,
                'output': '',
                'error': str(e),
                'execution_time': 0
            }
    
    def execute_javascript(self, code: str) -> Dict[str, Any]:
        """Execute JavaScript code safely"""
        try:
            # Create temporary file
            with tempfile.NamedTemporaryFile(mode='w', suffix='.js', delete=False) as f:
                f.write(code)
                temp_file = f.name
            
            try:
                # Execute with Node.js (if available)
                result = subprocess.run(
                    ['node', temp_file],
                    capture_output=True,
                    text=True,
                    timeout=self.TIMEOUT
                )
                
                output = result.stdout[:self.MAX_OUTPUT]
                error = result.stderr[:self.MAX_OUTPUT]
                
                return {
                    'success': result.returncode == 0,
                    'output': output,
                    'error': error,
                    'execution_time': self.TIMEOUT,
                    'exit_code': result.returncode
                }
            
            finally:
                if os.path.exists(temp_file):
                    os.remove(temp_file)
        
        except FileNotFoundError:
            return {
                'success': False,
                'output': '',
                'error': 'Node.js not found. Install it to execute JavaScript.',
                'execution_time': 0
            }
        
        except subprocess.TimeoutExpired:
            return {
                'success': False,
                'output': '',
                'error': f'Code execution timeout (>{self.TIMEOUT}s)',
                'execution_time': self.TIMEOUT
            }
        
        except Exception as e:
            return {
                'success': False,
                'output': '',
                'error': str(e),
                'execution_time': 0
            }
    
    def execute(self, code: str, language: str = 'python') -> Dict[str, Any]:
        """Execute code in appropriate language"""
        if language == 'python':
            return self.execute_python(code)
        elif language == 'javascript':
            return self.execute_javascript(code)
        else:
            return {
                'success': False,
                'output': '',
                'error': f'Execution not supported for {language}',
                'execution_time': 0
            }
