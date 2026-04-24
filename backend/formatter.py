"""
Code Formatter Module
Formats code according to language standards
"""

import re
import logging
from typing import Dict, Any

logger = logging.getLogger(__name__)


class CodeFormatter:
    """Formats code according to language conventions"""
    
    def format(self, code: str, language: str = 'python') -> Dict[str, Any]:
        """
        Format code according to language standards
        
        Args:
            code: Source code to format
            language: Programming language
            
        Returns:
            Dictionary with formatted code and changes
        """
        try:
            if language == 'python':
                formatted = self._format_python(code)
            elif language == 'javascript':
                formatted = self._format_javascript(code)
            elif language == 'java':
                formatted = self._format_java(code)
            else:
                formatted = code
            
            return {
                'original_code': code,
                'formatted_code': formatted,
                'language': language,
                'changes_made': self._count_changes(code, formatted)
            }
        except Exception as e:
            logger.error(f"Error during formatting: {str(e)}")
            return {
                'error': str(e),
                'formatted_code': code,
                'changes_made': 0
            }
    
    def _format_python(self, code: str) -> str:
        """Format Python code"""
        lines = code.split('\n')
        formatted_lines = []
        
        for line in lines:
            # Skip empty lines
            if not line.strip():
                formatted_lines.append('')
                continue
            
            # Normalize indentation to 4 spaces
            indent = len(line) - len(line.lstrip())
            normalized_indent = (indent // 2) * 4  # Convert 2-space to 4-space
            
            content = line.lstrip()
            
            # Add space after commas
            content = re.sub(r',(?! )', ', ', content)
            
            # Add spaces around operators
            content = re.sub(r'([^=!<>])=([^=])', r'\1 = \2', content)
            content = re.sub(r'([^=])==([^=])', r'\1 == \2', content)
            
            formatted_lines.append(' ' * normalized_indent + content)
        
        return '\n'.join(formatted_lines)
    
    def _format_javascript(self, code: str) -> str:
        """Format JavaScript code"""
        lines = code.split('\n')
        formatted_lines = []
        indent_level = 0
        
        for line in lines:
            stripped = line.strip()
            
            # Skip empty lines
            if not stripped:
                formatted_lines.append('')
                continue
            
            # Decrease indent for closing braces
            if stripped.startswith('}') or stripped.startswith(']') or stripped.startswith(')'):
                indent_level = max(0, indent_level - 1)
            
            # Add proper indentation
            formatted_line = '  ' * indent_level + stripped
            formatted_lines.append(formatted_line)
            
            # Increase indent for opening braces
            if stripped.endswith('{') or stripped.endswith('[') or stripped.endswith('('):
                indent_level += 1
        
        # Add semicolons where needed
        result = '\n'.join(formatted_lines)
        lines = result.split('\n')
        final_lines = []
        
        for line in lines:
            if line.strip() and not line.rstrip().endswith((';', '{', '}', '(', ')', ',')):
                if not line.strip().startswith('//'):
                    line = line + ';'
            final_lines.append(line)
        
        return '\n'.join(final_lines)
    
    def _format_java(self, code: str) -> str:
        """Format Java code"""
        lines = code.split('\n')
        formatted_lines = []
        indent_level = 0
        
        for line in lines:
            stripped = line.strip()
            
            if not stripped:
                formatted_lines.append('')
                continue
            
            # Handle closing braces
            if stripped.startswith('}'):
                indent_level = max(0, indent_level - 1)
            
            # Apply indentation
            formatted_line = '    ' * indent_level + stripped
            formatted_lines.append(formatted_line)
            
            # Handle opening braces
            if stripped.endswith('{'):
                indent_level += 1
        
        return '\n'.join(formatted_lines)
    
    def _count_changes(self, original: str, formatted: str) -> int:
        """Count number of formatting changes"""
        orig_lines = original.split('\n')
        fmt_lines = formatted.split('\n')
        
        changes = 0
        for o, f in zip(orig_lines, fmt_lines):
            if o.strip() == f.strip() and o != f:
                changes += 1
        
        return changes
