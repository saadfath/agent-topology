# 🎯 TOPO-AGENT — Quick Reference & Key Insights

## Project Identity Card

| Attribute | Value |
|-----------|-------|
| **Name** | TOPO-AGENT |
| **Type** | Autonomous AI Agent (Pure Software) |
| **Domain** | Topographic Analysis & Geospatial Intelligence |
| **Language** | Python 3.10+ |
| **Architecture** | Agentic Loop (Reason → Act → Remember) |
| **Challenge** | ENSET Challenge 2026 |
| **Dependencies** | NumPy, SciPy, Matplotlib, Shapely |

---

## What Makes This "Agentic"?

### Traditional Script vs. AI Agent

**❌ Traditional Script:**
```
Step 1: Load data
Step 2: Process data
Step 3: Generate output
Step 4: Exit
```
→ Fixed sequence, no decision-making

**✅ AI Agent (TOPO-AGENT):**
```
while not complete:
    What's missing? → reason()
    Do that thing → execute_tool()
    Remember result → update_memory()
```
→ Self-directed, autonomous, goal-driven

### The Intelligence

**Location:** `agent/core.py` → `reason()` method

```python
def reason(self) -> dict | None:
    for tool in TOOLS:
        if not self.memory.has(tool["key"]):
            return tool  # "I need to do this next"
    return None  # "I'm done!"
```

**Why this matters:**
- Agent decides its own execution path
- No hardcoded script
- Could be extended with complex decision trees
- Foundation for more sophisticated AI agents

---

## Tool Ecosystem

```
Input: CSV or None
         ↓
    ┌────────────────────────────┐
    │ AUTONOMOUS AGENT LOOP      │
    └────────────────────────────┘
         ↓
    [5 Specialized Tools]
         ↓
    Output: 3 Files
```

### The 5 Tools

| # | Tool | Input | Output | Side Effect |
|---|------|-------|--------|-------------|
| 1 | **Point Cloud** | CSV path? | Stats | `/tmp/xyz.npy` |
| 2 | **Slope Classify** | xyz.npy | Percentages | `/tmp/{dem,slope}.npy` |
| 3 | **Boundary Detect** | slope.npy | Zone count | `output/boundary.geojson` |
| 4 | **Map Render** | dem+slope | Status | `output/map.png` |
| 5 | **Report Generate** | All memory | Status | `output/report.md` |

### Tool Communication

**Not this:** Tool 1 → Tool 2 → Tool 3 (direct chain)  
**But this:** Tool → Memory ← Tool (shared state)

**Why?** Enables:
- Any tool can access any previous result
- Tools remain independent (no coupling)
- Easy to add new tools without modifying existing ones

---

## Data Flow

```
┌──────────────────┐
│ user provides    │
│ CSV or nothing   │
└────────┬─────────┘
         │
         ↓
┌────────────────────────────────┐
│ Tool 1: Generate Point Cloud   │
│ Output: 2000 (X,Y,Z) points    │
│ Save: /tmp/xyz.npy             │
└────────┬───────────────────────┘
         │
         ↓
┌────────────────────────────────┐
│ Tool 2: Classify Slope         │
│ Input: xyz.npy                 │
│ Process: Interpolate 200×200   │
│          grid, compute slopes  │
│ Output: flat/medium/steep %    │
│ Save: /tmp/dem.npy             │
│       /tmp/slope.npy           │
└────────┬───────────────────────┘
         │
         ↓
┌────────────────────────────────┐
│ Tool 3: Detect Boundaries      │
│ Input: slope.npy               │
│ Process: Contour at 15°        │
│ Output: Polygons               │
│ Save: output/boundary.geojson  │
└────────┬───────────────────────┘
         │
         ↓
┌────────────────────────────────┐
│ Tool 4: Render Map             │
│ Input: dem.npy + slope.npy     │
│ Process: 4-panel viz           │
│ Save: output/map.png           │
└────────┬───────────────────────┘
         │
         ↓
┌────────────────────────────────┐
│ Tool 5: Generate Report        │
│ Input: All memory results      │
│ Process: Markdown template     │
│ Save: output/report.md         │
└────────────────────────────────┘
```

---

## Key Algorithms at a Glance

### 1. Terrain Synthesis
**Model:** Composite Gaussian peaks + ridge + noise  
**Formula:** `Z = 28·G₁ + 22·G₂ + 10·R + N(0, 0.35)`  
**Result:** Realistic dual-peak terrain

### 2. DEM Interpolation
**Method:** Delaunay triangulation + barycentric interpolation  
**Tool:** `scipy.interpolate.griddata(method="linear")`  
**Smoothing:** Gaussian filter (σ=1.8)

