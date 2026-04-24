# API Reference

## Base URL
```
http://localhost:5000/api
```

## Authentication
None required for local use. For production, add Bearer token to headers.

---

## Endpoints

### 1. Code Execution

#### Execute Code
```
POST /api/run
```

**Description:** Execute Python or JavaScript code safely in sandbox

**Request:**
```json
{
  "code": "print('Hello World')",
  "language": "python"
}
```

**Parameters:**
| Parameter | Type | Required | Values |
|-----------|------|----------|--------|
| code | string | Yes | Python or JavaScript code |
| language | string | Yes | `python`, `javascript` |

**Response:**
```json
{
  "success": true,
  "output": "Hello World\n",
  "error": "",
  "execution_time": 0.25
}
```

**Error Response:**
```json
{
  "success": false,
  "output": "",
  "error": "Execution timeout - code took too long",
  "execution_time": 5.0
}
```

**Status Codes:**
- `200 OK` - Code executed successfully
- `400 Bad Request` - Invalid code or language
- `500 Internal Server Error` - Server error

**Examples:**

Python:
```bash
curl -X POST http://localhost:5000/api/run \
  -H "Content-Type: application/json" \
  -d '{
    "code": "result = 2 + 2\nprint(result)",
    "language": "python"
  }'
```

JavaScript:
```bash
curl -X POST http://localhost:5000/api/run \
  -H "Content-Type: application/json" \
  -d '{
    "code": "console.log(\"Hello\" + \" World\")",
    "language": "javascript"
  }'
```

---

### 2. Bug Detection

#### Detect Bugs
```
POST /api/detect-bugs
```

**Description:** Identify bugs and issues in code

**Request:**
```json
{
  "code": "x = 5\nprint(y)",
  "language": "python"
}
```

**Parameters:**
| Parameter | Type | Required | Notes |
|-----------|------|----------|-------|
| code | string | Yes | Code to analyze |
| language | string | Yes | `python`, `javascript` |

**Response:**
```json
{
  "bugs_found": 1,
  "bugs": [
    {
      "type": "UndefinedVariable",
      "severity": "high",
      "line": 2,
      "column": 7,
      "message": "Variable 'y' is undefined",
      "suggestion": "Define 'y' before using it",
      "pattern": "print\\(([a-zA-Z_][a-zA-Z0-9_]*)\\)"
    }
  ],
  "summary": "Found 1 high-severity issue"
}
```

**Bug Types:**

Python:
- `UndefinedVariable` - Using undefined variable
- `BareExcept` - Bare except clause
- `MutableDefault` - Mutable default argument
- `InvalidSyntax` - Syntax error
- `TypeMismatch` - Type inconsistency

JavaScript:
- `LooseEquality` - Using == instead of ===
- `VarDeclaration` - Using var instead of const/let
- `MissingSemicolon` - Missing semicolon
- `UndefinedVariable` - Using undefined variable

**Severity Levels:**
- `high` - Critical issues (security, crashes)
- `medium` - Code quality issues
- `low` - Style/minor improvements

---

### 3. Fix Generation

#### Generate Fixes
```
POST /api/generate-fixes
```

**Description:** Generate fixes for detected bugs

**Request:**
```json
{
  "code": "x = 5\nprint(y)",
  "language": "python"
}
```

**Response:**
```json
{
  "fixes_available": 1,
  "fixes": [
    {
      "bug_type": "UndefinedVariable",
      "severity": "high",
      "line": 1,
      "original_line": "print(y)",
      "fixed_line": "y = 10\nprint(y)",
      "explanation": "Initialize variable 'y' before use",
      "confidence": 0.95
    }
  ],
  "fixed_code": "x = 5\ny = 10\nprint(y)",
  "total_fixes": 1,
  "quality_improvement": "+45%"
}
```

**Response Fields:**
| Field | Type | Description |
|-------|------|-------------|
| fixes_available | integer | Number of fixes generated |
| fixes | array | Array of fix objects |
| fixed_code | string | Complete fixed code |
| quality_improvement | string | Estimated quality change |

---

### 4. Code Explanation

#### Explain Code
```
POST /api/explain-code
```

**Description:** Generate detailed explanation of code

