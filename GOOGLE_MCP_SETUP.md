# Google MCP Tools Setup Guide

## Overview

TOPO-AGENT includes **3 MCP servers** for cloud integration:

1. **MCP AI** (Gemini) — Intelligent terrain analysis
2. **MCP Drive** (Google Drive) — Automatic cloud backup
3. **MCP Sheets** (Google Sheets) — Analysis history logging

---

## MCP Servers Summary

| MCP Server | Purpose | Tools | API Required |
|------------|---------|-------|--------------|
| MCP AI | AI analysis | analyze_terrain_boundaries()<br>generate_professional_report() | Gemini API key |
| MCP Drive | Cloud backup | upload_analysis_results() | Google OAuth2 |
| MCP Sheets | History logging | log_analysis() | Google OAuth2 |

---

## Quick Start (Simulation Mode)

**Works without any credentials:**

```bash
python main.py
```

Agent runs all 12 tools in simulation mode:
- ✅ All analysis features work
- ✅ Simulated Google Drive upload
- ✅ Simulated Google Sheets logging
- ✅ Perfect for testing/demo

---

## Setup Real Google Integration

### Step 1: Enable Google APIs

1. Go to: https://console.cloud.google.com/
2. Create new project: "TOPO-AGENT"
3. Enable APIs:
   - Google Drive API
   - Google Sheets API

### Step 2: Create OAuth Credentials

1. Navigate to: APIs & Services → Credentials
2. Click "Create Credentials" → "OAuth client ID"
3. Application type: "Desktop app"
4. Name: "TOPO-AGENT-Desktop"
5. Download JSON file

### Step 3: Save Credentials

```bash
# Save downloaded file as:
mv ~/Downloads/client_secret_*.json /home/saadf/Desktop/agent-topo/credentials.json

# Set environment variable:
export GOOGLE_CREDENTIALS_PATH=/home/saadf/Desktop/agent-topo/credentials.json
```

### Step 4: Create Google Sheet (for logging)

1. Create new spreadsheet: "TOPO-AGENT Analysis Log"
2. Rename first sheet to: "Analysis_Log"
3. Add headers (row 1):
   ```
   Timestamp | Terrain | Risk | Flat% | Medium% | Steep% | Min Alt | Max Alt | Mean Alt | Points | Constructible%
   ```
4. Copy spreadsheet ID from URL:
   ```
   https://docs.google.com/spreadsheets/d/SPREADSHEET_ID_HERE/edit
   ```
5. Set environment variable:
   ```bash
   export TOPO_AGENT_SHEET_ID='your-spreadsheet-id-here'
   ```

### Step 5: First Run (Authorization)

```bash
python main.py
```

- Browser will open for Google OAuth
- Grant permissions for Drive & Sheets
- Token saved to `token.json`
- Future runs won't require browser

---

## What Happens Autonomously

### Tool 11: Google Drive Upload

**Without credentials:**
```
⚠️  WARNING: No Google Drive credentials. Running in simulation mode.
uploaded_files: 7
folder_link: https://drive.google.com/simulated/folder/...
```

**With credentials:**
```
✅ MCP Drive Server initialized (Google Drive connected)
uploaded_files: 7
folder_link: https://drive.google.com/drive/folders/ABC123...
```

Agent creates folder:
```
TOPO_AGENT_Analysis_20260405_083854/
├── map.png
├── terrain_3d_interactive.html
├── terrain_3d.stl
├── boundary.geojson
├── terrain_analysis.csv
├── report.md
└── report_ai_enhanced.md
```

### Tool 12: Google Sheets Logging

**Without credentials:**
```
⚠️  WARNING: No Google Sheets credentials. Running in simulation mode.
total_logged: 1
sheet_link: https://docs.google.com/spreadsheets/d/simulated
```

**With credentials:**
```
✅ MCP Sheets Server initialized (Google Sheets connected)
updated_range: A2:K2
sheet_link: https://docs.google.com/spreadsheets/d/ABC123...
```

Agent appends row:
```
2026-04-05 08:38:54 | MIXED | medium | 57.0% | 26.7% | 16.3% | 50.0m | 53.6m | 51.2m | 200 | 70.3%
```