### 3. Slope Calculation
**Formula:** `θ = arctan(√(dx² + dy²))`  
**Method:** Finite difference gradient  
**Classification:** <5° (flat), 5-15° (medium), ≥15° (steep)

### 4. Boundary Extraction
**Algorithm:** Marching squares contour detection  
**Threshold:** 15° (geotechnical standard)  
**Post-process:** Polygon union, validity filtering

### 5. Hillshade
**Model:** Lambertian reflectance  
**Light:** Azimuth 315°, altitude 45°  
**Enhancement:** 3× vertical exaggeration

---

## File Structure Cheat Sheet

```
agent-topo/
│
├── main.py                 ← Start here (entry point)
│
├── agent/
│   ├── core.py             ← The brain (reasoning loop)
│   └── memory.py           ← The memory (key-value store)
│
├── tools/
│   ├── point_cloud.py      ← Tool 1: Data generation
│   ├── slope.py            ← Tool 2: DEM & slope
│   ├── boundary.py         ← Tool 3: GeoJSON export
│   ├── renderer.py         ← Tool 4: Visualization
│   └── reporter.py         ← Tool 5: Report writing
│
├── data/
│   └── sample.csv          ← Example input
│
├── output/                 ← Generated results
│   ├── map.png             ← 4-panel map
│   ├── report.md           ← Analysis report
│   └── boundary.geojson    ← Steep zones
│
└── memory/                 ← Understanding docs (this!)
    ├── PROJECT_OVERVIEW.md
    ├── CODE_STRUCTURE.md
    ├── ALGORITHMS.md
    └── QUICK_REFERENCE.md
```

---

## Running the Agent

### Synthetic Terrain (Demo Mode)
```bash
python main.py
```
→ Generates fake terrain, runs full pipeline

### Real Data Mode
```bash
python main.py --csv data/sample.csv
```
→ Loads CSV, runs analysis

### Expected Output
```
╔══════════════════════════════════════════════════╗
║          TOPO-AGENT  ·  Agentic Terrain AI       ║
║       ──────────────────────────────────────      ║
║   Autonomous topographic analysis & mapping       ║
║              ENSET Challenge 2026                 ║
╚══════════════════════════════════════════════════╝

  ▸ Step 1  generate_point_cloud()  — Generate / load terrain point cloud
           n_points: 2000
           z_min: 0.12
           z_max: 42.37
           ✓ done in 0.05s

  ▸ Step 2  classify_slope()  — Interpolate DEM & classify slopes
           flat_pct: 34.2
           medium_pct: 48.1
           steep_pct: 17.7
           ✓ done in 0.82s

  [... 3 more steps ...]

  ✔ Agent completed — 5 steps in 3.47s
  output/map.png · output/report.md · output/boundary.geojson
```

---

## Professional Use Cases

### 1. Civil Engineering
- Site selection for construction
- Road/highway route planning
- Foundation depth calculations

### 2. Environmental Science
- Erosion risk assessment
- Watershed analysis
- Habitat suitability modeling

### 3. Agriculture
- Terrace planning
- Irrigation system design
- Crop zone suitability

### 4. Forestry
- Reforestation priority zones
- Fire break placement
- Logging operation safety

### 5. Urban Planning
- Land use zoning
- Disaster risk mapping
- Infrastructure planning

### 6. Surveying
- Pre-survey site assessment
- Quality control for field data
- Progress visualization

---

## Extensibility Ideas

### Easy Additions (Keep Agent Pattern)

**Tool 6: Aspect Analysis**
```python
def analyze_aspect(memory: dict) -> dict:
    dem = np.load("/tmp/dem.npy")
    dy, dx = np.gradient(dem)
    aspect = np.degrees(np.arctan2(dy, dx))
    # Return N/S/E/W distribution
```

**Tool 7: Watershed Delineation**
```python
def delineate_watersheds(memory: dict) -> dict:
    dem = np.load("/tmp/dem.npy")
    # Implement D8 flow direction
    # Export watershed polygons
```

**Tool 8: Viewshed Calculator**
```python
def compute_viewshed(memory: dict) -> dict:
    # Line-of-sight analysis
    # Optimal observation point
```

### Advanced Extensions

**Multi-Resolution Analysis:**
- Add `resolution` parameter to memory
- Re-run with 100×100, 200×200, 400×400
- Compare results

**LLM Integration:**
- Add GPT-4 tool for natural language analysis
- Generate executive summaries
- Answer questions about terrain

