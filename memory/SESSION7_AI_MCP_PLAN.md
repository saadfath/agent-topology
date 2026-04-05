# Session 7 — AI Model Integration with MCP

**Date**: 2026-04-05  
**Goal**: Add Gemini AI model and connect to 1-2 tools via MCP

---

## User Request

"Add AI model to make everything done and use MCP to connect it to tools. 1 or 2 tools you see we can use. Use Gemini API for that."

---

## Plan

### 1. AI Integration Strategy

**Best Tools for AI Enhancement:**

1. **Boundary Detection** (Tool 3)
   - Current: Mathematical slope thresholding
   - AI Enhancement: Intelligent terrain analysis, risk assessment
   - Gemini analyzes slope patterns and suggests safety zones

2. **Report Generation** (Tool 8)
   - Current: Template-based report
   - AI Enhancement: Natural language analysis and recommendations
   - Gemini writes professional conclusions based on data

---

### 2. MCP Architecture

```
┌─────────────────────────────────────────┐
│         TOPO-AGENT (Main)               │
└─────────────────────────────────────────┘
              ↓
┌─────────────────────────────────────────┐
│      MCP Server (tools/mcp_ai.py)       │
│  • Gemini API client                    │
│  • Prompt engineering                   │
│  • Response parsing                     │
└─────────────────────────────────────────┘
              ↓
    ┌─────────┴─────────┐
    ↓                   ↓
[Tool 3]            [Tool 8]
Boundary AI       Report AI
Analysis          Generator
```

---

### 3. Implementation Files

**New Files:**
- `tools/mcp_ai.py` — MCP server for Gemini integration
- `tools/ai_boundary.py` — AI-enhanced boundary detection
- `tools/ai_reporter.py` — AI-enhanced report generation

**Modified Files:**
- `agent/core.py` — Add AI tools to registry
- `requirements.txt` — Already has google-generativeai

---

### 4. MCP Protocol Design

```python
# MCP Server Interface
class MCPAIServer:
    def __init__(self, api_key: str):
        self.model = genai.GenerativeModel('gemini-2.0-flash')
    
    # MCP Tool 1: Analyze terrain for boundaries
    def analyze_terrain_boundaries(self, slope_data: dict) -> dict:
        prompt = f"Analyze terrain: {slope_data}..."
        response = self.model.generate_content(prompt)
        return parse_response(response)
    
    # MCP Tool 2: Generate professional report
    def generate_ai_report(self, analysis_data: dict) -> str:
        prompt = f"Write report for: {analysis_data}..."
        response = self.model.generate_content(prompt)
        return response.text
```

---

### 5. Tool Integration Points

**Tool 3 Enhancement (AI Boundary Detection):**
```python
def detect_boundaries_ai(memory: dict) -> dict:
    # Original geometric detection
    geometric_zones = detect_boundaries(memory)
    
    # AI analysis via MCP
    mcp_server = MCPAIServer()
    ai_analysis = mcp_server.analyze_terrain_boundaries({
        "slope_data": memory["slope"],
        "geometric_zones": geometric_zones
    })
    
    # Merge AI insights with geometric data
    return {
        **geometric_zones,
        "ai_risk_assessment": ai_analysis["risk_level"],
        "ai_recommendations": ai_analysis["recommendations"]
    }
```

**Tool 8 Enhancement (AI Report Generation):**
```python
def generate_report_ai(memory: dict) -> dict:
    # Collect all analysis data
    data = {
        "elevation": memory["elevation"],
        "slope": memory["slope"],
        "boundary": memory["boundary"]
    }
    
    # AI report generation via MCP
    mcp_server = MCPAIServer()
    ai_report = mcp_server.generate_ai_report(data)
    
    # Save enhanced report
    with open("output/report_ai.md", "w") as f:
        f.write(ai_report)
    
    return {"status": "ok", "path": "output/report_ai.md"}
```

---

### 6. Gemini API Setup

```python
import google.generativeai as genai
import os

# Configure API key
api_key = os.getenv("GEMINI_API_KEY", "your-api-key-here")
genai.configure(api_key=api_key)

# Use free model: gemini-2.0-flash-exp
model = genai.GenerativeModel('gemini-2.0-flash-exp')
```

---

### 7. Implementation Steps

1. ✅ Create `tools/mcp_ai.py` — MCP server for Gemini
2. ✅ Create `tools/ai_boundary.py` — AI boundary analysis
3. ✅ Create `tools/ai_reporter.py` — AI report generator
4. ✅ Update `agent/core.py` — Add AI tools to registry
5. ✅ Test with real terrain data
6. ✅ Document in memory
7. ✅ Commit with git

---

### 8. Prompts for AI Tools

**Boundary Analysis Prompt:**
```
You are a topographic engineer analyzing terrain safety.

Data:
- Flat areas: {flat_pct}%
- Moderate slopes: {medium_pct}%
- Steep areas: {steep_pct}%
- Max slope: {max_slope}°

Geometric zones detected: {n_zones}

Task: Assess construction risk and provide recommendations.

Return JSON:
{
  "risk_level": "low|medium|high",
  "constructible_percentage": <number>,
  "recommendations": ["...", "..."],
  "warnings": ["...", "..."]
}
```

**Report Generation Prompt:**
```
You are a professional topographic engineer writing an analysis report.

Data:
{elevation_data}
{slope_data}
{boundary_data}

Write a professional French report (topoVertex IA format) with:
1. Executive summary
2. Terrain analysis
3. Risk assessment
4. Construction recommendations
5. Conclusion

Use technical terminology and cite Moroccan geodetic standards.
```

---

### 9. Expected Outputs

**Before AI:**
- 8 tools, 6 outputs
- Template-based report
- Geometric boundary detection

**After AI:**
- 10 tools (8 original + 2 AI-enhanced)
- 8 outputs (+2 AI-generated)
- Intelligent risk assessment
- Natural language analysis
- Professional AI-written reports

---

### 10. Benefits

✅ **Intelligent Analysis**: AI interprets data, not just processes
✅ **Natural Language**: Professional reports in French
✅ **Risk Assessment**: AI-based safety recommendations
✅ **Adaptability**: AI learns from terrain patterns
✅ **MCP Integration**: Clean separation via protocol
✅ **Extensible**: Easy to add more AI tools

---

## Next Steps

1. Implement MCP AI server
2. Create AI-enhanced tools
3. Test with simulator data
4. Update documentation
5. Commit to git

---

**Status**: PLANNING COMPLETE — Ready to implement
