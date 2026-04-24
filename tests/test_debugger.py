"""
Unit tests for the AI Code Debugger Assistant
"""

import unittest
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'backend'))

from debugger import CodeDebugger
from analyzer import CodeAnalyzer
from formatter import CodeFormatter


class TestCodeDebugger(unittest.TestCase):
    """Test cases for CodeDebugger"""
    
    def setUp(self):
        self.debugger = CodeDebugger()
    
    def test_debug_valid_python_code(self):
        """Test debugging valid Python code"""
        code = "x = 5\nprint(x)"
        result = self.debugger.debug(code, 'python')
        self.assertEqual(len(result['errors']), 0)
    
    def test_debug_invalid_python_code(self):
        """Test debugging invalid Python code"""
        code = "x = 5\nprint x"  # Missing parentheses
        result = self.debugger.debug(code, 'python')
        self.assertGreater(len(result['errors']) + len(result['warnings']), 0)
    
    def test_suggest_fix_nameerror(self):
        """Test fix suggestion for NameError"""
        result = self.debugger.suggest_fix('NameError: name is not defined', '', 'python')
        self.assertGreater(len(result['fixes']), 0)
    
    def test_suggest_fix_typeerror(self):
        """Test fix suggestion for TypeError"""
        result = self.debugger.suggest_fix('TypeError: unsupported operand', '', 'python')
        self.assertGreater(len(result['fixes']), 0)


class TestCodeAnalyzer(unittest.TestCase):
    """Test cases for CodeAnalyzer"""
    
    def setUp(self):
        self.analyzer = CodeAnalyzer()
    
    def test_analyze_code_metrics(self):
        """Test code analysis metrics"""
        code = "def hello():\n    print('Hello')\n\nhello()"
        result = self.analyzer.analyze(code, 'python')
        self.assertIn('metrics', result)
        self.assertEqual(result['metrics']['functions_count'], 1)
    
    def test_analyze_code_quality(self):
        """Test code quality scoring"""
        code = "x = 5"
        result = self.analyzer.analyze(code, 'python')
        self.assertIn('quality_score', result)
        self.assertGreaterEqual(result['quality_score'], 0)
        self.assertLessEqual(result['quality_score'], 100)
    
    def test_calculate_complexity(self):
        """Test complexity calculation"""
        code = "if x > 5:\n    if y > 10:\n        print('high')"
        complexity = self.analyzer._calculate_complexity(code, 'python')
        self.assertGreater(complexity, 1)


class TestCodeFormatter(unittest.TestCase):
    """Test cases for CodeFormatter"""
    
    def setUp(self):
        self.formatter = CodeFormatter()
    
    def test_format_python_code(self):
        """Test Python code formatting"""
        code = "x=5\ny = 10"
        result = self.formatter.format(code, 'python')
        self.assertIn('formatted_code', result)
        self.assertNotEqual(result['formatted_code'], '')
    
    def test_format_javascript_code(self):
        """Test JavaScript code formatting"""
        code = "var x = 5\nvar y = 10"
        result = self.formatter.format(code, 'javascript')
        self.assertIn('formatted_code', result)
        self.assertNotEqual(result['formatted_code'], '')
    
    def test_format_preserves_logic(self):
        """Test that formatting preserves code logic"""
        code = "x = 5"
        result = self.formatter.format(code, 'python')
        # The variable assignment should still be there
        self.assertIn('x', result['formatted_code'])


if __name__ == '__main__':
    unittest.main()
