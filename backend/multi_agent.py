"""
Multi-Agent System for Code Analysis
Specialized agents for bug detection, fixing, and explanation
"""

import logging
from typing import Dict, List, Any, Optional
import re
from datetime import datetime

logger = logging.getLogger(__name__)


class BugDetectionAgent:
    """Agent specialized in detecting bugs and code issues"""
    
    def __init__(self):
        self.bug_patterns = {
            'python': {
                'undefined_variable': r'NameError.*name\s+[\'"](\w+)[\'"]',
                'type_error': r'TypeError.*cannot\s+(\w+)',
                'index_error': r'IndexError',
                'key_error': r'KeyError',
                'null_pointer': r'AttributeError.*NoneType',
                'logic_error': r'(infinite loop|off by one)',
            },
            'javascript': {
                'undefined': r'ReferenceError.*(\w+)\s+is\s+not\s+defined',
                'type_error': r'TypeError',
                'null_reference': r'Cannot read property.*of (null|undefined)',
                'missing_return': r'function.*{.*}(?!return)',
            }
        }
    
    def detect_bugs(self, code: str, language: str, error_msg: str = '') -> List[Dict[str, Any]]:
        """
        Detect bugs in code
        
        Returns:
            List of detected bugs with details
        """
        bugs = []
        lines = code.split('\n')
        
        if language == 'python':
            bugs.extend(self._detect_python_bugs(code, lines, error_msg))
        elif language == 'javascript':
            bugs.extend(self._detect_javascript_bugs(code, lines, error_msg))
        
        return bugs
    
    def _detect_python_bugs(self, code: str, lines: List[str], error_msg: str) -> List[Dict[str, Any]]:
        """Detect Python-specific bugs"""
        bugs = []
        
        # Check for undefined variables
        for idx, line in enumerate(lines, 1):
            # Find variable assignments
            vars_assigned = set(re.findall(r'^\s*(\w+)\s*=', line))
            
            # Check for undefined variables used
            vars_used = set(re.findall(r'\b([a-zA-Z_]\w*)\b', line))
            
            # Filter out keywords and builtins
            keywords = {'if', 'else', 'for', 'while', 'def', 'class', 'return', 'import', 'from'}
            builtins = {'print', 'len', 'range', 'str', 'int', 'list', 'dict', 'set', 'tuple', 'True', 'False', 'None'}
            
            undefined = vars_used - vars_assigned - keywords - builtins
            
            for var in undefined:
                # Check if defined earlier
                if not any(var in l for l in lines[:idx-1]):
                    bugs.append({
                        'type': 'UndefinedVariable',
                        'severity': 'high',
                        'line': idx,
                        'message': f"Variable '{var}' may be undefined",
                        'code': line.strip(),
                        'suggestion': f"Define '{var}' before use"
                    })
        
        # Check for bare except
        for idx, line in enumerate(lines, 1):
            if 'except:' in line:
                bugs.append({
                    'type': 'BareExcept',
                    'severity': 'medium',
                    'line': idx,
                    'message': 'Bare except clause catches all exceptions',
                    'code': line.strip(),
                    'suggestion': 'Specify exception type: except Exception as e:'
                })
        
        # Check for mutable default arguments
        for idx, line in enumerate(lines, 1):
            if 'def ' in line and '=' in line and ('[' in line or '{' in line):
                bugs.append({
                    'type': 'MutableDefaultArgument',
                    'severity': 'medium',
                    'line': idx,
                    'message': 'Mutable default argument in function',
                    'code': line.strip(),
                    'suggestion': 'Use None and initialize inside function'
                })
        
        return bugs
    
    def _detect_javascript_bugs(self, code: str, lines: List[str], error_msg: str) -> List[Dict[str, Any]]:
        """Detect JavaScript-specific bugs"""
        bugs = []
        
        # Check for var usage (should use const/let)
        for idx, line in enumerate(lines, 1):
            if re.search(r'\bvar\s+\w+', line):
                bugs.append({
                    'type': 'VarUsage',
                    'severity': 'low',
                    'line': idx,
                    'message': 'Using var instead of const/let',
                    'code': line.strip(),
                    'suggestion': 'Replace var with const or let'
                })
            
            # Check for == instead of ===
            if ' == ' in line and ' === ' not in line:
                bugs.append({
                    'type': 'LooseEquality',
                    'severity': 'medium',
                    'line': idx,
                    'message': 'Using == instead of ===',
                    'code': line.strip(),
                    'suggestion': 'Use === for strict comparison'
                })
        
        return bugs


