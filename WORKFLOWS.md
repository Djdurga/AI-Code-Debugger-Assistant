# Example Workflows

Complete step-by-step examples for all features!

---

## Workflow 1: Simple Code Execution

### Goal: Run Python code safely

### Steps:

1. **Open the Application**
   - URL: `http://localhost:8000` or `file:///.../frontend/index.html`
   - You should see 7 tabs

2. **Click "Run Code" Tab**

3. **Select Language: Python**

4. **Paste Code:**
```python
# Calculate factorial
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n-1)

result = factorial(5)
print(f"Factorial of 5 is: {result}")
```

5. **Click "Execute Code"**

6. **Expected Output:**
```
Factorial of 5 is: 120
```

### What Happens:
- Code runs in isolated sandbox (5-second timeout)
- Output is captured and displayed
- Any errors are caught and shown
- Code cannot access files or network

---

## Workflow 2: Detect and Fix Bugs

### Goal: Find bugs and generate fixes automatically

### Steps:

1. **Open Application**
2. **Click "Multi-Agent" Tab**

3. **Paste Buggy Code:**
```python
def calculate_average(numbers):
    total = sum(numbers)
    average = total / len(numbers)
    return avg  # BUG: 'avg' not defined
```

4. **Click "Detect Bugs"**

5. **See Results:**
```json
{
  "bugs_found": 1,
  "bugs": [
    {
      "type": "UndefinedVariable",
      "severity": "high",
      "line": 4,
      "message": "Variable 'avg' is undefined",
      "suggestion": "Use 'average' instead"
    }
  ]
}
```

6. **Click "Generate Fixes"**

7. **See Fixed Code:**
```python
def calculate_average(numbers):
    total = sum(numbers)
    average = total / len(numbers)
    return average  # FIXED
```

### What Happened:
- Bug detection found undefined variable
- Fix generation provided corrected code
- Multiple severity levels detected
- Pattern-based analysis (no AI calls needed)

---

## Workflow 3: Comprehensive Code Analysis

### Goal: Analyze code from all angles at once

### Steps:

1. **Open Application**
2. **Click "Multi-Agent" Tab**

3. **Paste Code to Analyze:**
```python
def merge_sorted_arrays(arr1, arr2):
    """Merge two sorted arrays into one"""
    result = []
    i = j = 0
    
    while i < len(arr1) and j < len(arr2):
        if arr1[i] <= arr2[j]:
            result.append(arr1[i])
            i += 1
        else:
            result.append(arr2[j])
            j += 1
    
    result.extend(arr1[i:])
    result.extend(arr2[j:])
    return result
```

4. **Click "Full Multi-Agent Analysis"**

5. **Get Comprehensive Results:**

**Bugs Found:** 0

**Explanation:**
```
This code implements a merge algorithm to combine two sorted arrays.

Functions:
- merge_sorted_arrays: Combines two sorted input arrays

Logic Flow:
1. Initialize pointers at start of both arrays
2. Compare elements and add smaller one to result
3. Extend result with remaining elements
4. Return merged array

Complexity:
- Cyclomatic Complexity: 2
- Time Complexity: O(n + m)
- Space Complexity: O(n + m)
- Difficulty: Easy to Moderate
```

**Quality Improvement:**
- High priority fixes: 0
- Medium priority fixes: 0
- Low priority fixes: 0
- Overall quality score: 95/100

### What Happened:
- All 4 agents ran simultaneously
- Bug detection found no issues
- Code explainer analyzed logic
- Quality scored as excellent
- Complete overview in one view

---

## Workflow 4: AI-Powered Analysis

### Goal: Use OpenAI for advanced code review

### Prerequisites:
- OpenAI API key configured in `.env`
- Backend restarted

### Steps:

1. **Open Application**
2. **Click "AI Analysis" Tab**

3. **Check Provider Status**
   - Click "Check AI Status"
   - Should show: "OpenAI: Connected"

4. **Paste Code:**
```python
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

# Test
print(fibonacci(10))
```

5. **Select Provider: auto (tries OpenAI first)**

6. **Click "Analyze with AI"**

