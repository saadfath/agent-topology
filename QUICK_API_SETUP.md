# Quick API Setup Guide — Tools 9-12

## 🎯 Current Status

**Tools 9-12 work in SIMULATION MODE by default** (no APIs needed).

For **hackathon demo**, simulation mode is perfectly fine! The tools execute, show outputs, and demonstrate the agentic architecture.

For **REAL MODE** (actual AI + cloud integration), follow guides below.

---

## ⚡ FASTEST: Enable Tools 9-10 (Gemini AI)

**Time**: 30 seconds  
**Cost**: FREE forever

### Step 1: Get API Key
1. Visit: https://aistudio.google.com/app/apikey
2. Click "Create API Key"
3. Copy the key (looks like: `AIzaSy...`)

### Step 2: Set Environment Variable
```bash
cd /home/saadf/Desktop/agent-topo
source .venv/bin/activate

# Quick way (current session only)
export GEMINI_API_KEY='AIzaSy...'

# Or permanent way (add to ~/.bashrc)
echo "export GEMINI_API_KEY='AIzaSy...'" >> ~/.bashrc
```

### Step 3: Test
```bash
python test_tools_9_12.py
```

You'll see:
- ✅ Tool 9: Real AI risk assessment
- ✅ Tool 10: Custom French reports from Gemini

---

## 🔧 ADVANCED: Enable Tools 11-12 (Google Drive + Sheets)

**Time**: 10 minutes  
**Cost**: FREE (Google Cloud free tier)

### Step 1: Create Google Cloud Project
1. Go to: https://console.cloud.google.com/
2. Create project: "TOPO-AGENT"
3. Enable APIs:
   - Google Drive API
   - Google Sheets API

### Step 2: Create OAuth Credentials
1. Go to: APIs & Services → Credentials
2. Click "Create Credentials" → "OAuth client ID"
3. Application type: **Desktop app**
4. Name: "TOPO-AGENT-Desktop"
5. Download JSON file

### Step 3: Save Credentials
```bash
# Save downloaded file
mv ~/Downloads/client_secret_*.json /home/saadf/Desktop/agent-topo/credentials.json

# Set environment variable
export GOOGLE_CREDENTIALS_PATH="/home/saadf/Desktop/agent-topo/credentials.json"
```

### Step 4: Create Google Sheet
1. Go to: https://sheets.google.com/
2. Create new sheet: "TOPO-AGENT Analysis History"
3. Copy the Sheet ID from URL:
   ```
   https://docs.google.com/spreadsheets/d/[THIS_IS_THE_SHEET_ID]/edit
   ```
4. Set environment variable:
   ```bash
   export TOPO_AGENT_SHEET_ID='your-sheet-id-here'
   ```

### Step 5: First-Time Authentication
```bash
python test_tools_9_12.py
```

A browser window will open:
1. Sign in to your Google account
2. Click "Allow" for Drive and Sheets access
3. Token saved automatically to `token.json`

Now Tools 11-12 will:
- ✅ Upload files to Google Drive
- ✅ Log analyses to Google Sheets

---

## 🧪 Testing Tools 9-12

**Run the validator:**
```bash
cd /home/saadf/Desktop/agent-topo
source .venv/bin/activate
python test_tools_9_12.py
```

**Output shows:**
- ✅ or ⚠️ for each tool (real vs simulation)
- Actual test execution
- Quick setup commands

---

## 📊 What You'll See

### Simulation Mode (No APIs)
```
Tool 9: Risk level CRITICAL (generic fallback)
Tool 10: Template report in French
Tool 11: Fake Drive links (https://drive.google.com/SIMULATION-...)
Tool 12: Prints what would be logged
```

### Real Mode (With APIs)
```
Tool 9: "The terrain shows dangerous patterns at coordinates..."
Tool 10: Custom 500-word French analysis by Gemini
Tool 11: https://drive.google.com/drive/folders/1aBcD... (real link!)
Tool 12: New row in Google Sheet with timestamp
```

---

## 🎤 For Hackathon Demo

**Option A — Demo with Simulation** (recommended)
- No setup needed
- Shows complete agentic architecture
- Tools execute autonomously
- Judges see Think-Act-Observe loop

**Option B — Demo with Real AI** (impressive)
- Just add Gemini API key (30 seconds)
- Shows actual AI reasoning
- Better narrative for judges

**Option C — Full Cloud Demo** (advanced)
- All APIs configured
- Live cloud integration
- Most impressive but requires setup

---

## 🚀 Quick Commands

### Check Current Status
```bash
python test_tools_9_12.py
```

### Run Agent (Any Mode)
```bash
# Simulation mode (works always)
python main.py

# With Gemini AI
export GEMINI_API_KEY='your-key'
python main.py

# With Everything
export GEMINI_API_KEY='your-key'
export GOOGLE_CREDENTIALS_PATH='/path/to/credentials.json'
export TOPO_AGENT_SHEET_ID='your-sheet-id'
python main.py
```

### Web Dashboard
```bash
python server.py
# Open: http://localhost:8000
```

---

## ❓ FAQ

**Q: Do I need APIs for the hackathon?**  
A: No! Simulation mode demonstrates the agentic architecture perfectly.

**Q: Which API should I prioritize?**  
A: Gemini (Tools 9-10) — easiest to setup, big impact for demo.

**Q: What if I get errors?**  
A: Run `python test_tools_9_12.py` to diagnose. System falls back to simulation automatically.

**Q: Can I mix modes?**  
A: Yes! If you only set Gemini key, Tools 9-10 are real, Tools 11-12 simulate.

---

## 📝 Environment Variables Cheat Sheet

```bash
# Gemini AI (Tools 9-10)
export GEMINI_API_KEY='AIzaSy...'

# Google Drive + Sheets (Tools 11-12)
export GOOGLE_CREDENTIALS_PATH='/home/saadf/Desktop/agent-topo/credentials.json'
export TOPO_AGENT_SHEET_ID='1aBcDeFgHiJkLmNoPqRsTuVwXyZ'

# Check what's set
env | grep -E "(GEMINI|GOOGLE|TOPO)"
```

---

**Need help?** See detailed guides:
- `AI_FEATURES.md` — Gemini setup
- `GOOGLE_MCP_SETUP.md` — Google Cloud setup