class FixGenerationAgent:
    """Agent that generates fixes for detected bugs"""
    
    def __init__(self):
        self.fix_templates = {
            'python': {
                'UndefinedVariable': 'Initialize variable: {var} = None',
                'BareExcept': 'Use: except Exception as e:',
                'MutableDefaultArgument': 'Use None: def func(arg=None): if arg is None: arg = []',
            },
            'javascript': {
                'VarUsage': 'Replace var with const or let',
                'LooseEquality': 'Replace == with ===',
            }
        }
    
    def generate_fixes(self, bugs: List[Dict[str, Any]], code: str, language: str) -> List[Dict[str, Any]]:
        """
        Generate fixes for detected bugs
        
        Returns:
            List of fixes with before/after code
        """
        fixes = []
        
        for bug in bugs:
            fix = self._generate_fix_for_bug(bug, code, language)
            if fix:
                fixes.append(fix)
        
        return fixes
    
    def _generate_fix_for_bug(self, bug: Dict[str, Any], code: str, language: str) -> Optional[Dict[str, Any]]:
        """Generate fix for a specific bug"""
        bug_type = bug.get('type')
        line_num = bug.get('line')
        
        lines = code.split('\n')
        original_line = lines[line_num - 1] if line_num <= len(lines) else ''
        
        fix_code = original_line
        explanation = ''
        
        if bug_type == 'UndefinedVariable':
            # Extract variable name
            match = re.search(r"Variable '(\w+)'", bug['message'])
            if match:
                var_name = match.group(1)
                fix_code = f"{var_name} = None\n{original_line}"
                explanation = f"Initialize {var_name} before use"
        
        elif bug_type == 'BareExcept':
            fix_code = original_line.replace('except:', 'except Exception as e:')
            explanation = 'Specify exception type for better error handling'
        
        elif bug_type == 'VarUsage':
            fix_code = original_line.replace('var ', 'const ')
            explanation = 'Using const/let provides better scoping'
        
        elif bug_type == 'LooseEquality':
            fix_code = original_line.replace(' == ', ' === ')
            explanation = 'Use === for strict comparison without type coercion'
        
        if fix_code != original_line:
            return {
                'bug_type': bug_type,
                'line': line_num,
                'original': original_line,
                'fixed': fix_code,
                'explanation': explanation,
                'severity': bug.get('severity', 'medium')
            }
        
        return None


