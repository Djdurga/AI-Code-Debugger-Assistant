# Advanced Features Guide

## 🚀 New Features Overview

Your AI Code Debugger Assistant now includes advanced features:

### 1. **Sandbox Code Execution** 🚀
- Execute Python and JavaScript code safely in isolated environments
- 5-second timeout protection
- Output capture and error handling
- Safe execution with pattern blocking for dangerous operations

### 2. **Multi-Agent System** 🤖
- **Bug Detection Agent**: Identifies bugs and code issues
- **Fix Generation Agent**: Creates fixes for detected bugs
- **Code Explainer Agent**: Generates detailed code explanations
- **Version Comparison Agent**: Shows before/after code differences

### 3. **AI Integration** ✨
- OpenAI (GPT) support
- Claude (Anthropic) support
- Local AI fallback (no API key needed)
- Automatic provider selection

### 4. **Advanced Code Analysis**
- Multi-agent analysis combining all agents
- Quality improvement scoring
- Complexity assessment
- Logic flow analysis

---

## 📡 New API Endpoints

### Execute Code
```bash
POST /api/run
{
  "code": "print('Hello')",
  "language": "python"
}
```

### Multi-Agent Analysis
```bash
POST /api/multi-agent-analysis
{
  "code": "x = 5\nprint x",
  "language": "python",
  "error": "" (optional)
}
```

### Detect Bugs
```bash
POST /api/detect-bugs
{
  "code": "...",
  "language": "python"
}
```

### Generate Fixes
```bash
POST /api/generate-fixes
{
  "code": "...",
  "language": "python"
}
```

### Explain Code
```bash
POST /api/explain-code
{
  "code": "...",
  "language": "python",
  "use_ai": false
}
```

### Compare Versions
```bash
POST /api/compare-versions
{
  "original": "original code",
  "fixed": "fixed code"
}
```

### AI Analysis
```bash
POST /api/ai-analyze
{
  "code": "...",
  "language": "python",
  "provider": "auto|openai|claude|local"
}
```

### AI Status
```bash
GET /api/ai-status
```

---

## 🤖 Multi-Agent System

### Bug Detection Agent

Detects various types of bugs:

**Python Bugs:**
- Undefined variables
- Bare except clauses
- Mutable default arguments
- Type mismatches

**JavaScript Bugs:**
- Loose equality (==)
- Variable declaration issues (var)
- Missing semicolons
- Undefined references

### Fix Generation Agent

Generates specific fixes for each bug:
- Preserves original code logic
- Provides explanation for each fix
- Scores by severity
- Generates before/after comparison

### Code Explainer Agent

Provides comprehensive explanations:
- Function extraction
- Logic flow analysis
- Improvement suggestions
- Complexity scoring
- Maintainability assessment

### Version Comparison Agent

Tracks all changes:
- Line-by-line comparison
- Addition/removal/modification tracking
- Change summary
- Detailed diff

---

## ✨ AI Integration Setup

### OpenAI Setup

1. Get API key from https://platform.openai.com/api-keys
2. Set environment variable:
```bash
export OPENAI_API_KEY=sk-your-key-here
```
3. Or edit `.env`:
```
OPENAI_API_KEY=sk-your-key-here
```

### Claude Setup

1. Get API key from https://console.anthropic.com/
2. Set environment variable:
```bash
export CLAUDE_API_KEY=sk-ant-your-key-here
```
3. Or edit `.env`:
```
CLAUDE_API_KEY=sk-ant-your-key-here
```

### Local AI (No Setup Needed)

Local AI uses pattern-based analysis - no API key required. Perfect for:
- Testing
- Private/offline usage
- Development
- Budget-conscious deployment

---

## 🎯 Usage Examples

### Example 1: Sandbox Execution

**Request:**
```bash
curl -X POST http://localhost:5000/api/run \
  -H "Content-Type: application/json" \
  -d '{
    "code": "for i in range(5):\n    print(i)",
    "language": "python"
  }'
```

**Response:**
```json
{
  "success": true,
  "output": "0\n1\n2\n3\n4\n",
  "error": "",
  "execution_time": 0.5
}
```

### Example 2: Bug Detection

**Request:**
```bash
curl -X POST http://localhost:5000/api/detect-bugs \
  -H "Content-Type: application/json" \
  -d '{
    "code": "x = 5\nprint(y)",
    "language": "python"
  }'
```

**Response:**
```json
{
  "bugs_found": 1,
  "bugs": [
    {
      "type": "UndefinedVariable",
      "severity": "high",
      "line": 2,
      "message": "Variable 'y' may be undefined",
      "suggestion": "Define 'y' before use"
    }
  ]
}
```

### Example 3: Generate Fixes

**Request:**
```bash
curl -X POST http://localhost:5000/api/generate-fixes \
  -H "Content-Type: application/json" \
  -d '{
    "code": "x = 5\nprint(y)",
    "language": "python"
  }'
```

**Response:**
```json
{
  "fixes_available": 1,
  "fixes": [
    {
      "bug_type": "UndefinedVariable",
      "line": 1,
      "original": "print(y)",
      "fixed": "y = None\nprint(y)",
      "explanation": "Initialize y before use"
    }
  ],
  "fixed_code": "x = 5\ny = None\nprint(y)"
}
```

### Example 4: Multi-Agent Analysis

**Request:**
```bash
curl -X POST http://localhost:5000/api/multi-agent-analysis \
  -H "Content-Type: application/json" \
  -d '{
    "code": "def add(a, b):\n    return a + b",
    "language": "python"
  }'
```

