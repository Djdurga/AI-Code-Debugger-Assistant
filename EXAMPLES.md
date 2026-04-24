# Example Usage of AI Code Debugger Assistant

This file demonstrates how to use the AI Code Debugger Assistant programmatically.

## 1. Using the Web Interface

### Debug Code
1. Navigate to the application URL
2. Click on "Debug" tab
3. Select language (Python, JavaScript, etc.)
4. Paste your code
5. Click "Debug Code"
6. Review errors and warnings

### Analyze Code
1. Click on "Analyze" tab
2. Paste your code
3. Click "Analyze Code"
4. View quality score, metrics, and complexity

### Format Code
1. Click on "Format" tab
2. Paste your code
3. Click "Format Code"
4. Copy the formatted code

### Get Fix Suggestions
1. Click on "Suggestions" tab
2. Paste error message
3. Optionally paste your code
4. Click "Get Fix Suggestions"

## 2. Using the REST API

### Example: Debugging Python Code

```python
import requests
import json

url = "http://localhost:5000/api/debug"

code = """
def calculate_sum(numbers):
    total = 0
    for num in numbers
        total += num
    return total
"""

payload = {
    "code": code,
    "language": "python"
}

response = requests.post(url, json=payload)
result = response.json()
print(json.dumps(result, indent=2))
```

**Response:**
```json
{
  "errors": [
    {
      "type": "SyntaxError",
      "message": "invalid syntax",
      "line": 4,
      "severity": "critical"
    }
  ],
  "warnings": [],
  "suggestions": [
    {
      "message": "Add docstrings to functions for better documentation",
      "type": "MissingDocstring",
      "severity": "warning"
    }
  ],
  "language": "python",
  "linesOfCode": 6
}
```

### Example: Analyzing Code Quality

```bash
curl -X POST http://localhost:5000/api/analyze \
  -H "Content-Type: application/json" \
  -d '{
    "code": "def hello():\n    print(\"Hello, World!\")",
    "language": "python"
  }'
```

**Response:**
```json
{
  "complexity": 1,
  "metrics": {
    "total_lines": 2,
    "code_lines": 2,
    "blank_lines": 0,
    "comment_lines": 0,
    "functions_count": 1,
    "classes_count": 0,
    "max_nesting_depth": 1,
    "average_line_length": 20.5
  },
  "quality_score": 95,
  "issues": [],
  "suggestions": []
}
```

### Example: Formatting JavaScript

```bash
curl -X POST http://localhost:5000/api/format \
  -H "Content-Type: application/json" \
  -d '{
    "code": "var x=5\nvar y=10\nconsole.log(x+y)",
    "language": "javascript"
  }'
```

### Example: Getting Fix Suggestions

```bash
curl -X POST http://localhost:5000/api/suggest-fix \
  -H "Content-Type: application/json" \
  -d '{
    "error": "NameError: name '"'"'x'"'"' is not defined",
    "code": "print(x)",
    "language": "python"
  }'
```

## 3. Common Use Cases

### Use Case 1: Quick Debug Check
- Paste code → Debug → Review errors → Fix code → Repeat

### Use Case 2: Code Review
- Analyze code quality
- Check complexity metrics
- Review suggestions
- Implement improvements

### Use Case 3: Learning
- Paste code with errors
- Get detailed error explanations
- View fix suggestions with examples
- Learn best practices

### Use Case 4: Code Cleanup
- Format existing code
- Check for style violations
- Improve code readability

## 4. Error Types Handled

### Python Errors
- **SyntaxError**: Invalid Python syntax
- **NameError**: Undefined variable
- **TypeError**: Wrong operation on type
- **IndexError**: Index out of range
- **KeyError**: Dictionary key not found
- **AttributeError**: Missing attribute

### JavaScript Errors
- **ReferenceError**: Undefined reference
- **TypeError**: Wrong operation on type
- **SyntaxError**: Invalid syntax
- **RangeError**: Invalid range

## 5. Tips for Best Results

### 1. Provide Complete Context
```python
# ✅ Good - includes full code
def process_data(items):
    result = []
    for item in items
        result.append(item * 2)
    return result

# ❌ Not helpful - snippet without context
total += num
```

### 2. Include Error Messages
```
# Debugging is easier when you provide the actual error message
NameError: name 'config' is not defined
  File "app.py", line 25, in main
    print(config.debug)
```

### 3. Specify Language Correctly
- Always select the correct language for accurate analysis
- Different languages have different syntax and conventions

### 4. Review Suggestions Carefully
- Not all suggestions apply to every project
- Use critical judgment on recommendations
- Consider your project's specific requirements

## 6. Performance Tips

- Keep code snippets under 1MB
- Analyze one file at a time
- Use the API for batch operations
- Cache results when possible

## 7. Advanced Scenarios

### Analyzing Multiple Functions
```python
code = """
def function1():
    pass

def function2():
    pass

def function3():
    pass
"""
```

### Checking for Common Mistakes
```javascript
// Variable naming
var myVar = 5;  // ⚠️ Should use const/let

// Loose equality
if (x == 5) {   // ⚠️ Should use ===
    ...
}

// Missing error handling
fetch('/api/data')  // ⚠️ Should add .catch()
```

### Refactoring Large Functions
```python
# Paste large function → Analyze → Review suggestions
# Split into smaller functions based on recommendations
```

## 8. Integration with IDEs

### VSCode Integration (Planned)
```json
{
  "command": "ai-debugger.debug",
  "title": "Debug with AI Assistant",
  "category": "AI Code Debugger"
}
```

### Command Line Usage (Future)
```bash
ai-debugger debug myfile.py
ai-debugger analyze myfile.py
ai-debugger format myfile.py
```

## Questions & Support

For more information:
- Check README.md for detailed documentation
- Review test cases for usage examples
- Open an issue for bugs or feature requests