class CodeExplainerAgent:
    """Agent that explains code functionality"""
    
    def __init__(self):
        self.keywords = {
            'python': ['def', 'class', 'if', 'for', 'while', 'import', 'return', 'yield'],
            'javascript': ['function', 'class', 'if', 'for', 'while', 'import', 'return', 'async']
        }
    
    def explain_code(self, code: str, language: str) -> Dict[str, Any]:
        """
        Generate explanation of code
        
        Returns:
            Explanation with structure, logic flow, and improvements
        """
        explanation = {
            'summary': self._generate_summary(code, language),
            'functions': self._extract_functions(code, language),
            'logic_flow': self._analyze_logic_flow(code, language),
            'improvements': self._suggest_improvements(code, language),
            'complexity': self._estimate_complexity(code, language)
        }
        
        return explanation
    
    def _generate_summary(self, code: str, language: str) -> str:
        """Generate brief summary of what code does"""
        lines = code.split('\n')
        
        # Look for docstrings
        for i, line in enumerate(lines):
            if '"""' in line or "'''" in line:
                if i + 1 < len(lines):
                    return lines[i + 1].strip()
        
        # Look for main logic
        summary = "Code performs the following operations:\n"
        
        if language == 'python':
            if 'for ' in code:
                summary += "- Iterates through data\n"
            if 'if ' in code:
                summary += "- Contains conditional logic\n"
            if 'def ' in code:
                summary += "- Defines functions\n"
        
        return summary
    
    def _extract_functions(self, code: str, language: str) -> List[Dict[str, Any]]:
        """Extract function definitions"""
        functions = []
        
        if language == 'python':
            pattern = r'def\s+(\w+)\s*\((.*?)\):'
            matches = re.finditer(pattern, code)
            
            for match in matches:
                functions.append({
                    'name': match.group(1),
                    'parameters': match.group(2),
                    'type': 'function'
                })
        
        elif language == 'javascript':
            pattern = r'function\s+(\w+)\s*\((.*?)\)|const\s+(\w+)\s*=\s*\((.*?)\)\s*=>'
            matches = re.finditer(pattern, code)
            
            for match in matches:
                name = match.group(1) or match.group(3)
                params = match.group(2) or match.group(4)
                functions.append({
                    'name': name,
                    'parameters': params,
                    'type': 'function'
                })
        
        return functions
    
    def _analyze_logic_flow(self, code: str, language: str) -> List[str]:
        """Analyze and describe logic flow"""
        flow = []
        lines = code.split('\n')
        
        for i, line in enumerate(lines, 1):
            stripped = line.strip()
            
            if stripped.startswith('if '):
                flow.append(f"Line {i}: Conditional check")
            elif stripped.startswith('for ') or stripped.startswith('while '):
                flow.append(f"Line {i}: Loop iteration")
            elif stripped.startswith('def ') or 'function ' in stripped:
                flow.append(f"Line {i}: Function definition")
            elif 'return ' in stripped:
                flow.append(f"Line {i}: Return statement")
        
        return flow
    
    def _suggest_improvements(self, code: str, language: str) -> List[str]:
        """Suggest code improvements"""
        suggestions = []
        
        # Check code length
        if len(code) > 500:
            suggestions.append("Consider breaking into smaller functions for better readability")
        
        # Check for comments
        if code.count('#') == 0 and code.count('//') == 0:
            suggestions.append("Add comments to explain complex logic")
        
        # Check for error handling
        if 'try' not in code:
            suggestions.append("Consider adding error handling with try-except/try-catch")
        
        # Language-specific suggestions
        if language == 'python':
            if 'TODO' in code:
                suggestions.append("Complete all TODO comments before production")
            if code.count('print(') > 5:
                suggestions.append("Use logging instead of print statements")
        
        elif language == 'javascript':
            if 'var ' in code:
                suggestions.append("Replace var with const/let for better scoping")
            if ' == ' in code:
                suggestions.append("Use === instead of == for strict comparison")
        
        return suggestions
    
    def _estimate_complexity(self, code: str, language: str) -> Dict[str, Any]:
        """Estimate code complexity"""
        complexity_score = 1
        
        # Count decision points
        complexity_score += code.count('if ')
        complexity_score += code.count('for ')
        complexity_score += code.count('while ')
        complexity_score += code.count('elif ')
        
        # Estimate readability
        avg_line_length = sum(len(l) for l in code.split('\n')) / max(1, len(code.split('\n')))
        
        if avg_line_length > 100:
            complexity_score += 2
        elif avg_line_length > 80:
            complexity_score += 1
        
        return {
            'cyclomatic_complexity': complexity_score,
            'lines_of_code': len(code.split('\n')),
            'average_line_length': round(avg_line_length, 2),
            'difficulty': 'Easy' if complexity_score < 5 else 'Medium' if complexity_score < 10 else 'Hard'
        }