---

## For Hackathon Demo

### Showcase Points

**1. "Intégration Cloud Automatique"**
- Agent uploads files to Google Drive autonomously
- No manual file management
- Timestamped folders for organization

**2. "Base de Données Historique"**
- Every analysis logged to Google Sheets
- Searchable database over time
- Statistical tracking

**3. "Workflow 100% Autonome"**
```
User: Run analysis
  ↓
Agent: 
  ✓ Analyzes terrain (8 tools)
  ✓ AI enhancement (2 tools)
  ✓ Uploads to Drive (1 tool)
  ✓ Logs to Sheets (1 tool)
  ✓ Returns shareable links
```

**4. "MCP Architecture Professionnelle"**
- 3 separate MCP servers
- Clean API boundaries
- Modular and extensible

---

## Live Demo Script

```bash
# Terminal 1: Run agent
python main.py --csv data/terrain_dangerous*.csv

# Terminal 2: Show outputs
ls -lh output/

# Browser 1: Open Drive folder
# (copy link from agent output)

# Browser 2: Open Sheets
# (copy link from agent output)

# Show judges:
# ✅ Agent ran autonomously
# ✅ Files uploaded to Drive
# ✅ Row added to Sheets
# ✅ Shareable links generated
```

---

## Environment Variables Summary

```bash
# Gemini AI (Tool 9 & 10)
export GEMINI_API_KEY='your-gemini-key'

# Google Drive & Sheets (Tool 11 & 12)
export GOOGLE_CREDENTIALS_PATH='/path/to/credentials.json'
export TOPO_AGENT_SHEET_ID='your-spreadsheet-id'
```

**Or add to ~/.bashrc:**
```bash
echo "export GEMINI_API_KEY='...'" >> ~/.bashrc
echo "export GOOGLE_CREDENTIALS_PATH='...'" >> ~/.bashrc
echo "export TOPO_AGENT_SHEET_ID='...'" >> ~/.bashrc
source ~/.bashrc
```

---

## Troubleshooting

### "No Google Drive credentials"
- Normal if credentials.json not set
- Agent uses simulation mode
- Set GOOGLE_CREDENTIALS_PATH to enable

### "No Google Sheets credentials"
- Same as Drive (uses same credentials.json)
- Simulation mode works fine for testing

### OAuth Browser Not Opening
```bash
# Run in terminal with display
python main.py
# Follow link printed in console
```

### "Invalid spreadsheet ID"
- Check TOPO_AGENT_SHEET_ID is correct
- Verify sheet name is "Analysis_Log"
- Ensure headers are in row 1

---

## Architecture Diagram

```
┌─────────────────────────────────────┐
│     TOPO-AGENT (12 Tools)           │
└─────────────────────────────────────┘
              ↓
    ┌─────────┴─────────┐
    ↓                   ↓
[Traditional]      [MCP Servers]
Tools 1-8          Tools 9-12
                        ↓
              ┌─────────┼─────────┐
              ↓         ↓         ↓
          [MCP AI]  [MCP Drive] [MCP Sheets]
          Gemini    Google      Google
                    Drive       Sheets
```

---

## File Structure

```
topo-agent/
├── tools/
│   ├── mcp_ai.py          ← MCP AI Server (Gemini)
│   ├── mcp_drive.py       ← MCP Drive Server (Google Drive)
│   ├── mcp_sheets.py      ← MCP Sheets Server (Google Sheets)
│   ├── ai_boundary.py     ← Tool 9 (uses MCP AI)
│   ├── ai_reporter.py     ← Tool 10 (uses MCP AI)
│   ├── drive_uploader.py  ← Tool 11 (uses MCP Drive)
│   └── sheets_logger.py   ← Tool 12 (uses MCP Sheets)
├── credentials.json       ← Google OAuth (create this)
├── token.json             ← Auto-generated after first auth
└── set_api_key.sh         ← Gemini API helper
```

---

**Status**: ✅ Production-ready with 3 MCP servers

**Modes**: Simulation (no creds) + Real (with creds)

**Integration**: Google Drive + Google Sheets + Gemini AI
