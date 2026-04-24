# 🚀 Getting Started - Step by Step

## ⏱️ Time to Complete: 5 Minutes

Follow these exact steps to get the AI Code Debugger Assistant running:

---

## STEP 1: Install Python Dependencies (2 minutes)

### macOS/Linux:
```bash
cd backend
pip install -r requirements.txt
```

### Windows:
```bash
cd backend
pip install -r requirements.txt
```

**What it installs:**
- Flask (web framework)
- Flask-CORS (cross-origin requests)
- python-dotenv (environment variables)
- requests (HTTP library)

**Expected output:**
```
Successfully installed Flask-2.3.2 Flask-CORS-4.0.0 ...
```

---

## STEP 2: Start the Backend Server (1 minute)

### Run the server:
```bash
python app.py
```

**Expected output:**
```
 * Serving Flask app 'app'
 * Debug mode: on
 * Running on http://0.0.0.0:5000
```

**✅ Leave this terminal open and running!**

---

## STEP 3: Open Frontend in New Terminal (1 minute)

### Open a NEW terminal window/tab:

```bash
# Navigate to project
cd "AI Code Debugger Assistant"

# Option A: Direct file open
open frontend/index.html

# Option B: Start local server
cd frontend
python -m http.server 8000
# Then open: http://localhost:8000
```

---

## STEP 4: Test the Application (1 minute)

### In your browser:

1. **You should see the AI Code Debugger Assistant interface**
   - Header with title
   - Navigation tabs (Debug, Analyze, Format, Suggestions)
   - Code editor area

2. **Click the "Debug" tab** (if not already selected)

3. **Select Language**: Python (default)

4. **Paste this test code**:
```python
x = 5
print x
```

5. **Click "Debug Code"** button

6. **Expected Result**:
```
❌ Errors Found
Line 2: 'print' requires parentheses in Python 3
```

---

## ✅ Success Checklist

- [x] Backend server is running on port 5000
- [x] Frontend is open in browser
- [x] You can see the UI
- [x] Debug detected the error
- [x] You're ready to use the app!

---

## 🎮 Try These Examples

### Example 1: Analyze Code Quality

1. Click **Analyze** tab
2. Paste:
```python
def add(a, b):
    """Add two numbers"""
    return a + b
```
3. Click **Analyze Code**
4. See quality score: ~95/100 ✅

### Example 2: Format Code

1. Click **Format** tab
2. Paste:
```javascript
var x=5
var y=10
```
3. Click **Format Code**
4. See formatted output with proper spacing

### Example 3: Get Fix Suggestions

1. Click **Suggestions** tab
2. Paste error: `NameError: name 'config' is not defined`
3. Click **Get Fix Suggestions**
4. See detailed fix recommendations

---

## 🔗 API Testing (Optional)

### Test in new terminal:

```bash
# Check if server is healthy
curl http://localhost:5000/api/health

# Expected response:
# {"status":"healthy","version":"1.0.0","service":"AI Code Debugger Assistant"}

# Test debug endpoint
curl -X POST http://localhost:5000/api/debug \
  -H "Content-Type: application/json" \
  -d '{"code":"print(\"hello\")","language":"python"}'
```

---

## 🛑 Troubleshooting

### Issue: "Connection refused"
**Solution:**
- Make sure backend server is running
- Check port 5000: `lsof -i :5000`
- Try different port: `PORT=3000 python app.py`

### Issue: "Module not found"
**Solution:**
```bash
# Reinstall dependencies
pip install -r requirements.txt

# Or use virtual environment
python -m venv venv
source venv/bin/activate  # macOS/Linux
pip install -r requirements.txt
```

### Issue: CORS errors
**Solution:**
- Already handled in code
- Clear browser cache
- Try incognito mode

### Issue: Port 8000 already in use
**Solution:**
```bash
cd frontend
python -m http.server 9000  # Use different port
# Open http://localhost:9000
```

---

## 📚 File Overview

### Backend Files (What They Do)

| File | Purpose | Lines |
|------|---------|-------|
| `app.py` | Main Flask app, routes, API endpoints | 180 |
| `debugger.py` | Error detection, fix suggestions | 250 |
| `analyzer.py` | Code metrics, quality analysis | 200 |
| `formatter.py` | Code formatting by language | 150 |
| `requirements.txt` | Python dependencies | 4 |
| `.env` | Configuration variables | 4 |