class VersionComparisonAgent:
    """Agent for comparing code versions (before/after)"""
    
    def __init__(self):
        pass
    
    def compare_versions(self, original: str, fixed: str) -> Dict[str, Any]:
        """
        Compare original and fixed code
        
        Returns:
            Detailed diff with changes
        """
        original_lines = original.split('\n')
        fixed_lines = fixed.split('\n')
        
        changes = []
        additions = 0
        removals = 0
        modifications = 0
        
        # Simple line-by-line comparison
        max_lines = max(len(original_lines), len(fixed_lines))
        
        for i in range(max_lines):
            orig_line = original_lines[i] if i < len(original_lines) else None
            fixed_line = fixed_lines[i] if i < len(fixed_lines) else None
            
            if orig_line != fixed_line:
                if orig_line is None:
                    changes.append({
                        'type': 'addition',
                        'line': i + 1,
                        'content': fixed_line
                    })
                    additions += 1
                elif fixed_line is None:
                    changes.append({
                        'type': 'removal',
                        'line': i + 1,
                        'content': orig_line
                    })
                    removals += 1
                else:
                    changes.append({
                        'type': 'modification',
                        'line': i + 1,
                        'from': orig_line,
                        'to': fixed_line
                    })
                    modifications += 1
        
        return {
            'original_lines': len(original_lines),
            'fixed_lines': len(fixed_lines),
            'additions': additions,
            'removals': removals,
            'modifications': modifications,
            'total_changes': additions + removals + modifications,
            'changes': changes,
            'summary': self._generate_summary(additions, removals, modifications)
        }
    
    def _generate_summary(self, additions: int, removals: int, modifications: int) -> str:
        """Generate summary of changes"""
        parts = []
        
        if additions > 0:
            parts.append(f"{additions} line{'s' if additions > 1 else ''} added")
        if removals > 0:
            parts.append(f"{removals} line{'s' if removals > 1 else ''} removed")
        if modifications > 0:
            parts.append(f"{modifications} line{'s' if modifications > 1 else ''} modified")
        
        return ', '.join(parts) if parts else 'No changes'


class MultiAgentSystem:
    """Orchestrates all specialized agents"""
    
    def __init__(self):
        self.bug_detector = BugDetectionAgent()
        self.fix_generator = FixGenerationAgent()
        self.explainer = CodeExplainerAgent()
        self.version_comparator = VersionComparisonAgent()
    
    def analyze_code(self, code: str, language: str, error_msg: str = '') -> Dict[str, Any]:
        """
        Run complete multi-agent analysis
        
        Returns:
            Comprehensive analysis from all agents
        """
        logger.info("Starting multi-agent analysis")
        
        # Detect bugs
        bugs = self.bug_detector.detect_bugs(code, language, error_msg)
        
        # Generate fixes
        fixes = self.fix_generator.generate_fixes(bugs, code, language)
        
        # Explain code
        explanation = self.explainer.explain_code(code, language)
        
        # Generate fixed code
        fixed_code = code
        for fix in fixes:
            fixed_code = fixed_code.replace(fix['original'], fix['fixed'])
        
        # Compare versions
        comparison = self.version_comparator.compare_versions(code, fixed_code)
        
        return {
            'timestamp': datetime.now().isoformat(),
            'language': language,
            'bugs_detected': len(bugs),
            'bugs': bugs,
            'fixes_available': len(fixes),
            'fixes': fixes,
            'explanation': explanation,
            'fixed_code': fixed_code,
            'version_comparison': comparison,
            'quality_improvement': self._calculate_quality_improvement(bugs)
        }
    
    def _calculate_quality_improvement(self, bugs: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Calculate potential code quality improvement"""
        high_severity = len([b for b in bugs if b.get('severity') == 'high'])
        medium_severity = len([b for b in bugs if b.get('severity') == 'medium'])
        low_severity = len([b for b in bugs if b.get('severity') == 'low'])
        
        improvement_score = (high_severity * 10 + medium_severity * 5 + low_severity * 2)
        
        return {
            'high_priority_fixes': high_severity,
            'medium_priority_fixes': medium_severity,
            'low_priority_fixes': low_severity,
            'potential_improvement': min(100, improvement_score)
        }