7. **Get AI Results:**
```json
{
  "provider": "openai",
  "quality_score": 72,
  "analysis": "This recursive implementation is correct but inefficient. 
              It recalculates the same values many times (exponential time complexity O(2^n)). 
              For n=10, it makes over 1000 function calls.",
  "suggestions": [
    "Use memoization to cache results",
    "Consider iterative approach with list",
    "Add input validation for negative numbers",
    "Add type hints for clarity"
  ],
  "performance_note": "Very slow for large n (> 20). Not suitable for production."
}
```

### What Happened:
- Code sent to OpenAI (GPT-3.5-turbo)
- AI analyzed algorithm complexity
- Identified performance issues
- Suggested specific improvements
- Provided quality score

---

## Workflow 5: Version Comparison

### Goal: See exact differences between code versions

### Steps:

1. **Open Application**
2. **Click "Multi-Agent" Tab**

3. **Enter Original Code:**
```python
def calculate_area(length, width):
    return length * width
```

4. **Enter Fixed/Improved Code:**
```python
def calculate_area(length, width):
    """Calculate area of rectangle
    
    Args:
        length: Length in meters
        width: Width in meters
    
    Returns:
        Area in square meters
    """
    if length <= 0 or width <= 0:
        raise ValueError("Dimensions must be positive")
    return length * width
```

5. **Click "Compare Versions"**

6. **See Detailed Diff:**
```
Changes: 8 additions, 0 deletions

Line 1: [ADDITION] """Calculate area of rectangle
Line 2: [ADDITION] 
Line 3: [ADDITION] Args:
Line 4: [ADDITION]     length: Length in meters
Line 5: [ADDITION]     width: Width in meters
Line 6: [ADDITION] 
Line 7: [ADDITION] Returns:
Line 8: [ADDITION]     Area in square meters
Line 9: [ADDITION] """
Line 10: [MODIFICATION] (validation added)

Diff Output:
--- original
+++ fixed
@@ -1,2 +1,10 @@
 def calculate_area(length, width):
+    """Calculate area of rectangle
+    ...
```

### What Happened:
- Line-by-line comparison generated
- Tracked additions, deletions, modifications
- Unified diff format shown
- Change summary provided

---

## Workflow 6: JavaScript Code Analysis

### Goal: Analyze and fix JavaScript code

### Steps:

1. **Open Application**
2. **Click "Multi-Agent" Tab**

3. **Select Language: JavaScript**

4. **Paste Code:**
```javascript
function calculateTotal(items) {
  var total = 0;
  for (var i = 0; i < items.length; i++) {
    total = total + items[i];
  }
  return total
}

calculateTotal([1, 2, 3, 4, 5]);
```

5. **Click "Detect Bugs"**

6. **Bugs Found:**
```json
{
  "bugs_found": 3,
  "bugs": [
    {
      "type": "VarDeclaration",
      "severity": "medium",
      "line": 2,
      "message": "Using 'var' instead of 'const'",
      "suggestion": "Use 'const' for better scoping"
    },
    {
      "type": "MissingSemicolon",
      "severity": "low",
      "line": 7,
      "message": "Missing semicolon after return statement",
      "suggestion": "Add semicolon for consistency"
    },
    {
      "type": "VarDeclaration",
      "severity": "medium",
      "line": 3,
      "message": "Using 'var' in loop",
      "suggestion": "Use 'let' or 'const' for better scoping"
    }
  ]
}
```

7. **Click "Generate Fixes"**

8. **Fixed Code:**
```javascript
function calculateTotal(items) {
  let total = 0;
  for (let i = 0; i < items.length; i++) {
    total = total + items[i];
  }
  return total;
}

calculateTotal([1, 2, 3, 4, 5]);
```

### What Happened:
- JavaScript-specific bugs detected
- Modern JS best practices identified
- Automatic fixes suggested
- Code quality improved

---

## Workflow 7: Full Development Cycle

### Goal: Complete workflow from buggy to production-ready code

### Time: ~10 minutes

### Steps:

**Phase 1: Write Initial Code**
```python
# Step 1: Write buggy code
def process_data(data):
    results = []
    for item in data:
        try:
            processed = item * 2
            results.append(processed)
        except:  # BUG: Bare except
            pass  # BUG: Silent failure
    return result  # BUG: Undefined variable
```

**Phase 2: Test in Sandbox**
- Tab: Run Code
- Click Execute
- See error: "name 'result' is not defined"

