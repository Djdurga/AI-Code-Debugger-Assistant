"""
Code Analyzer Module
Performs static code analysis and quality checks
"""

import re
import logging
from typing import Dict, List, Any
from collections import Counter

logger = logging.getLogger(__name__)


class CodeAnalyzer:
    """Analyzes code quality and provides metrics"""
    
    def analyze(self, code: str, language: str = 'python') -> Dict[str, Any]:
        """
        Analyze code and return quality metrics
        
        Args:
            code: Source code to analyze
            language: Programming language
            
        Returns:
            Dictionary with analysis results
        """
        try:
            metrics = {
                'complexity': self._calculate_complexity(code, language),
                'metrics': self._get_metrics(code),
                'quality_score': 0,
                'issues': self._find_issues(code, language),
                'suggestions': self._get_suggestions(code, language)
            }
            
            # Calculate quality score (0-100)
            metrics['quality_score'] = max(0, 100 - (len(metrics['issues']) * 5))
            
            return metrics
        except Exception as e:
            logger.error(f"Error during analysis: {str(e)}")
            return {
                'error': str(e),
                'complexity': 0,
                'quality_score': 0,
                'metrics': {},
                'issues': [],
                'suggestions': []
            }
    
    def _calculate_complexity(self, code: str, language: str) -> int:
        """Calculate cyclomatic complexity"""
        complexity = 1
        
        # Count decision points
        keywords = ['if', 'elif', 'else', 'for', 'while', 'except', 'and', 'or']
        for keyword in keywords:
            # Use word boundaries to avoid partial matches
            pattern = r'\b' + keyword + r'\b'
            complexity += len(re.findall(pattern, code))
        
        return max(1, complexity)
    
    def _get_metrics(self, code: str) -> Dict[str, Any]:
        """Get code metrics"""
        lines = code.split('\n')
        
        # Filter out blank lines and comments
        non_empty_lines = [l for l in lines if l.strip() and not l.strip().startswith('#')]
        
        # Calculate metrics
        total_lines = len(lines)
        code_lines = len(non_empty_lines)
        blank_lines = total_lines - code_lines
        comment_lines = len([l for l in lines if l.strip().startswith('#')])
        
        # Calculate average line length
        avg_line_length = sum(len(l) for l in non_empty_lines) / max(1, len(non_empty_lines))
        
        # Find nested depth
        max_nesting = self._calculate_nesting_depth(code)
        
        return {
            'total_lines': total_lines,
            'code_lines': code_lines,
            'blank_lines': blank_lines,
            'comment_lines': comment_lines,
            'comment_ratio': comment_lines / max(1, total_lines) * 100,
            'average_line_length': round(avg_line_length, 2),
            'max_nesting_depth': max_nesting,
            'functions_count': len(re.findall(r'\bdef\s+\w+', code)),
            'classes_count': len(re.findall(r'\bclass\s+\w+', code))
        }
    
    def _calculate_nesting_depth(self, code: str) -> int:
        """Calculate maximum nesting depth"""
        max_depth = 0
        current_depth = 0
        
        for char in code:
            if char in '{([':
                current_depth += 1
                max_depth = max(max_depth, current_depth)
            elif char in '})]':
                current_depth = max(0, current_depth - 1)
        
        return max_depth
    
    def _find_issues(self, code: str, language: str) -> List[Dict[str, Any]]:
        """Find code issues and violations"""
        issues = []
        
        if language == 'python':
            issues.extend(self._check_python_issues(code))
        elif language == 'javascript':
            issues.extend(self._check_javascript_issues(code))
        
        return issues
    
    def _check_python_issues(self, code: str) -> List[Dict[str, Any]]:
        """Check for Python-specific issues"""
        issues = []
        lines = code.split('\n')
        
        for idx, line in enumerate(lines, 1):
            # Check line length (PEP 8: max 79 characters)
            if len(line) > 79:
                issues.append({
                    'line': idx,
                    'type': 'LineTooLong',
                    'message': f'Line too long ({len(line)} > 79 characters)',
                    'severity': 'warning'
                })
            
            # Check trailing whitespace
            if line != line.rstrip():
                issues.append({
                    'line': idx,
                    'type': 'TrailingWhitespace',
                    'message': 'Trailing whitespace',
                    'severity': 'info'
                })
            
            # Check indentation (should be multiple of 4)
            if line and line[0] == ' ':
                indent = len(line) - len(line.lstrip())
                if indent % 4 != 0:
                    issues.append({
                        'line': idx,
                        'type': 'InconsistentIndentation',
                        'message': 'Indentation is not multiple of 4',
                        'severity': 'warning'
                    })
            
            # Check for multiple statements on one line
            if ';' in line:
                issues.append({
                    'line': idx,
                    'type': 'MultipleStatements',
                    'message': 'Multiple statements on one line',
                    'severity': 'warning'
                })
        
        return issues
    
    def _check_javascript_issues(self, code: str) -> List[Dict[str, Any]]:
        """Check for JavaScript-specific issues"""
        issues = []
        lines = code.split('\n')
        
        for idx, line in enumerate(lines, 1):
            # Check for console.log in production code
            if 'console.log' in line:
                issues.append({
                    'line': idx,
                    'type': 'DebugCode',
                    'message': 'console.log statement detected',
                    'severity': 'info'
                })
            
            # Check for debugger statement
            if 'debugger' in line:
                issues.append({
                    'line': idx,
                    'type': 'DebuggerStatement',
                    'message': 'debugger statement found',
                    'severity': 'warning'
                })
        
        return issues
    
    def _get_suggestions(self, code: str, language: str) -> List[Dict[str, Any]]:
        """Get code improvement suggestions"""
        suggestions = []
        
        # Common suggestions for all languages
        if len(code) > 500:
            suggestions.append({
                'type': 'CodeSize',
                'message': 'Code is quite large. Consider breaking into smaller functions.',
                'priority': 'low'
            })
        
        # Language-specific suggestions
        if language == 'python':
            if 'TODO' in code:
                suggestions.append({
                    'type': 'TODO',
                    'message': 'Remove or address TODO comments before production',
                    'priority': 'medium'
                })
            
            if re.search(r'except\s*:', code):
                suggestions.append({
                    'type': 'BareExcept',
                    'message': 'Avoid bare except clauses, be specific about exceptions',
                    'priority': 'high'
                })
        
        elif language == 'javascript':
            if re.search(r'var\s+', code):
                suggestions.append({
                    'type': 'VarUsage',
                    'message': 'Replace var with const/let for better scoping',
                    'priority': 'medium'
                })
        
        return suggestions
