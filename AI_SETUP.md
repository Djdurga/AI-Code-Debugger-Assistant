# AI Integration Setup Guide

## Overview

Your AI Code Debugger Assistant supports multiple AI providers for advanced code analysis:

1. **OpenAI (GPT-3.5-turbo)** - Most capable
2. **Claude (Anthropic)** - High quality analysis
3. **Local AI** - No API key needed, pattern-based

---

## 🔑 API Key Setup

### Option 1: OpenAI Setup

#### Step 1: Create OpenAI Account
1. Go to https://platform.openai.com/signup
2. Sign up with email
3. Verify email
4. Agree to terms

#### Step 2: Get API Key
1. Visit https://platform.openai.com/api-keys
2. Click "Create new secret key"
3. Copy the key (it starts with `sk-`)
4. **Important:** Store it safely, you won't see it again

#### Step 3: Set Environment Variable

**macOS/Linux:**
```bash
export OPENAI_API_KEY=sk-your-key-here
```

**Windows:**
```bash
set OPENAI_API_KEY=sk-your-key-here
```

Or edit `.env` file in the `backend/` directory:
```
OPENAI_API_KEY=sk-your-key-here
```

#### Step 4: Verify Setup
```bash
cd backend
python -c "from ai_integration import AIManager; m = AIManager(); print(m.get_status())"
```

Expected output:
```
{
    'openai': {'available': True, 'status': 'Connected'}
}
```

---

### Option 2: Claude Setup

#### Step 1: Create Anthropic Account
1. Go to https://console.anthropic.com/
2. Sign up
3. Verify email

#### Step 2: Get API Key
1. Go to API Keys section
2. Create new API key
3. Copy the key (starts with `sk-ant-`)
4. Store it safely

#### Step 3: Set Environment Variable

**macOS/Linux:**
```bash
export CLAUDE_API_KEY=sk-ant-your-key-here
```

**Windows:**
```bash
set CLAUDE_API_KEY=sk-ant-your-key-here
```

Or edit `backend/.env`:
```
CLAUDE_API_KEY=sk-ant-your-key-here
```

#### Step 4: Verify Setup
```bash
cd backend
python -c "from ai_integration import AIManager; m = AIManager(); print(m.get_status())"
```

---

### Option 3: Use Local AI (No Setup)

Local AI is **always available** - no API key needed!

```bash
# It just works
curl -X GET http://localhost:5000/api/ai-status
```

Local AI Response:
```json
{
  "local": {
    "available": true,
    "status": "Ready",
    "note": "Pattern-based analysis, no API key needed"
  }
}
```

---

## 📋 Configuration File Setup

### Edit backend/.env

```bash
cd backend
nano .env
```

Add these keys:

```ini
# Flask Configuration
FLASK_ENV=development
FLASK_APP=app.py
PORT=5000
DEBUG=True

# AI Provider Keys (optional but recommended)
OPENAI_API_KEY=sk-your-openai-key
CLAUDE_API_KEY=sk-ant-your-claude-key

# Sandbox Configuration
SANDBOX_TIMEOUT=5
MAX_OUTPUT_SIZE=10000
```

### Environment Variable Priority

1. **Shell environment** (`export OPENAI_API_KEY=...`)
2. **.env file** (backend/.env)
3. **Default** (None - uses local AI)

---

## 💰 Pricing & Costs

### OpenAI

**Model:** GPT-3.5-turbo

**Pricing:**
- Input: $0.0005 per 1K tokens
- Output: $0.0015 per 1K tokens

**Typical Usage:**
- Small analysis (< 100 lines): ~$0.0001
- Medium analysis (100-500 lines): ~$0.0005
- Large analysis (> 500 lines): ~$0.001

**Estimate:** $1-5 per 1000 code analyses

**Set Usage Limits:**
1. Go to https://platform.openai.com/account/billing/limits
2. Set monthly budget limit
3. Set hard limit to prevent overages

### Claude

**Model:** Claude-2 / Claude-instant

**Pricing:**
- Input: $0.008 per 1K tokens
- Output: $0.024 per 1K tokens

**Estimate:** $5-20 per 1000 code analyses (higher than OpenAI)

### Local AI

**Cost:** Free
**Speed:** Fast (no API calls)
**Quality:** Good for pattern-based analysis

---

## 🚀 Testing Your Setup

### Test 1: Check Provider Status
```bash
curl -X GET http://localhost:5000/api/ai-status
```

### Test 2: Simple Analysis
```bash
curl -X POST http://localhost:5000/api/ai-analyze \
  -H "Content-Type: application/json" \
  -d '{
    "code": "x = 5\nprint(x)",
    "language": "python",
    "provider": "auto"
  }'
```

### Test 3: Specify Provider
```bash
# Test OpenAI
curl -X POST http://localhost:5000/api/ai-analyze \
  -H "Content-Type: application/json" \
  -d '{
    "code": "x = 5\nprint(x)",
    "language": "python",
    "provider": "openai"
  }'

# Test Claude
curl -X POST http://localhost:5000/api/ai-analyze \
  -H "Content-Type: application/json" \
  -d '{
    "code": "x = 5\nprint(x)",
    "language": "python",
    "provider": "claude"
  }'

# Test Local (always works)
curl -X POST http://localhost:5000/api/ai-analyze \
  -H "Content-Type: application/json" \
  -d '{
    "code": "x = 5\nprint(x)",
    "language": "python",
    "provider": "local"
  }'
```

---

## 🔍 Troubleshooting

### "API key not found"