**Request:**
```json
{
  "code": "def factorial(n):\n    if n <= 1:\n        return 1\n    return n * factorial(n-1)",
  "language": "python",
  "use_ai": false
}
```

**Parameters:**
| Parameter | Type | Required | Default |
|-----------|------|----------|---------|
| code | string | Yes | - |
| language | string | Yes | `python`, `javascript` |
| use_ai | boolean | No | false |

**Response:**
```json
{
  "summary": "This code defines a recursive function that calculates...",
  "functions": [
    {
      "name": "factorial",
      "parameters": ["n"],
      "returns": "integer",
      "description": "Calculates factorial recursively"
    }
  ],
  "logic_flow": [
    "Check if n <= 1 (base case)",
    "If true, return 1",
    "Otherwise, return n * factorial(n-1)"
  ],
  "complexity": {
    "cyclomatic_complexity": 2,
    "lines_of_code": 4,
    "difficulty": "Easy to Moderate",
    "estimated_time_to_understand": "2-3 minutes"
  },
  "improvements": [
    {
      "suggestion": "Add docstring to function",
      "priority": "low",
      "benefit": "Better code documentation"
    }
  ]
}
```

---

### 5. Version Comparison

#### Compare Versions
```
POST /api/compare-versions
```

**Description:** Compare original and fixed code versions

**Request:**
```json
{
  "original": "x = 5\nprint(y)",
  "fixed": "x = 5\ny = 10\nprint(y)"
}
```

**Response:**
```json
{
  "total_changes": 1,
  "changes": [
    {
      "type": "addition",
      "line_number": 2,
      "content": "y = 10",
      "description": "Added line to define variable y"
    }
  ],
  "additions": 1,
  "deletions": 0,
  "modifications": 0,
  "diff": "--- original\n+++ fixed\n@@ -1,2 +1,3 @@\n x = 5\n+y = 10\n print(y)"
}
```

**Change Types:**
- `addition` - Line added
- `deletion` - Line removed
- `modification` - Line changed

---

### 6. Multi-Agent Analysis

#### Full Multi-Agent Analysis
```
POST /api/multi-agent-analysis
```

**Description:** Run all agents for comprehensive analysis

**Request:**
```json
{
  "code": "def add(a, b):\n    return a + b",
  "language": "python",
  "error": ""
}
```

**Parameters:**
| Parameter | Type | Required | Notes |
|-----------|------|----------|-------|
| code | string | Yes | Code to analyze |
| language | string | Yes | `python`, `javascript` |
| error | string | No | Execution error message |

**Response:**
```json
{
  "bugs_detected": 0,
  "bugs": [],
  "fixes_available": 0,
  "fixes": [],
  "explanation": {
    "summary": "Simple function that adds two parameters",
    "functions": [{"name": "add", "parameters": ["a", "b"]}],
    "complexity": {"cyclomatic_complexity": 1, "difficulty": "Easy"}
  },
  "quality_improvement": {
    "high_priority_fixes": 0,
    "medium_priority_fixes": 0,
    "low_priority_fixes": 0,
    "overall_quality_score": 95
  }
}
```

---

### 7. AI Analysis

#### AI-Powered Code Analysis
```
POST /api/ai-analyze
```

**Description:** Use AI providers for advanced analysis

**Request:**
```json
{
  "code": "def fibonacci(n):\n    if n <= 1:\n        return n\n    return fibonacci(n-1) + fibonacci(n-2)",
  "language": "python",
  "provider": "auto"
}
```

**Parameters:**
| Parameter | Type | Required | Values |
|-----------|------|----------|--------|
| code | string | Yes | Code to analyze |
| language | string | Yes | `python`, `javascript` |
| provider | string | No | `auto`, `openai`, `claude`, `local` |

**Response (with OpenAI):**
```json
{
  "provider": "openai",
  "model": "gpt-3.5-turbo",
  "quality_score": 72,
  "analysis": "This implementation uses recursive approach with exponential time complexity. Consider memoization for optimization.",
  "suggestions": [
    "Add memoization to cache results",
    "Consider iterative approach for better performance",
    "Add type hints for clarity"
  ],
  "estimated_performance": "O(2^n) - Very slow for large n"
}
```

**Response (with Claude):**
```json
{
  "provider": "claude",
  "model": "claude-2",
  "quality_score": 75,
  "analysis": "Good recursive implementation but not optimized.",
  "suggestions": [...]
}
```

