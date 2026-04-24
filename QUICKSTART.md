# Quick Start Guide

Get your AI Code Debugger Assistant running in 5 minutes! 🚀

---

## ⚡ 5-Minute Setup

### Step 1: Clone or Download (30 seconds)
```bash
cd ~/Documents
# Files are already in place in: AI Code Debugger Assistant/
cd "AI Code Debugger Assistant"
```

### Step 2: Create Python Environment (1 minute)
```bash
python3 -m venv venv
source venv/bin/activate  # macOS/Linux
# For Windows: venv\Scripts\activate
```

### Step 3: Install Dependencies (2 minutes)
```bash
cd backend
pip install -r requirements.txt
```

**Optional - Add AI providers:**
```bash
pip install openai==0.27.8 anthropic==0.3.0
```

### Step 4: Start Backend (1 minute)
```bash
python app.py
```

Expected output:
```
* Running on http://localhost:5000
```

### Step 5: Open Frontend (30 seconds)
Open in browser:
```
file:///Users/durgarani/Documents/ai_project/AI\ Code\ Debugger\ Assistant/frontend/index.html
```

Or use a local server:
```bash
# In a new terminal
cd frontend
python -m http.server 8000
# Then open: http://localhost:8000
```

---

## 🎯 First Steps

### 1. Try Sandbox Execution
1. Go to **Run Code** tab
2. Select **Python**
3. Paste:
```python
print("Hello from Sandbox!")
for i in range(3):
    print(f"Count: {i}")
```
4. Click **Execute**
5. See output in real-time

### 2. Try Bug Detection
1. Go to **Multi-Agent** tab
2. Select **Detect Bugs**
3. Paste buggy code:
```python
x = 5
print(y)  # Bug: y is not defined
```
4. Click **Detect Bugs**
5. See bugs found with explanations

### 3. Try Auto-Fix
1. In **Multi-Agent** tab
2. Select **Generate Fixes**
3. Use same buggy code
4. Click **Generate Fixes**
5. See fixed code and explanations

### 4. Try AI Analysis (Optional)
1. Go to **AI Analysis** tab
2. Check AI Status (shows available providers)
3. Paste any code
4. Click **Analyze with AI**
5. Get AI-powered suggestions

---

## 🔑 Optional: Setup AI Providers

### To Use OpenAI (GPT-3.5)

1. Get API key from https://platform.openai.com/api-keys
2. Edit `backend/.env`:
```
OPENAI_API_KEY=sk-your-key-here
```
3. Restart backend server
4. AI Analysis will use GPT-3.5

### To Use Claude

1. Get API key from https://console.anthropic.com/
2. Edit `backend/.env`:
```
CLAUDE_API_KEY=sk-ant-your-key-here
```
3. Restart backend server
4. AI Analysis will use Claude

### Without API Keys

- ✅ Sandbox execution works
- ✅ Multi-agent analysis works
- ✅ Bug detection works
- ✅ Fix generation works
- ✅ Code explanation works
- ✅ AI Analysis uses Local AI (pattern-based)

---

## 📝 Common Tasks

### Run Python Code
```
Tab: Run Code → Language: Python → Paste Code → Execute
```

### Debug JavaScript
```
Tab: Multi-Agent → Language: JavaScript → Paste Code → Detect Bugs
```

### Compare Code Changes
```
Tab: Multi-Agent → Paste Original & Fixed Code → Compare Versions
```

### Get Code Explanation
```
Tab: Multi-Agent → Paste Code → Explain Code
```

### Use AI Analysis
```
Tab: AI Analysis → Check Status → Paste Code → Analyze with AI
```

---

## 🆘 Troubleshooting

### Backend won't start
```bash
# Check Python version
python3 --version  # Should be 3.9+

# Check if port 5000 is free
lsof -i :5000  # macOS/Linux
# If something else uses it:
# Kill it: kill -9 <PID>
# Or change PORT in .env
```

### Frontend not connecting
```bash
# Check if backend is running
curl http://localhost:5000/api/health
# Should return OK if running

# Try opening frontend with server
cd frontend
python -m http.server 8000
# Then visit http://localhost:8000
```

### Module not found errors
```bash
# Ensure virtual environment is active
source venv/bin/activate

# Reinstall requirements
pip install -r requirements.txt
```

### Timeout errors
- Code is taking too long (max 5 seconds)
- Increase timeout in `.env`: `SANDBOX_TIMEOUT=10`

---

## 📚 Next Steps

After getting familiar with basics:

1. **Read [ADVANCED_FEATURES.md](ADVANCED_FEATURES.md)**
   - Deep dive into all features
   - Code examples
   - Advanced workflows

2. **Check [API_REFERENCE.md](API_REFERENCE.md)**
   - All endpoints documented
   - Request/response examples
   - Error handling

3. **Setup [AI_SETUP.md](AI_SETUP.md)**
   - Configure AI providers
   - Cost optimization
   - Production deployment

---

## 💡 Pro Tips

### 1. Use Local AI for Testing
```
Fastest & Free. No API keys needed.
Tab: AI Analysis → Provider: Local
```

### 2. Cache Results
```
Same code = Same results.
No need to analyze twice.
```

### 3. Test in Sandbox First
```
Always test code safety before running.
Tab: Run Code → Check output
```

### 4. Use Multi-Agent for Full Analysis
```
Combines all agents in one call.
Gets bugs, fixes, explanations, comparisons all at once.
```

### 5. Batch Process Files
```python
# Process multiple files
for file in files:
    result = api_call(file)
    print(result)
```

---

## 🚀 Deployment Checklist

Before sharing with others:

- [ ] Backend running on production server
- [ ] Frontend hosted on web server
- [ ] AI API keys configured (if using)
- [ ] `.env` file has secrets (not in git)
- [ ] `.gitignore` includes `.env`
- [ ] CORS configured for production domain
- [ ] Error logging enabled
- [ ] Rate limiting considered
- [ ] HTTPS enabled
- [ ] Backups configured

---

## 📊 Feature Overview

| Feature | Where | Status |
|---------|-------|--------|
| Code Execution | Run Code Tab | ✅ Working |
| Bug Detection | Multi-Agent Tab | ✅ Working |
| Fix Generation | Multi-Agent Tab | ✅ Working |
| Code Explanation | Multi-Agent Tab | ✅ Working |
| Version Compare | Multi-Agent Tab | ✅ Working |
| AI Analysis | AI Analysis Tab | ✅ Working |
| Multiple Languages | All tabs | ✅ Python & JavaScript |
| OpenAI Integration | AI Analysis | ⚙️ Optional |
| Claude Integration | AI Analysis | ⚙️ Optional |
| Local AI | AI Analysis | ✅ Always Available |

---

## 🎓 Learning Resources

- **Sandbox Safety**: See section in [ADVANCED_FEATURES.md](ADVANCED_FEATURES.md)
- **Multi-Agent Architecture**: Explained in [ADVANCED_FEATURES.md](ADVANCED_FEATURES.md)
- **API Examples**: Complete in [API_REFERENCE.md](API_REFERENCE.md)
- **AI Setup Details**: Full guide in [AI_SETUP.md](AI_SETUP.md)

---

## 🆘 Need Help?

1. Check troubleshooting section above
2. Read relevant documentation file
3. Check frontend browser console for errors (F12)
4. Check backend terminal output

---

**You're all set! Start debugging with AI! 🎉**

Got questions? Check the full documentation files!