**Problem:** Environment variable not set

**Solution:**
```bash
# Option 1: Set in terminal
export OPENAI_API_KEY=sk-...

# Option 2: Edit .env
# Add OPENAI_API_KEY=sk-... to backend/.env

# Option 3: Restart backend after changes
# The backend needs to reload environment
```

### "Invalid API key"

**Problem:** Key is incorrect or expired

**Solution:**
1. Go to provider's website
2. Regenerate/create new key
3. Update .env or environment variable
4. Restart backend

### "API rate limit exceeded"

**Problem:** Too many requests

**Solution:**
1. Wait a few minutes
2. Check usage at provider's dashboard
3. Upgrade API plan if needed
4. Use local AI as fallback

### "Connection timeout"

**Problem:** Internet connection issue

**Solution:**
1. Check internet connection
2. Use local AI (works offline)
3. Check API service status page
4. Restart backend server

### "Module not found: openai"

**Problem:** openai package not installed

**Solution:**
```bash
cd backend
pip install openai==0.27.8
```

---

## 🎯 Provider Selection Strategy

### Use OpenAI When:
- You need best quality analysis
- You have budget for API calls
- Analyzing complex code
- Want detailed explanations

### Use Claude When:
- You prefer Claude's analysis style
- You have Claude API access
- OpenAI is overloaded/expensive

### Use Local AI When:
- You need free analysis
- You're offline
- You're testing
- You want instant results
- You want to avoid API costs

### Recommended Setup:
```
Production: openai → claude → local
Testing: local (fast, free)
Development: local (then verify with openai)
```

---

## 📊 Monitoring & Logging

### Check API Usage

**OpenAI:**
1. Go to https://platform.openai.com/account/usage/overview
2. Check usage for current month
3. Monitor costs

**Claude:**
1. Go to https://console.anthropic.com/
2. Check usage dashboard
3. Monitor token consumption

### Enable Debug Logging

**Edit backend/app.py:**
```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

Or set environment variable:
```bash
export FLASK_DEBUG=True
```

### View Logs

```bash
# Check logs from running server
tail -f /tmp/debugger.log

# Or check console output
# The server prints logs to stdout
```

---

## 🔐 Security Best Practices

### ⚠️ Never commit API keys

```bash
# Add to .gitignore
echo ".env" >> .gitignore

# Verify it's not committed
git rm --cached .env
```

### Rotate API Keys Regularly

1. Go to provider's API key page
2. Delete old key
3. Create new key
4. Update .env
5. Restart backend

### Use Environment Variables in Production

**Never hardcode keys in code!**

Instead:
```python
import os
key = os.getenv('OPENAI_API_KEY')
```

### Limit API Key Permissions

**For OpenAI:**
1. Create separate keys for development/production
2. Use restricted API keys if available
3. Monitor usage regularly

---

## 🚀 Production Deployment

### Using Docker

```dockerfile
FROM python:3.9

WORKDIR /app

COPY backend/requirements.txt .
RUN pip install -r requirements.txt

COPY backend/ .

# Set environment variables
ENV FLASK_ENV=production
ENV OPENAI_API_KEY=${OPENAI_API_KEY}
ENV CLAUDE_API_KEY=${CLAUDE_API_KEY}

CMD ["python", "app.py"]
```

### Using Environment Manager

**Heroku:**
```bash
heroku config:set OPENAI_API_KEY=sk-...
heroku config:set CLAUDE_API_KEY=sk-ant-...
```

**AWS Lambda:**
```bash
aws lambda update-function-configuration \
  --function-name my-function \
  --environment Variables={OPENAI_API_KEY=sk-...}
```

---

## 💡 Cost Optimization Tips

### 1. Cache Results
```python
# Save analysis results to avoid re-analyzing same code
cache = {}
def analyze(code):
    if code in cache:
        return cache[code]
    result = ai_analyze(code)
    cache[code] = result
    return result
```

### 2. Use Batch Processing
```python
# Process multiple files efficiently
files = ['file1.py', 'file2.py', 'file3.py']
for file in files:
    analyze(file)  # Batches requests
```

### 3. Use Local AI for Rapid Iteration
```python
# During development, use local AI
response = requests.post(url, json={
    'provider': 'local'  # Free!
})
```

### 4. Set Usage Alerts
- OpenAI: Set budget limits
- Claude: Set email alerts
- Monitor dashboard weekly

### 5. Consider Hybrid Approach
```python
# Use local AI for initial filter
# Use GPT for complex cases only
bugs = detect_bugs_local(code)
if bugs.high_priority_count > 0:
    gpt_analysis = analyze_with_gpt(code)
```

---

## 📚 Additional Resources

- OpenAI Docs: https://platform.openai.com/docs
- Claude Docs: https://docs.anthropic.com
- API Keys Management: https://platform.openai.com/account/api-keys
- Usage Dashboard: https://platform.openai.com/account/usage

---

## ✅ Verification Checklist

- [ ] Created account on provider website
- [ ] Generated API key
- [ ] Set environment variable or .env
- [ ] Installed optional packages (`pip install -r requirements.txt`)
- [ ] Restarted backend server
- [ ] Tested `/api/ai-status` endpoint
- [ ] Ran test analysis with provider
- [ ] Verified costs (set budget limits)
- [ ] Added .env to .gitignore
- [ ] Documented setup for team

---

**Setup Complete! You're ready to use AI-powered code analysis!** 🎉

For support, check `ADVANCED_FEATURES.md` or `API_REFERENCE.md`
