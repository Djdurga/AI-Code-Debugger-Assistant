"""
Code Debugger Module
Handles code debugging, error detection, and fix suggestions
"""

import re
import ast
import logging
from typing import Dict, List, Any

logger = logging.getLogger(__name__)


class CodeDebugger:
    """Main debugger class for analyzing and fixing code issues"""
    
    def __init__(self):
        self.error_patterns = {
            'syntax': r'(SyntaxError|IndentationError|ValueError)',
            'runtime': r'(RuntimeError|TypeError|AttributeError|KeyError)',
            'logic': r'(AssertionError|IndexError)',
        }
    
    def debug(self, code: str, language: str = 'python') -> Dict[str, Any]:
        """
        Debug code and return errors and suggestions
        
        Args:
            code: Source code to debug
            language: Programming language
            
        Returns:
            Dictionary with debug results
        """
        try:
            if language == 'python':
                return self._debug_python(code)
            elif language == 'javascript':
                return self._debug_javascript(code)
            else:
                return self._debug_generic(code, language)
        except Exception as e:
            logger.error(f"Error during debugging: {str(e)}")
            return {
                'errors': [{
                    'type': 'error',
                    'message': str(e),
                    'line': 1,
                    'severity': 'critical'
                }],
                'warnings': [],
                'suggestions': []
            }
    
    def _debug_python(self, code: str) -> Dict[str, Any]:
        """Debug Python code"""
        errors = []
        warnings = []
        suggestions = []
        
        # Check syntax
        try:
            ast.parse(code)
        except SyntaxError as e:
            errors.append({
                'type': e.__class__.__name__,
                'message': str(e.msg),
                'line': e.lineno,
                'column': e.offset if hasattr(e, 'offset') else None,
                'severity': 'critical'
            })
        
        # Check for common issues
        lines = code.split('\n')
        for idx, line in enumerate(lines, 1):
            # Check for undefined variables
            if 'print' in line and '(' not in line:
                warnings.append({
                    'type': 'MissingParentheses',
                    'message': 'print() requires parentheses in Python 3',
                    'line': idx,
                    'severity': 'warning'
                })
            
            # Check for bare except
            if 'except:' in line:
                warnings.append({
                    'type': 'BareExcept',
                    'message': 'Avoid bare except, specify exception type',
                    'line': idx,
                    'severity': 'warning'
                })
            
            # Check for unused imports
            if line.strip().startswith('import ') or line.strip().startswith('from '):
                if not self._is_import_used(code, line):
                    warnings.append({
                        'type': 'UnusedImport',
                        'message': 'Unused import detected',
                        'line': idx,
                        'severity': 'info'
                    })
        
        # Generate suggestions
        suggestions = self._generate_suggestions(code, 'python')
        
        return {
            'errors': errors,
            'warnings': warnings,
            'suggestions': suggestions,
            'language': 'python',
            'linesOfCode': len(lines)
        }
    
    def _debug_javascript(self, code: str) -> Dict[str, Any]:
        """Debug JavaScript code"""
        errors = []
        warnings = []
        suggestions = []
        
        lines = code.split('\n')
        
        # Check for common JavaScript issues
        for idx, line in enumerate(lines, 1):
            # Check for console.log without semicolon
            if 'console.log' in line and not line.strip().endswith(';'):
                warnings.append({
                    'type': 'MissingSemicolon',
                    'message': 'Missing semicolon at end of statement',
                    'line': idx,
                    'severity': 'warning'
                })
            
            # Check for var usage
            if re.search(r'\bvar\s+\w+', line):
                suggestions.append({
                    'type': 'VarUsage',
                    'message': 'Prefer const/let over var',
                    'line': idx,
                    'suggestion': 'Use const or let for variable declaration'
                })
            
            # Check for == instead of ===
            if '==' in line and '===' not in line:
                warnings.append({
                    'type': 'StrictEquality',
                    'message': 'Use === for strict comparison',
                    'line': idx,
                    'severity': 'warning'
                })
        
        suggestions = self._generate_suggestions(code, 'javascript')
        
        return {
            'errors': errors,
            'warnings': warnings,
            'suggestions': suggestions,
            'language': 'javascript',
            'linesOfCode': len(lines)
        }
    
    def _debug_generic(self, code: str, language: str) -> Dict[str, Any]:
        """Generic debugging for other languages"""
        lines = code.split('\n')
        
        return {
            'errors': [],
            'warnings': [],
            'suggestions': [{
                'message': f'Full debugging support for {language} coming soon',
                'type': 'info'
            }],
            'language': language,
            'linesOfCode': len(lines)
        }
    
    def _is_import_used(self, code: str, import_line: str) -> bool:
        """Check if an import is used in the code"""
        # Extract module name from import statement
        if 'from' in import_line and 'import' in import_line:
            parts = import_line.split('import')
            if len(parts) > 1:
                module = parts[1].strip().split(' as ')[0].strip()
            else:
                return True
        else:
            module = import_line.replace('import', '').strip().split()[0]
        
        # Check if module is used
        return module in code.replace(import_line, '')
    
    def _generate_suggestions(self, code: str, language: str) -> List[Dict[str, Any]]:
        """Generate improvement suggestions for code"""
        suggestions = []
        
        if language == 'python':
            # Check code length
            if len(code.split('\n')) > 100:
                suggestions.append({
                    'type': 'CodeComplexity',
                    'message': 'Consider breaking this function into smaller functions',
                    'severity': 'info'
                })
            
            # Check for proper docstrings
            if 'def ' in code and '"""' not in code:
                suggestions.append({
                    'type': 'MissingDocstring',
                    'message': 'Add docstrings to functions for better documentation',
                    'severity': 'warning'
                })
        
        elif language == 'javascript':
            # Check for proper error handling
            if 'fetch(' in code and '.catch' not in code:
                suggestions.append({
                    'type': 'ErrorHandling',
                    'message': 'Add error handling for fetch requests',
                    'severity': 'warning'
                })
        
        return suggestions
    
    def suggest_fix(self, error_msg: str, code: str = '', language: str = 'python') -> Dict[str, Any]:
        """
        Suggest fixes for given error message
        
        Args:
            error_msg: Error message
            code: Original code (optional)
            language: Programming language
            
        Returns:
            Dictionary with fix suggestions
        """
        fixes = []
        
        # Common Python errors
        if language == 'python':
            if 'NameError' in error_msg:
                fixes.append({
                    'error': 'NameError',
                    'cause': 'Variable or function not defined',
                    'solution': 'Check spelling and ensure variable is defined before use',
                    'example': 'print(name)  # NameError: name is not defined\n# Fix: name = "John"\nprint(name)'
                })
            elif 'TypeError' in error_msg:
                fixes.append({
                    'error': 'TypeError',
                    'cause': 'Operation not supported between types',
                    'solution': 'Ensure types are compatible for the operation',
                    'example': 'result = "5" + 3  # TypeError\n# Fix: result = int("5") + 3'
                })
            elif 'IndexError' in error_msg:
                fixes.append({
                    'error': 'IndexError',
                    'cause': 'Index out of range',
                    'solution': 'Check list/string length and index bounds',
                    'example': 'items = [1, 2, 3]\nprint(items[5])  # IndexError\n# Fix: check len(items) first'
                })
            elif 'KeyError' in error_msg:
                fixes.append({
                    'error': 'KeyError',
                    'cause': 'Dictionary key not found',
                    'solution': 'Use .get() method or check if key exists first',
                    'example': 'data = {"name": "John"}\nprint(data["age"])  # KeyError\n# Fix: print(data.get("age", "Not found"))'
                })
        
        # Common JavaScript errors
        elif language == 'javascript':
            if 'undefined' in error_msg.lower():
                fixes.append({
                    'error': 'undefined reference',
                    'cause': 'Variable not declared or returns undefined',
                    'solution': 'Declare variable with const/let/var before using',
                    'example': 'console.log(x);  // undefined\n// Fix: const x = 5;\nconsole.log(x);'
                })
        
        return {
            'error_message': error_msg,
            'language': language,
            'fixes': fixes if fixes else [{'message': 'No specific fix available. Check error type and documentation.'}],
            'helpful_resources': self._get_resources(language)
        }
    
    def _get_resources(self, language: str) -> List[str]:
        """Get helpful resources for a language"""
        resources = {
            'python': [
                'https://docs.python.org/3/library/exceptions.html',
                'https://www.python.org/dev/peps/pep-0008/',
            ],
            'javascript': [
                'https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors',
                'https://standardjs.com/',
            ]
        }
        return resources.get(language, [])
