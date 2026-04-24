"""
AI Integration Module
Integrates with OpenAI, Claude, and other AI services for advanced suggestions
"""

import logging
import os
from typing import Dict, List, Any, Optional
import json

logger = logging.getLogger(__name__)


class AIProvider:
    """Base class for AI providers"""
    
    def __init__(self, api_key: str = ""):
        self.api_key = api_key or os.getenv('AI_API_KEY', '')
        self.available = bool(self.api_key)
    
    def analyze_code(self, code: str, language: str) -> Dict[str, Any]:
        raise NotImplementedError
    
    def explain_code(self, code: str) -> str:
        raise NotImplementedError
    
    def suggest_fixes(self, error: str, code: str) -> List[str]:
        raise NotImplementedError


class OpenAIProvider(AIProvider):
    """OpenAI API integration"""
    
    def __init__(self, api_key: str = ""):
        super().__init__(api_key)
        self.model = "gpt-3.5-turbo"
        self.provider_name = "OpenAI"
        
        if self.available:
            try:
                import openai
                openai.api_key = self.api_key
                self.client = openai
            except ImportError:
                logger.warning("OpenAI package not installed")
                self.available = False
    
    def analyze_code(self, code: str, language: str) -> Dict[str, Any]:
        """Analyze code using OpenAI"""
        if not self.available:
            return self._mock_analysis(code, language)
        
        try:
            prompt = f"""Analyze this {language} code and provide:
1. Potential bugs or issues
2. Code quality assessment
3. Performance suggestions
4. Security concerns
5. Best practices violations

Code:
```{language}
{code}
```

Provide detailed analysis."""
            
            # This is a placeholder - actual implementation would call OpenAI API
            response = {
                'provider': 'OpenAI',
                'analysis': 'AI analysis would be provided here with OpenAI API key',
                'quality_score': 0,
                'issues': [],
                'suggestions': []
            }
            
            return response
        
        except Exception as e:
            logger.error(f"OpenAI analysis failed: {str(e)}")
            return self._mock_analysis(code, language)
    
    def explain_code(self, code: str) -> str:
        """Explain code using OpenAI"""
        if not self.available:
            return "AI explanation requires API key"
        
        prompt = f"""Explain this code in simple terms:
```
{code}
```"""
        
        return "AI explanation would be provided here"
    
    def suggest_fixes(self, error: str, code: str) -> List[str]:
        """Suggest fixes using OpenAI"""
        if not self.available:
            return ["Set up OpenAI API key to get AI-powered fixes"]
        
        return ["AI-powered fix suggestion would appear here"]
    
    def _mock_analysis(self, code: str, language: str) -> Dict[str, Any]:
        """Provide mock analysis when API is not available"""
        return {
            'provider': 'OpenAI (Mock)',
            'status': 'API key not configured',
            'instructions': 'Set AI_API_KEY environment variable with your OpenAI API key',
            'message': 'For full AI-powered analysis, configure your OpenAI API key'
        }


class ClaudeProvider(AIProvider):
    """Claude API integration (via Anthropic)"""
    
    def __init__(self, api_key: str = ""):
        super().__init__(api_key)
        self.model = "claude-2"
        self.provider_name = "Claude"
        
        if self.available:
            try:
                import anthropic
                self.client = anthropic.Anthropic(api_key=self.api_key)
            except ImportError:
                logger.warning("Anthropic package not installed")
                self.available = False
    
    def analyze_code(self, code: str, language: str) -> Dict[str, Any]:
        """Analyze code using Claude"""
        if not self.available:
            return self._mock_analysis(code, language)
        
        try:
            prompt = f"""Please analyze this {language} code for:
1. Bugs and potential errors
2. Code quality issues
3. Performance optimizations
4. Security vulnerabilities
5. Best practices violations

Code to analyze:
```{language}
{code}
```

Provide specific recommendations for each category."""
            
            response = {
                'provider': 'Claude',
                'analysis': 'Claude analysis would be provided with API key',
                'recommendations': [],
                'quality_assessment': 'Pending API configuration'
            }
            
            return response
        
        except Exception as e:
            logger.error(f"Claude analysis failed: {str(e)}")
            return self._mock_analysis(code, language)
    
    def explain_code(self, code: str) -> str:
        """Explain code using Claude"""
        if not self.available:
            return "Claude explanation requires Anthropic API key"
        
        return "Claude-powered explanation"
    
    def suggest_fixes(self, error: str, code: str) -> List[str]:
        """Suggest fixes using Claude"""
        if not self.available:
            return ["Configure Anthropic API key for Claude-powered fixes"]
        
        return ["Claude-powered fix suggestion"]
    
    def _mock_analysis(self, code: str, language: str) -> Dict[str, Any]:
        """Provide mock analysis when API is not available"""
        return {
            'provider': 'Claude (Mock)',
            'status': 'API key not configured',
            'instructions': 'Set CLAUDE_API_KEY environment variable with your Anthropic API key',
            'message': 'Configure Claude API for advanced AI-powered code analysis'
        }


