# AI Features — Gemini Integration Guide

## Overview

TOPO-AGENT now includes **AI-powered analysis** via Google Gemini API (free tier).

Two tools are enhanced with AI:
- **Tool 9**: AI-Enhanced Boundary Detection (risk assessment)
- **Tool 10**: AI-Generated Professional Reports (natural language)

---

## Setup (2 minutes)

### 1. Get Free API Key

Visit: https://aistudio.google.com/app/apikey

- Click "Create API Key"
- Copy your key

### 2. Set Environment Variable

**Option A — Quick (current session only):**
```bash
export GEMINI_API_KEY='your-key-here'
```

**Option B — Permanent:**
```bash
# Add to ~/.bashrc or ~/.zshrc
echo "export GEMINI_API_KEY='your-key-here'" >> ~/.bashrc
source ~/.bashrc
```

**Option C — Helper Script:**
```bash
source set_api_key.sh your-key-here
```

### 3. Run Agent

```bash
python main.py --csv data/terrain_dangerous_*.csv
```

You'll see:
```
✅ MCP AI Server initialized with Gemini 2.0 Flash
```

---

## What AI Does

### Tool 9: AI Boundary Analysis

**Without API Key (Fallback):**
```
ai_risk_level: critical
ai_constructible_pct: 1.9
ai_recommendations: ['Analyse géotechnique recommandée', ...]
```

**With AI (Gemini):**
```
ai_risk_level: critical
ai_constructible_pct: 2.1
ai_recommendations: [
  'Zone 1 (plates): Construction immédiate possible avec fondations standard',
  'Zone 2 (modérées): Étude géotechnique obligatoire, fondations sur pieux',
  'Zone 3 (abruptes): Interdiction stricte, reforestation prioritaire'
]
ai_construction_zones: {
  immediate: "1.7% de surface en zones plates (< 5°), aptes à construction directe",
  conditional: "0.5% nécessitant renforcement structural selon DTU 13.12",
  prohibited: "97.8% classées zones à risque élevé (> 15°)"
}
professional_summary: "Terrain à risque critique présentant 97.8% de pentes dangereuses. 
                      Construction possible uniquement sur 2.2% de la surface totale."
```

### Tool 10: AI Report Generation

**Without API Key:** Template-based report (short)

**With AI:** Professional French report with:
- Executive summary
- Detailed terrain analysis
- Risk assessment with AI interpretation
- Construction recommendations by zone
- Compliance with Moroccan standards (ANCFCC)
- Professional conclusion

Example output: `output/report_ai_enhanced.md` (8-12 KB)

---

## MCP Architecture

```
┌─────────────────────────────────────────┐
│      TOPO-AGENT (Main Agent)            │
└─────────────────────────────────────────┘
              ↓
┌─────────────────────────────────────────┐
│   MCP Server (tools/mcp_ai.py)          │
│   • Gemini Client                       │
│   • Prompt Engineering                  │
│   • Response Parsing                    │
│   • Fallback Logic                      │
└─────────────────────────────────────────┘
              ↓
    ┌─────────┴─────────┐
    ↓                   ↓
[ai_boundary.py]   [ai_reporter.py]
Risk Assessment    Report Generator
```

**Key Features:**
- ✅ Clean separation via MCP protocol
- ✅ Automatic fallback when API unavailable
- ✅ Singleton pattern (one client shared)
- ✅ Error handling with graceful degradation

---

## Testing

### Test Without API Key (Fallback Mode)
```bash
# Should show: "⚠️  WARNING: No GEMINI_API_KEY found"
python main.py
```

### Test With API Key (AI Mode)
```bash
export GEMINI_API_KEY='your-key-here'
python main.py
# Should show: "✅ MCP AI Server initialized"
```

### Compare Outputs
```bash
# Fallback report: ~3 KB, template-based
cat output/report.md

# AI report: ~8-12 KB, natural language
cat output/report_ai_enhanced.md
```

---

## Costs

**Gemini 2.0 Flash (Free Tier):**
- 15 requests per minute
- 1 million tokens per day
- **100% FREE** for TOPO-AGENT usage

Average TOPO-AGENT run:
- Tool 9: ~500 tokens (boundary analysis)
- Tool 10: ~1500 tokens (report generation)
- **Total: ~2000 tokens per run**

You can run **500+ analyses per day** on free tier.

---

## Troubleshooting

### "No GEMINI_API_KEY found"
- Set environment variable: `export GEMINI_API_KEY='...'`
- Check with: `echo $GEMINI_API_KEY`

### "AI analysis failed"
- Check API key is valid
- Check internet connection
- Agent will automatically use fallback

### "google-genai not installed"
```bash
pip install google-genai
```

---

## Code Examples

### Use AI from Python

```python
from tools.mcp_ai import get_mcp_server

# Get MCP server (singleton)
mcp = get_mcp_server()

# AI boundary analysis
result = mcp.analyze_terrain_boundaries(
    slope_data={"flat_pct": 57, "steep_pct": 16},
    geometric_zones={"n_zones": 3}
)
print(result["ai_risk_level"])  # → "low"

# AI report generation
report = mcp.generate_professional_report(memory)
print(report)  # → Full markdown report
```

---

## For Competition

**Presentation Points:**

1. **"Nous utilisons l'IA générative (Gemini) pour l'analyse intelligente."**
   - Not just math — AI interprets terrain
   - Natural language recommendations
   - Professional French reports

2. **"Architecture MCP (Model Context Protocol)."**
   - Clean separation of concerns
   - AI as a service, not hardcoded
   - Easy to swap models

3. **"Robustesse avec fallback automatique."**
   - Works with or without API
   - Graceful degradation
   - Production-ready

---

## Future Extensions

Easy to add more AI tools via MCP:

```python
# Add to MCP server
def analyze_3d_terrain(self, dem_data):
    prompt = "Analyze 3D terrain patterns..."
    return self.client.generate(prompt)

# Add to TOOLS registry
{
    "name": "analyze_3d_ai",
    "key": "ai_3d",
    "fn": analyze_3d_terrain
}
```

---

**Status**: ✅ Production-ready with AI enhancement

**Models**: Gemini 2.0 Flash (free tier)

**Integration**: MCP protocol for clean architecture
