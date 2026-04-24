"""
AI Code Debugger Assistant - Main Flask Application
This module initializes and runs the Flask web server with API endpoints.
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
import logging
import os

from debugger import CodeDebugger
from analyzer import CodeAnalyzer
from formatter import CodeFormatter
from sandbox import CodeSandbox
from multi_agent import MultiAgentSystem
from ai_integration import AIManager

# Load environment variables
load_dotenv()

# Initialize Flask app
app = Flask(__name__)
CORS(app)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Initialize services
debugger = CodeDebugger()
analyzer = CodeAnalyzer()
formatter = CodeFormatter()
sandbox = CodeSandbox()
multi_agent = MultiAgentSystem()
ai_manager = AIManager()


@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'version': '1.0.0',
        'service': 'AI Code Debugger Assistant'
    }), 200


@app.route('/api/debug', methods=['POST'])
def debug_code():
    """
    Debug code endpoint
    Accepts code as input and returns debugging information
    """
    try:
        data = request.get_json()
        
        if not data or 'code' not in data:
            return jsonify({'error': 'Code is required'}), 400
        
        code = data['code']
        language = data.get('language', 'python')
        
        # Perform debugging
        result = debugger.debug(code, language)
        
        logger.info(f"Successfully debugged code in {language}")
        return jsonify(result), 200
        
    except Exception as e:
        logger.error(f"Error in debug_code: {str(e)}")
        return jsonify({'error': str(e)}), 500


@app.route('/api/analyze', methods=['POST'])
def analyze_code():
    """
    Analyze code endpoint
    Performs code quality analysis and returns suggestions
    """
    try:
        data = request.get_json()
        
        if not data or 'code' not in data:
            return jsonify({'error': 'Code is required'}), 400
        
        code = data['code']
        language = data.get('language', 'python')
        
        # Perform analysis
        result = analyzer.analyze(code, language)
        
        logger.info(f"Successfully analyzed code in {language}")
        return jsonify(result), 200
        
    except Exception as e:
        logger.error(f"Error in analyze_code: {str(e)}")
        return jsonify({'error': str(e)}), 500


@app.route('/api/format', methods=['POST'])
def format_code():
    """
    Format code endpoint
    Formats code according to language standards
    """
    try:
        data = request.get_json()
        
        if not data or 'code' not in data:
            return jsonify({'error': 'Code is required'}), 400
        
        code = data['code']
        language = data.get('language', 'python')
        
        # Format code
        result = formatter.format(code, language)
        
        logger.info(f"Successfully formatted code in {language}")
        return jsonify(result), 200
        
    except Exception as e:
        logger.error(f"Error in format_code: {str(e)}")
        return jsonify({'error': str(e)}), 500


@app.route('/api/suggest-fix', methods=['POST'])
def suggest_fix():
    """
    Suggest fix endpoint
    Analyzes errors and suggests fixes using AI
    """
    try:
        data = request.get_json()
        
        if not data or 'error' not in data:
            return jsonify({'error': 'Error message is required'}), 400
        
        error_msg = data['error']
        code = data.get('code', '')
        language = data.get('language', 'python')
        
        # Get AI suggestions
        result = debugger.suggest_fix(error_msg, code, language)
        
        logger.info(f"Successfully generated fix suggestions for {language}")
        return jsonify(result), 200
        
    except Exception as e:
        logger.error(f"Error in suggest_fix: {str(e)}")
        return jsonify({'error': str(e)}), 500


@app.route('/api/languages', methods=['GET'])
def supported_languages():
    """Get list of supported programming languages"""
    languages = {
        'supported': ['python', 'javascript', 'java', 'cpp', 'csharp', 'ruby', 'go', 'rust'],
        'details': {
            'python': {'version': '3.9+', 'icon': '🐍'},
            'javascript': {'version': 'ES6+', 'icon': '📜'},
            'java': {'version': '11+', 'icon': '☕'},
            'cpp': {'version': 'C++17', 'icon': '⚙️'},
            'csharp': {'version': '.NET 5+', 'icon': '🎯'},
            'ruby': {'version': '3.0+', 'icon': '💎'},
            'go': {'version': '1.16+', 'icon': '🔵'},
            'rust': {'version': '1.56+', 'icon': '🦀'}
        }
    }
    return jsonify(languages), 200


@app.route('/api/run', methods=['POST'])
def run_code():
    """
    Execute code in sandbox
    """
    try:
        data = request.get_json()
        
        if not data or 'code' not in data:
            return jsonify({'error': 'Code is required'}), 400
        
        code = data['code']
        language = data.get('language', 'python')
        
        # Execute code
        result = sandbox.execute(code, language)
        
        logger.info(f"Successfully executed {language} code")
        return jsonify(result), 200
        
    except Exception as e:
        logger.error(f"Error in run_code: {str(e)}")
        return jsonify({'error': str(e)}), 500


@app.route('/api/multi-agent-analysis', methods=['POST'])
def multi_agent_analysis():
    """
    Run complete multi-agent analysis (bugs, fixes, explanation, comparison)
    """
    try:
        data = request.get_json()
        
        if not data or 'code' not in data:
            return jsonify({'error': 'Code is required'}), 400
        
        code = data['code']
        language = data.get('language', 'python')
        error_msg = data.get('error', '')
        
        # Run multi-agent analysis
        result = multi_agent.analyze_code(code, language, error_msg)
        
        logger.info(f"Completed multi-agent analysis for {language}")
        return jsonify(result), 200
        
    except Exception as e:
        logger.error(f"Error in multi_agent_analysis: {str(e)}")
        return jsonify({'error': str(e)}), 500


@app.route('/api/detect-bugs', methods=['POST'])
def detect_bugs():
    """
    Detect bugs using specialized bug detection agent
    """
    try:
        data = request.get_json()
        
        if not data or 'code' not in data:
            return jsonify({'error': 'Code is required'}), 400
        
        code = data['code']
        language = data.get('language', 'python')
        
        bugs = multi_agent.bug_detector.detect_bugs(code, language)
        
        return jsonify({
            'bugs_found': len(bugs),
            'bugs': bugs,
            'language': language
        }), 200
        
    except Exception as e:
        logger.error(f"Error in detect_bugs: {str(e)}")
        return jsonify({'error': str(e)}), 500


@app.route('/api/generate-fixes', methods=['POST'])
def generate_fixes():
    """
    Generate fixes for detected bugs
    """
    try:
        data = request.get_json()
        
        if not data or 'code' not in data:
            return jsonify({'error': 'Code is required'}), 400
        
        code = data['code']
        language = data.get('language', 'python')
        
        # Detect bugs first
        bugs = multi_agent.bug_detector.detect_bugs(code, language)
        
        # Generate fixes
        fixes = multi_agent.fix_generator.generate_fixes(bugs, code, language)
        
        # Generate fixed code
        fixed_code = code
        for fix in fixes:
            fixed_code = fixed_code.replace(fix['original'], fix['fixed'])
        
        return jsonify({
            'fixes_available': len(fixes),
            'fixes': fixes,
            'fixed_code': fixed_code
        }), 200
        
    except Exception as e:
        logger.error(f"Error in generate_fixes: {str(e)}")
        return jsonify({'error': str(e)}), 500


@app.route('/api/explain-code', methods=['POST'])
def explain_code():
    """
    Get detailed code explanation
    """
    try:
        data = request.get_json()
        
        if not data or 'code' not in data:
            return jsonify({'error': 'Code is required'}), 400
        
        code = data['code']
        language = data.get('language', 'python')
        use_ai = data.get('use_ai', False)
        
        # Get explanation from explainer agent
        explanation = multi_agent.explainer.explain_code(code, language)
        
        # Add AI explanation if requested
        if use_ai:
            ai_explanation = ai_manager.explain_code(code)
            explanation['ai_explanation'] = ai_explanation
        
        return jsonify(explanation), 200
        
    except Exception as e:
        logger.error(f"Error in explain_code: {str(e)}")
        return jsonify({'error': str(e)}), 500


@app.route('/api/compare-versions', methods=['POST'])
def compare_versions():
    """
    Compare original and fixed code versions
    """
    try:
        data = request.get_json()
        
        if not data or 'original' not in data or 'fixed' not in data:
            return jsonify({'error': 'Both original and fixed code required'}), 400
        
        original = data['original']
        fixed = data['fixed']
        
        # Compare versions
        comparison = multi_agent.version_comparator.compare_versions(original, fixed)
        
        return jsonify(comparison), 200
        
    except Exception as e:
        logger.error(f"Error in compare_versions: {str(e)}")
        return jsonify({'error': str(e)}), 500


@app.route('/api/ai-analyze', methods=['POST'])
def ai_analyze():
    """
    Analyze code using AI providers
    """
    try:
        data = request.get_json()
        
        if not data or 'code' not in data:
            return jsonify({'error': 'Code is required'}), 400
        
        code = data['code']
        language = data.get('language', 'python')
        provider = data.get('provider', None)
        
        # Analyze with AI
        result = ai_manager.analyze_code(code, language, provider)
        
        return jsonify(result), 200
        
    except Exception as e:
        logger.error(f"Error in ai_analyze: {str(e)}")
        return jsonify({'error': str(e)}), 500


@app.route('/api/ai-status', methods=['GET'])
def ai_status():
    """
    Get status of AI providers
    """
    try:
        status = ai_manager.get_status()
        return jsonify(status), 200
    except Exception as e:
        logger.error(f"Error in ai_status: {str(e)}")
        return jsonify({'error': str(e)}), 500


@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({'error': 'Endpoint not found'}), 404


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    return jsonify({'error': 'Internal server error'}), 500


if __name__ == '__main__':
    # Get configuration from environment
    debug_mode = os.getenv('FLASK_ENV', 'development') == 'development'
    port = int(os.getenv('PORT', 5000))
    
    logger.info(f"Starting AI Code Debugger Assistant on port {port}")
    app.run(debug=debug_mode, port=port, host='0.0.0.0')
