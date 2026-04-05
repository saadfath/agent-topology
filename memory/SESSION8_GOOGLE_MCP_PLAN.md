# Session 8 — Google MCP Tools Integration

**Date**: 2026-04-05  
**Goal**: Connect to Google services via MCP for hackathon showcase

---

## User Request

"Connect to Google tools to save results of every scan. Add 2 tools that help showcase agentic AI for hackathon."

---

## Selected MCP Tools

### Tool 11: Google Drive Upload
**Why:**
- Automatically backs up all analysis outputs
- Professional cloud storage
- Easy to demonstrate live
- Shows autonomous file management

**What it does:**
- Uploads map.png, reports, CSV to Google Drive
- Creates timestamped folders per analysis
- Returns shareable links
- No manual intervention needed

### Tool 12: Google Sheets Logging
**Why:**
- Tracks analysis history automatically
- Creates searchable database
- Shows data aggregation over time
- Perfect for hackathon demo

**What it does:**
- Logs every scan to spreadsheet
- Columns: timestamp, terrain_type, risk_level, slopes, altitude
- Auto-updates after each run
- Creates visualizations/charts

---

## MCP Architecture

```
┌─────────────────────────────────────────┐
│      TOPO-AGENT (Main Agent)            │
└─────────────────────────────────────────┘
              ↓
┌─────────────────────────────────────────┐
│    MCP Servers (3 total)                │
│                                          │
│  1. MCP AI (Gemini)                     │
│     • analyze_terrain_boundaries()      │
│     • generate_professional_report()    │
│                                          │
│  2. MCP Drive (Google Drive)            │
│     • upload_analysis_results()         │
│     • create_folder()                   │
│     • share_results()                   │
│                                          │
│  3. MCP Sheets (Google Sheets)          │
│     • log_analysis()                    │
│     • update_stats()                    │
│     • create_dashboard()                │
└─────────────────────────────────────────┘
```

---

## Implementation Plan

### 1. Install Google MCP SDK
```bash
pip install google-auth google-auth-oauthlib google-auth-httplib2
pip install google-api-python-client
```

### 2. Create MCP Drive Server
`tools/mcp_drive.py`:
- OAuth2 authentication
- Upload files to Drive
- Create folders with timestamps
- Return shareable links

### 3. Create MCP Sheets Server
`tools/mcp_sheets.py`:
- Append row to master spreadsheet
- Log: date, terrain, risk, slopes, altitude
- Auto-format and update charts

### 4. Create Agent Tools
`tools/drive_uploader.py`:
- Tool 11: Uploads all outputs to Drive

`tools/sheets_logger.py`:
- Tool 12: Logs analysis to Sheets

### 5. Update Agent Registry
Add Tool 11 & 12 to TOOLS in `agent/core.py`

---

## Showcase Benefits

**For Hackathon Judges:**

1. **"Intégration Cloud Automatique"**
   - Agent uploads results to Google Drive
   - No manual file management
   - Professional backup system

2. **"Base de Données Historique"**
   - Every scan logged to Google Sheets
   - Searchable analysis history
   - Automatic statistics

3. **"Workflow 100% Autonome"**
   - Run analysis → Files uploaded → Data logged
   - Zero human intervention
   - True agentic behavior

4. **"Démonstration en Direct"**
   - Show Google Drive folder updating live
   - Show Sheets row being added
   - Shareable links generated

---

## Demo Script

```bash
# Run analysis
python main.py --csv data/terrain_dangerous*.csv

# Agent autonomously:
# ✅ Analyzes terrain
# ✅ Generates 7 outputs
# ✅ Uploads to Google Drive
# ✅ Logs to Google Sheets
# ✅ Returns shareable links

# Show judges:
# 1. Google Drive folder (live update)
# 2. Google Sheets (new row added)
# 3. Agent did it all autonomously
```

---

## Status

Ready to implement with Google APIs.