**Response (with Local AI):**
```json
{
  "provider": "local",
  "quality_score": 70,
  "patterns": ["Recursion", "Conditional logic"],
  "complexity": "Moderate",
  "maintainability": "Good"
}
```

**Provider Priority:**
1. First tries specified provider
2. Falls back to next available
3. Finally uses Local AI (always available)

---

### 8. AI Status

#### Check AI Providers Status
```
GET /api/ai-status
```

**Description:** Check availability of AI providers

**Response:**
```json
{
  "openai": {
    "available": true,
    "model": "gpt-3.5-turbo",
    "status": "Connected"
  },
  "claude": {
    "available": true,
    "model": "claude-2",
    "status": "Connected"
  },
  "local": {
    "available": true,
    "status": "Ready",
    "note": "Pattern-based analysis, no API key needed"
  },
  "active_provider": "openai",
  "fallback_chain": ["openai", "claude", "local"]
}
```

**Status Values:**
- `Connected` - API credentials valid
- `Disconnected` - API unreachable
- `Invalid Key` - API key incorrect
- `Ready` - Local AI ready
- `Error` - Unknown error

---

## Request/Response Examples

### Complete Workflow Example

1. **Execute Code**
```bash
curl -X POST http://localhost:5000/api/run \
  -H "Content-Type: application/json" \
  -d '{
    "code": "x = 5\nprint(x)",
    "language": "python"
  }'
```

2. **Detect Bugs**
```bash
curl -X POST http://localhost:5000/api/detect-bugs \
  -H "Content-Type: application/json" \
  -d '{
    "code": "x = 5\nprint(y)",
    "language": "python"
  }'
```

3. **Generate Fixes**
```bash
curl -X POST http://localhost:5000/api/generate-fixes \
  -H "Content-Type: application/json" \
  -d '{
    "code": "x = 5\nprint(y)",
    "language": "python"
  }'
```

4. **Verify with Multi-Agent**
```bash
curl -X POST http://localhost:5000/api/multi-agent-analysis \
  -H "Content-Type: application/json" \
  -d '{
    "code": "x = 5\ny = 10\nprint(y)",
    "language": "python"
  }'
```

---

## Error Handling

### Common Error Responses

**Invalid Language:**
```json
{
  "error": "Language must be 'python' or 'javascript'",
  "code": 400
}
```

**Missing Code:**
```json
{
  "error": "Code field is required",
  "code": 400
}
```

**API Key Invalid:**
```json
{
  "error": "OpenAI API key invalid. Using fallback provider.",
  "provider": "local"
}
```

**Execution Timeout:**
```json
{
  "success": false,
  "error": "Execution timeout after 5 seconds",
  "code": 408
}
```

**Output Too Large:**
```json
{
  "success": false,
  "error": "Output exceeded maximum size (10000 bytes)",
  "output_size": 15000,
  "code": 413
}
```

---

## Rate Limiting

- **Local calls:** Unlimited
- **AI provider calls:** Based on API plan
- **Sandbox timeout:** 5 seconds per execution

---

## Code Examples

### Python Client
```python
import requests

BASE_URL = 'http://localhost:5000/api'

# Execute code
response = requests.post(f'{BASE_URL}/run', json={
    'code': 'print("Hello")',
    'language': 'python'
})
print(response.json())

# Detect bugs
response = requests.post(f'{BASE_URL}/detect-bugs', json={
    'code': 'x = 5\nprint(y)',
    'language': 'python'
})
print(response.json())

# Check AI status
response = requests.get(f'{BASE_URL}/ai-status')
print(response.json())
```

### JavaScript Client
```javascript
const BASE_URL = 'http://localhost:5000/api';

// Execute code
const response = await fetch(`${BASE_URL}/run`, {
    method: 'POST',
    headers: {'Content-Type': 'application/json'},
    body: JSON.stringify({
        code: 'console.log("Hello")',
        language: 'javascript'
    })
});
const data = await response.json();
console.log(data);
```

---

## Webhooks (Planned)

Future support for webhooks to receive notifications when analysis completes.

---

**Last Updated:** 2024
**Version:** 2.0
**Endpoint Count:** 8