**Real-Time Processing:**
- WebSocket connection to drone/robot
- Stream processing mode
- Live map updates

---

## Design Philosophy

### Why This Architecture?

**1. Simplicity**
- No complex AI model needed
- Pure logic-based reasoning
- Easy to understand and modify

**2. Modularity**
- Each tool is self-contained
- Can test tools independently
- Easy to add/remove tools

**3. Extensibility**
- Registry pattern allows dynamic tool loading
- Memory pattern allows any tool to access any data
- No coupling between tools

**4. Professional Output**
- GeoJSON for GIS integration
- High-quality cartography
- Detailed reports

**5. Educational Value**
- Clear code structure
- Well-documented
- Demonstrates AI agent concepts

---

## Related Projects

### topoVertex IA (Physical Robot)

**Hardware:**
- Raspberry Pi 4B (high-level control)
- Arduino Mega (low-level motors)
- LiDAR VL53L1X (distance sensing)
- GPS NEO-8M (positioning)
- IMU MPU-6050 (orientation)

**Relationship:**
- Robot **collects** data in field
- TOPO-AGENT **processes** data in office
- Combined: End-to-end autonomous surveying

**Geodesy Component:**
- Robot transforms GPS (WGS84) → Lambert Nord Maroc
- TOPO-AGENT currently uses arbitrary coordinates
- Future: Integrate coordinate systems

---

## Key Takeaways

### For Developers
- ✅ Clean example of agent architecture
- ✅ Practical geospatial algorithms
- ✅ Professional data visualization
- ✅ Extensible design patterns

### For Users
- ✅ Autonomous terrain analysis
- ✅ Multiple output formats
- ✅ GIS-compatible results
- ✅ Fast execution (<5 seconds)

### For Researchers
- ✅ Foundation for more complex agents
- ✅ Integration point for ML models
- ✅ Testbed for decision-making algorithms
- ✅ Clear reasoning loop implementation

---

## Dependencies & Setup

### Requirements
```
numpy       # Numerical computing
scipy       # Interpolation, filtering
matplotlib  # Visualization, contours
shapely     # Geometric operations
```

### Installation
```bash
git clone <repo-url>
cd agent-topo
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
pip install -r requirements.txt
python main.py
```

### No External Services
- ❌ No API keys needed
- ❌ No internet connection required
- ❌ No GPU needed
- ✅ Pure CPU processing
- ✅ Runs on laptop

---

## Performance Metrics

| Metric | Value | Notes |
|--------|-------|-------|
| **Execution Time** | 2-5 seconds | Full pipeline |
| **Memory Usage** | < 50 MB | Peak RAM |
| **Disk Space** | < 10 MB | Per run |
| **Point Density** | 0.2 pts/m² | 2000 points / 100m² |
| **Grid Resolution** | 0.5 m/cell | 200×200 cells |
| **Output Quality** | 180 DPI | Publication-ready |

---

## Success Criteria

**The agent is successful if:**

✅ Executes without errors  
✅ Generates all 3 output files  
✅ Produces valid GeoJSON  
✅ Renders legible maps  
✅ Writes comprehensive report  
✅ Completes in < 10 seconds  

**Verification:**
```bash
ls -lh output/
# Should show: map.png, report.md, boundary.geojson
```

---

## Future Roadmap

### Short-Term (Weeks)
- [ ] Add command-line verbosity control
- [ ] Export GeoTIFF with georeferencing
- [ ] Add unit tests for each tool
- [ ] CI/CD pipeline (GitHub Actions)

### Medium-Term (Months)
- [ ] Web UI (Flask/FastAPI + Leaflet.js)
- [ ] Batch processing mode
- [ ] Multi-language reports (EN/FR/AR)
- [ ] Advanced morphometric parameters

### Long-Term (Year+)
- [ ] LLM integration for natural language queries
- [ ] Real-time drone data processing
- [ ] Machine learning for landform classification
- [ ] Multi-temporal change detection

---

## Support & Documentation

### Documentation Hierarchy
1. **README.md** — Quick start (French)
2. **EXPLANATION.md** — Detailed technical guide
3. **memory/PROJECT_OVERVIEW.md** — High-level understanding
4. **memory/CODE_STRUCTURE.md** — Code-level analysis
5. **memory/ALGORITHMS.md** — Mathematical details
6. **memory/QUICK_REFERENCE.md** — This file (cheat sheet)

### Getting Help
- Read the memory docs (you're here!)
- Check code comments in each file
- Review example CSV format
- Examine output samples

---

*Quick Reference Guide Complete*  
*Last Updated: 2026-04-04*  
*TOPO-AGENT Documentation Project*
