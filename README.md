# AI Code Debugger Assistant

## 🚀 Overview

The **AI Code Debugger Assistant** is a comprehensive web-based development tool designed to help developers debug, analyze, format, and optimize their code. It supports multiple programming languages and provides intelligent suggestions for fixing common programming errors.

### Features

#### Core Features
- **🐛 Code Debugging**: Detect syntax errors, runtime issues, and logical problems
- **📊 Code Analysis**: Get detailed metrics, complexity analysis, and quality scores
- **🎨 Code Formatting**: Automatically format code according to language standards
- **💡 Fix Suggestions**: AI-powered recommendations for fixing errors
- **🌍 Multi-Language Support**: Python, JavaScript, Java, C++, C#, Ruby, Go, Rust
- **⚡ Fast Processing**: Real-time code analysis and feedback
- **🎯 Quality Metrics**: Cyclomatic complexity, code metrics, and health scores

#### 🆕 Advanced Features (v2.0)
- **🚀 Sandbox Code Execution**: Run Python and JavaScript safely in isolated environment
- **🤖 Multi-Agent System**: Specialized agents for bug detection, fix generation, code explanation, and version comparison
- **✨ AI Integration**: OpenAI (GPT), Claude (Anthropic), and local AI with automatic fallback
- **🔄 Automatic Bug Fixing**: Generate fixes with before/after code comparison
- **📈 Version Comparison**: Track changes between original and fixed code
- **🎯 Code Explainer Agent**: Understand logic flow, complexity, and improvements
- **🛡️ Safe Execution**: 5-second timeout, pattern blocking, output limiting

---

## 📋 Project Structure

```
AI Code Debugger Assistant/
├── backend/                       # Python Flask backend
│   ├── app.py                    # Main Flask application with 9 API endpoints
│   ├── debugger.py               # Code debugging logic
│   ├── analyzer.py               # Code analysis module
│   ├── formatter.py              # Code formatting module
│   ├── sandbox.py                # 🆕 Safe code execution environment
│   ├── multi_agent.py            # 🆕 Multi-agent system (4 agents)
│   ├── ai_integration.py         # 🆕 AI provider integration (OpenAI, Claude, Local)
│   ├── requirements.txt          # Python dependencies
│   └── .env                      # Environment configuration
├── frontend/                      # Web UI
│   ├── index.html                # Main HTML file (7 tabs)
│   ├── styles.css                # Responsive styling
│   └── script.js                 # Client-side JavaScript (10+ functions)
├── tests/                        # Unit tests
│   └── test_debugger.py          # Test suite
├── README.md                     # Main documentation
├── ADVANCED_FEATURES.md          # 🆕 Advanced features guide
├── API_REFERENCE.md              # 🆕 Complete API documentation
├── AI_SETUP.md                   # 🆕 AI provider setup guide
└── .github/                      # GitHub configuration

```

---

## 🔧 Installation

### Prerequisites

- Python 3.8+
- Node.js (optional, for development)
- Modern web browser
- Git

### Backend Setup

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd "AI Code Debugger Assistant"
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   cd backend
   pip install -r requirements.txt
   ```
   
   Optional AI packages (for advanced AI features):
   ```bash
   pip install openai==0.27.8 anthropic==0.3.0
   ```

4. **Configure environment variables**
   - Edit `backend/.env` with your API keys:
   ```ini
   OPENAI_API_KEY=sk-your-openai-key (optional)
   CLAUDE_API_KEY=sk-ant-your-claude-key (optional)
   SANDBOX_TIMEOUT=5
   MAX_OUTPUT_SIZE=10000
   ```
   - See [AI_SETUP.md](AI_SETUP.md) for detailed setup

5. **Run the backend server**
   ```bash
   python app.py
   ```
   
   Server will start at `http://localhost:5000`

### Frontend Setup

1. **Navigate to frontend directory**
   ```bash
   cd frontend
   ```

2. **Open in browser**
   - Simply open `index.html` in your web browser
   - Or use a local server: `python -m http.server 8000`
   - Access at `http://localhost:8000`

---

## 📚 Usage

### Web Interface

1. **Select a Tool** from the navigation menu:
   - **Debug**: Find and fix code errors
   - **Analyze**: Get code quality metrics and insights
   - **Format**: Auto-format your code
   - **Suggestions**: Get fix recommendations for errors
   - **🆕 Run Code**: Execute Python/JavaScript safely in sandbox
   - **🆕 Multi-Agent**: Run all agents for comprehensive analysis
   - **🆕 AI Analysis**: Use OpenAI/Claude for advanced analysis

2. **Choose Programming Language** from the dropdown

3. **Paste Your Code** into the editor

4. **Click the Action Button** (Debug, Analyze, Run, etc.)

5. **Review Results** and apply suggestions

### API Endpoints (9 Total)

#### Original Endpoints (2)
```bash
GET /api/health                    # Health check
GET /api/languages                 # Supported languages
POST /api/debug                    # Debug code
POST /api/analyze                  # Analyze code
POST /api/format                   # Format code
POST /api/suggest-fix              # Get fix suggestions
```

#### 🆕 New Endpoints (7)
```bash
POST /api/run                      # Execute code in sandbox
POST /api/multi-agent-analysis     # Full multi-agent analysis
POST /api/detect-bugs              # Bug detection only
POST /api/generate-fixes           # Fix generation only
POST /api/explain-code             # Code explanation
POST /api/compare-versions         # Version comparison
POST /api/ai-analyze               # AI-powered analysis
GET  /api/ai-status                # Check AI providers status
```

See [API_REFERENCE.md](API_REFERENCE.md) for complete documentation.

---