class LocalAIProvider(AIProvider):
    """Local AI model support (no API key needed)"""
    
    def __init__(self):
        super().__init__()
        self.provider_name = "Local AI"
        self.available = True  # Always available as fallback
    
    def analyze_code(self, code: str, language: str) -> Dict[str, Any]:
        """Local AI analysis (pattern-based)"""
        analysis = {
            'provider': 'Local AI (Pattern-based)',
            'quality_score': self._calculate_quality(code),
            'patterns': self._detect_patterns(code, language),
            'complexity': self._assess_complexity(code),
            'maintainability': self._assess_maintainability(code, language)
        }
        return analysis
    
    def explain_code(self, code: str) -> str:
        """Local code explanation"""
        lines = code.split('\n')
        explanation = f"Code Analysis:\n"
        explanation += f"- Total Lines: {len(lines)}\n"
        explanation += f"- Functions: {code.count('def ') + code.count('function ')}\n"
        explanation += f"- Loops: {code.count('for ') + code.count('while ')}\n"
        return explanation
    
    def suggest_fixes(self, error: str, code: str) -> List[str]:
        """Local fix suggestions"""
        suggestions = []
        
        if 'undefined' in error.lower() or 'not defined' in error.lower():
            suggestions.append("Check variable declaration and initialization")
        
        if 'type' in error.lower():
            suggestions.append("Verify data types and conversions")
        
        if 'index' in error.lower():
            suggestions.append("Check array/list bounds and indexing")
        
        return suggestions or ["Review error carefully and check documentation"]
    
    def _calculate_quality(self, code: str) -> int:
        """Calculate code quality score (0-100)"""
        score = 100
        
        if len(code.split('\n')) > 100:
            score -= 5
        if code.count('TODO') > 0:
            score -= 10
        if code.count('print(') > 5:
            score -= 5
        if code.count('except:') > 0:
            score -= 10
        
        return max(0, score)
    
    def _detect_patterns(self, code: str, language: str) -> List[str]:
        """Detect code patterns"""
        patterns = []
        
        if 'for ' in code:
            patterns.append('Iterative processing')
        if 'if ' in code and 'else' in code:
            patterns.append('Conditional logic')
        if 'def ' in code or 'function ' in code:
            patterns.append('Function definitions')
        if 'class ' in code:
            patterns.append('Object-oriented design')
        if 'async ' in code or 'await ' in code:
            patterns.append('Asynchronous operations')
        
        return patterns
    
    def _assess_complexity(self, code: str) -> str:
        """Assess code complexity"""
        complexity = 1
        complexity += code.count('if ')
        complexity += code.count('for ')
        complexity += code.count('while ')
        
        if complexity < 5:
            return 'Simple'
        elif complexity < 10:
            return 'Moderate'
        elif complexity < 20:
            return 'Complex'
        else:
            return 'Very Complex'
    
    def _assess_maintainability(self, code: str, language: str) -> str:
        """Assess code maintainability"""
        score = 100
        
        # Check for documentation
        if code.count('"""') == 0 and code.count('//') == 0:
            score -= 20
        
        # Check for long lines
        long_lines = len([l for l in code.split('\n') if len(l) > 100])
        score -= long_lines * 2
        
        # Check for meaningful names (heuristic)
        one_letter_vars = len([v for v in code.split() if len(v) == 1 and v.isalpha()])
        score -= one_letter_vars * 5
        
        if score >= 80:
            return 'Highly Maintainable'
        elif score >= 60:
            return 'Maintainable'
        elif score >= 40:
            return 'Somewhat Maintainable'
        else:
            return 'Difficult to Maintain'


class AIManager:
    """Manages multiple AI providers"""
    
    def __init__(self):
        self.providers: Dict[str, AIProvider] = {}
        self.setup_providers()
        self.primary_provider = self._get_best_available()
    
    def setup_providers(self):
        """Initialize all available providers"""
        # OpenAI
        openai_key = os.getenv('OPENAI_API_KEY', '')
        self.providers['openai'] = OpenAIProvider(openai_key)
        
        # Claude
        claude_key = os.getenv('CLAUDE_API_KEY', '')
        self.providers['claude'] = ClaudeProvider(claude_key)
        
        # Local AI (always available)
        self.providers['local'] = LocalAIProvider()
    
    def _get_best_available(self) -> str:
        """Get the best available provider"""
        for name, provider in self.providers.items():
            if provider.available and name != 'local':
                return name
        return 'local'
    
    def analyze_code(self, code: str, language: str, provider: Optional[str] = None) -> Dict[str, Any]:
        """Analyze code with best available provider"""
        provider_name = provider or self.primary_provider
        
        if provider_name not in self.providers:
            provider_name = 'local'
        
        return self.providers[provider_name].analyze_code(code, language)
    
    def explain_code(self, code: str, provider: Optional[str] = None) -> str:
        """Get code explanation"""
        provider_name = provider or self.primary_provider
        
        if provider_name not in self.providers:
            provider_name = 'local'
        
        return self.providers[provider_name].explain_code(code)
    
    def suggest_fixes(self, error: str, code: str, provider: Optional[str] = None) -> List[str]:
        """Get fix suggestions"""
        provider_name = provider or self.primary_provider
        
        if provider_name not in self.providers:
            provider_name = 'local'
        
        return self.providers[provider_name].suggest_fixes(error, code)
    
    def get_status(self) -> Dict[str, Any]:
        """Get status of all providers"""
        status = {
            'available_providers': [],
            'primary_provider': self.primary_provider,
            'providers': {}
        }
        
        for name, provider in self.providers.items():
            status['providers'][name] = {
                'available': provider.available,
                'name': provider.provider_name if hasattr(provider, 'provider_name') else name
            }
            if provider.available:
                status['available_providers'].append(name)
        
        return status