**Response:**
```json
{
  "bugs_detected": 0,
  "bugs": [],
  "fixes_available": 0,
  "explanation": {
    "summary": "Code performs the following operations...",
    "functions": [{"name": "add", "parameters": "a, b"}],
    "complexity": {
      "cyclomatic_complexity": 1,
      "lines_of_code": 2,
      "difficulty": "Easy"
    }
  },
  "quality_improvement": {
    "high_priority_fixes": 0,
    "medium_priority_fixes": 0,
    "low_priority_fixes": 0
  }
}
```

### Example 5: AI Analysis

**Request:**
```bash
curl -X POST http://localhost:5000/api/ai-analyze \
  -H "Content-Type: application/json" \
  -d '{
    "code": "def fibonacci(n):\n    if n <= 1: return n\n    return fib(n-1) + fib(n-2)",
    "language": "python",
    "provider": "auto"
  }'
```

**Response (Local AI):**
```json
{
  "provider": "Local AI (Pattern-based)",
  "quality_score": 75,
  "patterns": ["Conditional logic", "Function definitions"],
  "complexity": "Moderate",
  "maintainability": "Maintainable"
}
```

---

## 🛡️ Sandbox Safety

### Blocked Operations
- `os.system()` - System command execution
- `subprocess` - Process spawning
- `eval()`, `exec()` - Code evaluation
- `__import__()` - Dynamic imports
- `open()` - File operations
- `input()` - Input operations

### Protections
- 5-second timeout
- 10KB output limit
- No file access
- No network access
- Memory sandbox isolation

### Safe Operations
- Math calculations
- String manipulation
- List/dict operations
- Basic I/O (print)
- Control flow (if/for/while)

---

## 📊 Quality Metrics

### Bug Severity Levels
- **High**: Security issues, crashes, runtime errors
- **Medium**: Bad practices, performance concerns
- **Low**: Style issues, minor improvements

### Quality Scoring
```
Quality = 100 - (high_bugs * 10 + medium_bugs * 5 + low_bugs * 2)
```

### Complexity Scoring
- **Easy**: 0-5 decision points
- **Moderate**: 5-10 decision points
- **Complex**: 10-20 decision points
- **Very Complex**: 20+ decision points

---

## 🔧 Configuration

### Environment Variables
```
# AI Providers
OPENAI_API_KEY=sk-...
CLAUDE_API_KEY=sk-ant-...

# Sandbox
SANDBOX_TIMEOUT=5
MAX_OUTPUT_SIZE=10000

# Server
FLASK_ENV=development
PORT=5000
```

### Advanced Configuration

Edit `backend/.env` to customize:

```bash
# Increase timeout for long-running code
SANDBOX_TIMEOUT=10

# Increase output capture
MAX_OUTPUT_SIZE=50000

# Use production mode
FLASK_ENV=production
```

---

## 💡 Best Practices

### 1. Code Execution
- Start with simple code
- Test locally first
- Watch for timeouts
- Check output limits

### 2. Bug Detection
- Run before deployment
- Fix high-severity bugs first
- Review suggestions
- Commit fixed code to git

### 3. AI Analysis
- Use for complex code review
- Compare multiple providers
- Review AI suggestions
- Don't blindly accept fixes

### 4. Testing Workflow
```
Write Code → Run (Sandbox) → Analyze (Multi-Agent) → Review (AI) → Fix → Test
```

---

## 🐛 Troubleshooting

### "Code execution timeout"
- Code may be in infinite loop
- Reduce dataset size
- Use simpler algorithm
- Check for blocking operations

### "AI provider not available"
- Check API key in .env
- Use local AI as fallback
- Check internet connection
- Verify API credentials

### "Bug detection not finding issues"
- Some bugs are patterns only detected by AI
- Enable AI analysis for better detection
- Check if syntax is valid
- Try multi-agent analysis

### "Sandbox execution blocked"
- Check for forbidden patterns
- Avoid file/network operations
- Use basic Python/JS features
- Check safety restrictions

---

## 🚀 Advanced Usage

### Batch Processing

Process multiple files:

```python
import requests

files = ['file1.py', 'file2.py', 'file3.py']

for filepath in files:
    with open(filepath) as f:
        code = f.read()
    
    response = requests.post(
        'http://localhost:5000/api/multi-agent-analysis',
        json={'code': code, 'language': 'python'}
    )
    
    print(f"{filepath}: {response.json()['quality_improvement']}")
```

### Custom Provider Selection

```bash
# Use specific provider
curl -X POST http://localhost:5000/api/ai-analyze \
  -H "Content-Type: application/json" \
  -d '{
    "code": "...",
    "language": "python",
    "provider": "openai"
  }'
```

### CI/CD Integration

```bash
#!/bin/bash
# Check code quality before commit

code=$(cat $1)

result=$(curl -s -X POST http://localhost:5000/api/multi-agent-analysis \
  -H "Content-Type: application/json" \
  -d "{\"code\": $code, \"language\": \"python\"}")

bugs=$(echo $result | jq '.bugs_detected')

if [ $bugs -gt 0 ]; then
    echo "Found $bugs bugs. Fix before committing."
    exit 1
fi

exit 0
```

---

## 📈 Performance Tips

1. **Local AI is fastest** - no API calls
2. **Cache results** - same code, same results
3. **Batch operations** - process in groups
4. **Async execution** - don't wait for results
5. **Increase timeout** for complex analysis

---

## 🔮 Future Enhancements

- [ ] Real-time collaboration
- [ ] Git integration
- [ ] IDE plugins
- [ ] Advanced ML models
- [ ] Custom rules engine
- [ ] Performance profiling
- [ ] Memory analysis
- [ ] Security scanning

---

**For more help, check README.md or GitHub issues!**