## 💻 Examples

### Example 1: Debugging Python Code

**Input Code:**
```python
x = 5
print x  # Missing parentheses - Python 3 syntax error
```

**Output:**
```json
{
  "errors": [
    {
      "type": "SyntaxError",
      "message": "invalid syntax",
      "line": 2,
      "severity": "critical"
    }
  ],
  "warnings": [
    {
      "type": "MissingParentheses",
      "message": "print() requires parentheses in Python 3",
      "line": 2,
      "severity": "warning"
    }
  ]
}
```

### Example 2: Analyzing Code Quality

**Input Code:**
```python
def calculate_sum(numbers):
    total = 0
    for num in numbers:
        total += num
    return total
```

**Output:**
```json
{
  "quality_score": 95,
  "complexity": 2,
  "metrics": {
    "total_lines": 5,
    "code_lines": 5,
    "functions_count": 1,
    "max_nesting_depth": 2,
    "average_line_length": 12.4
  },
  "issues": [],
  "suggestions": []
}
```

### Example 3: Formatting JavaScript

**Input Code:**
```javascript
var x=5
var y=10
console.log(x+y)
```

**Output (Formatted):**
```javascript
const x = 5;
const y = 10;
console.log(x + y);
```

---

## 🧪 Testing

Run unit tests:

```bash
cd tests
python -m pytest test_debugger.py -v
```

Or:

```bash
python -m unittest test_debugger.py
```

### Test Coverage

- ✅ Code debugging for multiple languages
- ✅ Error detection and reporting
- ✅ Code analysis and metrics
- ✅ Code formatting
- ✅ Fix suggestions
- ✅ API endpoints

---

## 🎯 Supported Languages

| Language   | Version | Debugger | Analyzer | Formatter |
|-----------|---------|----------|----------|-----------|
| Python    | 3.9+    | ✅       | ✅       | ✅        |
| JavaScript| ES6+    | ✅       | ✅       | ✅        |
| Java      | 11+     | ⚠️       | ⚠️       | ✅        |
| C++       | C++17   | ⚠️       | ⚠️       | ⚠️        |
| C#        | .NET 5+ | ⚠️       | ⚠️       | ⚠️        |
| Ruby      | 3.0+    | ⚠️       | ⚠️       | ⚠️        |
| Go        | 1.16+   | ⚠️       | ⚠️       | ⚠️        |
| Rust      | 1.56+   | ⚠️       | ⚠️       | ⚠️        |

✅ = Full Support | ⚠️ = Basic Support

---

## 🚀 Deployment

### Local Deployment

1. Start backend server:
   ```bash
   cd backend
   python app.py
   ```

2. Serve frontend:
   ```bash
   cd frontend
   python -m http.server 8000
   ```

3. Open `http://localhost:8000` in browser

### Docker Deployment (Optional)

```bash
# Build Docker image
docker build -t ai-debugger .

# Run container
docker run -p 5000:5000 -p 8000:8000 ai-debugger
```

### Production Deployment

For production, consider:
- Using Gunicorn for Python server: `gunicorn app.py`
- Using Nginx as reverse proxy
- Setting `FLASK_ENV=production`
- Implementing proper error logging
- Adding authentication/authorization
- Enabling HTTPS/SSL

---

## 🔐 Security Considerations

- Input validation on all API endpoints
- Sanitization of code submissions
- Rate limiting recommended for production
- Environment variables for sensitive data
- CORS policy configured
- Input size limits to prevent DoS

---

## 📊 Performance

- Average response time: < 500ms
- Supports files up to 1MB
- Concurrent request handling
- Caching for repeated analyses

---

## 🐛 Known Limitations

- Basic AI suggestions (not using advanced ML models)
- Limited support for newer language features
- No multi-file project support yet
- No user account/persistence system
- Local file access not supported

---

## 🔮 Future Enhancements

- [ ] Real-time collaborative debugging
- [ ] Code refactoring suggestions
- [ ] Performance profiling
- [ ] Project-level analysis
- [ ] Git integration
- [ ] Browser extension
- [ ] IDE plugins (VSCode, JetBrains)
- [ ] Mobile app
- [ ] Custom AI model fine-tuning
- [ ] Advanced security scanning

---

## 📖 Documentation

### Quick Guides
- **[ADVANCED_FEATURES.md](ADVANCED_FEATURES.md)** - Complete guide to new features (sandbox, multi-agent, AI)
- **[API_REFERENCE.md](API_REFERENCE.md)** - Full API endpoint documentation with examples
- **[AI_SETUP.md](AI_SETUP.md)** - Step-by-step setup for OpenAI, Claude, and local AI

### Key Sections
- Getting started with sandbox execution
- Multi-agent system workflow
- AI provider configuration
- Troubleshooting guide
- Best practices
- Cost optimization tips

---

## 🤝 Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

---

## 👥 Author

**AI Code Debugger Assistant** - Built for developers by developers

---

## 📞 Support

For issues, questions, or suggestions:

- **GitHub Issues**: [Open an issue](https://github.com/yourusername/ai-code-debugger/issues)
- **Email**: support@example.com
- **Documentation**: Check README and inline code comments

---

## 🙏 Acknowledgments

- Python community for excellent libraries
- Flask framework
- All contributors and users

---

## 📈 Roadmap

### Version 1.0 (Current)
- Basic debugging and analysis
- Multi-language support
- Web UI

### Version 1.1 (Planned)
- Advanced code metrics
- Performance suggestions
- Code refactoring hints

### Version 2.0 (Future)
- AI-powered suggestions
- IDE integration
- Collaborative features

---

**Last Updated**: April 2024

Made with ❤️ for developers