### Frontend Files (What They Do)

| File | Purpose | Lines |
|------|---------|-------|
| `index.html` | UI structure, forms, tabs | 150 |
| `styles.css` | Modern, responsive styling | 450 |
| `script.js` | API calls, interactions | 400 |

### Documentation

| File | Purpose |
|------|---------|
| `README.md` | Full project documentation |
| `QUICK_START.md` | This file |
| `EXAMPLES.md` | Usage examples |
| `PROJECT_SUMMARY.md` | Project overview |

---

## 💡 Tips & Tricks

### 1. Copy Formatted Code
- After formatting, click "📋 Copy Formatted Code"
- Code is copied to clipboard

### 2. Check Quality Score
- Higher score = better code quality
- Green = good, Yellow = okay, Red = needs work

### 3. Change Language
- Each tab has language dropdown
- Supports 8 languages

### 4. Look at Metrics
- Analyze tab shows detailed metrics:
  - Total lines
  - Functions count
  - Complexity score
  - Nesting depth

### 5. Save Results
- Select results → copy → paste into notes
- Or screenshot the results

---

## 🎯 Common Tasks

### Debug My Code
1. Select language
2. Paste code
3. Click Debug Code
4. Review errors and warnings

### Check Code Quality
1. Click Analyze tab
2. Paste code
3. Check quality score
4. Review suggestions

### Format Code
1. Click Format tab
2. Paste code
3. Copy formatted version
4. Use in your project

### Fix An Error
1. Click Suggestions tab
2. Paste error message
3. Optionally paste your code
4. Get fix recommendations

---

## 📱 Mobile/Responsive

- Open on phone/tablet
- UI automatically adjusts
- All features work on mobile
- Tap instead of click

---

## 🔐 Security Notes

- Code is analyzed locally
- No data is stored
- No external API calls
- Safe for private code
- Runs on your machine

---

## ⚙️ Configuration

### Change port:
```bash
PORT=3000 python app.py
```

### Change environment:
```bash
FLASK_ENV=production python app.py
```

### Edit settings:
- Edit `backend/.env` file
- Change `PORT`, `DEBUG`, etc.
- Restart server

---

## 📊 Project Stats

- **Language**: Python (backend) + JavaScript (frontend)
- **Framework**: Flask
- **Supported Languages**: 8
- **API Endpoints**: 6
- **Lines of Code**: 1000+
- **Documentation**: 4 files
- **Test Cases**: 8+

---

## 🎓 What You're Learning

By exploring this project:
- ✅ How REST APIs work
- ✅ Frontend-backend communication
- ✅ Code analysis techniques
- ✅ Error handling patterns
- ✅ Web UI design
- ✅ Python/JavaScript integration

---

## 🚀 Next Steps

### After getting it running:

1. **Explore the code**
   - Read `backend/app.py`
   - Review `frontend/script.js`
   - Check test cases

2. **Try all features**
   - Debug different languages
   - Analyze various code samples
   - Format different code styles

3. **Customize it**
   - Add new languages
   - Modify styling
   - Add more analysis features

4. **Deploy it**
   - Push to GitHub
   - Deploy to Heroku
   - Share with others

---

## 📞 Need Help?

### Check these files:
1. **QUICK_START.md** - This file (general setup)
2. **README.md** - Full documentation
3. **EXAMPLES.md** - Code examples
4. **PROJECT_SUMMARY.md** - Project overview

### Common questions:
- **Q: How do I change the port?**  
  A: `PORT=3000 python app.py`

- **Q: Where are the error messages from?**  
  A: Generated by code analysis engines in `debugger.py`

- **Q: Can I use this without internet?**  
  A: Yes! Everything runs locally

- **Q: How do I add a new language?**  
  A: Add methods in `debugger.py`, `analyzer.py`, `formatter.py`

---

## ✨ You're All Set!

You now have a fully functional **AI Code Debugger Assistant**!

### What you can do now:
✅ Debug code in 8 languages
✅ Analyze code quality
✅ Format code automatically
✅ Get fix suggestions
✅ View detailed metrics
✅ Share results

---

**Happy coding! 🎉**

*For detailed information, see README.md*
*For API usage, see EXAMPLES.md*
*For project info, see PROJECT_SUMMARY.md*