**Phase 3: Detect Issues**
- Tab: Multi-Agent
- Click Detect Bugs
- See 3 bugs identified

**Phase 4: Generate Fixes**
- Click Generate Fixes
- Review suggestions
- Copy fixed code:

```python
def process_data(data):
    results = []
    for item in data:
        try:
            processed = item * 2
            results.append(processed)
        except ValueError as e:
            logger.error(f"Processing error: {e}")
            continue
    return results  # FIXED
```

**Phase 5: Test Fixed Code**
- Tab: Run Code
- Paste fixed code
- Test with sample data:
```python
process_data([1, 2, 3, 4, 5])
# Output: [2, 4, 6, 8, 10]
```

**Phase 6: Get AI Review (Optional)**
- Tab: AI Analysis
- Paste fixed code
- Get improvement suggestions:
  - Add type hints
  - Add docstrings
  - Consider using `map()`
  - Add unit tests

**Phase 7: Final Production Code**
```python
from typing import List, Union

def process_data(data: List[Union[int, float]]) -> List[Union[int, float]]:
    """Process data by doubling each value.
    
    Args:
        data: List of numeric values
        
    Returns:
        List of processed values
        
    Raises:
        TypeError: If data is not iterable
    """
    results = []
    for item in data:
        try:
            processed = item * 2
            results.append(processed)
        except (ValueError, TypeError) as e:
            logger.warning(f"Skipping item: {e}")
            continue
    return results
```

### Result:
- ❌ Buggy code → ✅ Production-ready
- 3 bugs found and fixed
- Type hints added
- Documentation improved
- Error handling enhanced
- Quality score: 95/100

---

## Workflow 8: Batch Code Review

### Goal: Review multiple code files quickly

### Steps:

**Setup:**
```bash
# Create test files
cat > file1.py << 'EOF'
def add(a, b):
    return a + b
EOF

cat > file2.py << 'EOF'
def multiply(a, b):
    return a *b  # Bug: inconsistent spacing
EOF

cat > file3.py << 'EOF'
def divide(a, b):
    return a / b  # Bug: no zero check
EOF
```

**Batch Analysis (Using API):**
```python
import requests

files = ['file1.py', 'file2.py', 'file3.py']

for filepath in files:
    with open(filepath) as f:
        code = f.read()
    
    # Analyze
    response = requests.post(
        'http://localhost:5000/api/multi-agent-analysis',
        json={'code': code, 'language': 'python'}
    )
    
    result = response.json()
    print(f"\n{filepath}:")
    print(f"  Bugs: {result.get('bugs_detected', 0)}")
    print(f"  Quality: {result.get('quality_improvement', {}).get('overall_quality_score', 'N/A')}/100")
```

**Output:**
```
file1.py:
  Bugs: 0
  Quality: 95/100

file2.py:
  Bugs: 1
  Quality: 85/100

file3.py:
  Bugs: 1
  Quality: 80/100
```

---

## Workflow 9: Integration Testing

### Goal: Test all features work together

### Steps:

1. **Start Services**
   ```bash
   # Terminal 1: Backend
   cd backend && python app.py
   
   # Terminal 2: Frontend server
   cd frontend && python -m http.server 8000
   ```

2. **Test Each Tab**
   - ✅ Debug - Works
   - ✅ Analyze - Works
   - ✅ Format - Works
   - ✅ Suggestions - Works
   - ✅ Run Code - Works
   - ✅ Multi-Agent - Works
   - ✅ AI Analysis - Works

3. **Test API Directly**
   ```bash
   curl -X GET http://localhost:5000/api/health
   curl -X POST http://localhost:5000/api/run \
     -H "Content-Type: application/json" \
     -d '{"code":"print(42)","language":"python"}'
   curl -X GET http://localhost:5000/api/ai-status
   ```

4. **All Tests Pass** ✅

---

## Key Takeaways

1. **Sandbox Execution** - Safe code testing
2. **Multi-Agent** - Comprehensive analysis
3. **Bug Detection** - Automatic issue finding
4. **Fix Generation** - Automatic code improvement
5. **AI Analysis** - Advanced intelligence
6. **Version Comparison** - Change tracking
7. **Multi-Language** - Python & JavaScript

---

**Now try these workflows yourself!** 🎉

Start with Workflow 1, then explore others based on your needs.
