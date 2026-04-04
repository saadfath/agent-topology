# 📐 TOPO-AGENT — Project Overview & Memory

## Project Identity

**Name:** TOPO-AGENT  
**Type:** Autonomous AI Agent for Topographic Analysis  
**Domain:** Geospatial Intelligence / Terrain Analysis  
**Challenge:** ENSET Challenge 2026  

---

## Core Concept

TOPO-AGENT is a **pure software AI agent** (no hardware/robotics) that autonomously performs topographic analysis. It operates on a **Perception → Reasoning → Action** cycle, making independent decisions about which tools to execute next based on its internal memory state.

### What It Does
1. Ingests terrain data (CSV files with X, Y, Z coordinates OR generates synthetic terrain)
2. Performs spatial interpolation to create a Digital Elevation Model (DEM)
3. Calculates slope gradients across the terrain
4. Detects dangerous steep zones (≥ 15°)
5. Generates visual maps (4-panel visualization)
6. Produces a comprehensive Markdown report

### Key Innovation
The system is **fully autonomous** — no step-by-step human instructions. The agent:
- **Reasons**: Checks its memory to decide what's missing
- **Acts**: Calls the appropriate tool
- **Remembers**: Stores results for future decisions
- **Repeats**: Continues until all tasks complete

---

## Architecture Pattern

```
┌─────────────────────────────────────────────────┐
│              AGENT CORE (Brain)                 │
│  - Maintains memory state (dict)                │
│  - Reasoning loop: What's next?                 │
│  - Tool orchestration                           │
│  - Autonomous until completion                  │
└────────────┬────────────────────────────────────┘
             │
             ↓
    ┌────────┴────────┐
    │  TOOL REGISTRY  │
    │  (5 specialized │
    │   functions)    │
    └────────┬────────┘
             │
    ┌────────┴──────────────────────────────────┐
    ↓          ↓          ↓         ↓          ↓
 [Tool 1]  [Tool 2]  [Tool 3]  [Tool 4]  [Tool 5]
 Point     Slope     Boundary  Renderer  Reporter
 Cloud     Classify  Detect    (Maps)    (Report)
```

---

## Agent Intelligence Model

### Memory System
- Simple Python dictionary storing intermediate results
- Each tool enriches the memory with its outputs
- Memory keys: `elevation`, `slope`, `boundary`, `map`, `report`

### Decision Making (Reasoning)
```python
def reason(self) -> dict | None:
    """Return the next tool to execute, or None if done."""
    for tool in TOOLS:
        if not self.memory.has(tool["key"]):
            return tool
    return None
```

**Logic:** Sequential execution — if a memory key is missing, execute that tool. When all keys exist, the mission is complete.

### Tool Execution Flow
1. Agent checks memory state
2. Selects next missing tool
3. Executes tool with current memory as input
4. Tool returns result dict
5. Result stored in memory under tool's key
6. Repeat until all tools executed

---

## Tool Pipeline

### Tool 1: Point Cloud Generation
**File:** `tools/point_cloud.py`  
**Input:** CSV path (optional) from memory  
**Output:** Point cloud statistics (n_points, z_min, z_max, z_mean)  
**Side Effect:** Saves `/tmp/xyz.npy` (NumPy array: X, Y, Z)  

**Logic:**
- If CSV provided: Load real data
- If no CSV: Generate synthetic terrain (2 peaks + ridge + noise)

### Tool 2: Slope Classification
**File:** `tools/slope.py`  
**Input:** Reads `/tmp/xyz.npy`  
**Output:** Slope statistics (flat%, medium%, steep%, max_slope)  
**Side Effect:** Saves `/tmp/dem.npy` and `/tmp/slope.npy`  

**Process:**
1. Creates 200×200 grid via scipy.interpolate.griddata
2. Applies Gaussian smoothing (σ=1.8)
3. Computes gradient (dy, dx)
4. Converts to slope angles in degrees
5. Classifies: <5° (flat), 5-15° (medium), ≥15° (steep)

### Tool 3: Boundary Detection
**File:** `tools/boundary.py`  
**Input:** Reads `/tmp/slope.npy`  
**Output:** Number of steep zones detected  
**Side Effect:** Creates `output/boundary.geojson`  

**Process:**
1. Uses matplotlib contour detection at 15° threshold
2. Converts contours to Shapely Polygons
3. Filters invalid/small polygons
4. Merges overlapping zones
5. Exports as GeoJSON FeatureCollection

### Tool 4: Map Rendering
**File:** `tools/renderer.py`  
**Input:** Reads `/tmp/dem.npy` and `/tmp/slope.npy`  
**Output:** Success status  
**Side Effect:** Creates `output/map.png` (4-panel visualization)  

**Panels:**
1. **DEM + Contours**: Terrain colormap with elevation contours
2. **Slope Map**: Custom gradient colormap (green → yellow → red)
3. **Hillshade**: 3D lighting effect with terrain overlay
4. **3D Surface**: Interactive-style 3D terrain view

**Styling:** Dark theme (#0d0d1a background) with professional cartographic design

### Tool 5: Report Generation
**File:** `tools/reporter.py`  
**Input:** Full memory state (all previous tool results)  
**Output:** Success status  
**Side Effect:** Creates `output/report.md`  

**Sections:**
1. Input data statistics
2. Elevation analysis (min/max/mean/amplitude)
3. Slope classification breakdown
4. Risk zone identification
5. Recommendations per zone type
6. Deliverables list

---

## Deliverables

| File | Format | Purpose |
|------|--------|---------|
| `output/map.png` | PNG Image | Visual analysis (4 panels) |
| `output/report.md` | Markdown | Written analysis report |
| `output/boundary.geojson` | GeoJSON | Steep zones for GIS import (QGIS, ArcGIS) |

---

## Technical Stack

| Technology | Role |
|------------|------|
| **Python 3.10+** | Runtime |
| **NumPy** | Numerical computing, array operations |
| **SciPy** | Spatial interpolation (griddata), Gaussian filtering |
| **Matplotlib** | Cartographic visualization, contour detection |
| **Shapely** | Geometric operations, polygon processing, GeoJSON |

---

## Execution Flow

```
User runs: python main.py [--csv path/to/data.csv]
                    ↓
        main.py creates TopoAgent instance
                    ↓
              agent.run() starts
                    ↓
        ┌───────────┴──────────┐
        │   AUTONOMOUS LOOP    │
        │  while not complete: │
        │    1. reason()       │
        │    2. execute tool   │
        │    3. update memory  │
        └───────────┬──────────┘
                    ↓
            All 5 tools executed
                    ↓
         3 files in output/ directory
                    ↓
              Agent exits
```

---

## Project Philosophy

### Why It's "Agentic"
1. **Autonomy**: No step-by-step human commands
2. **Memory**: Persistent state across actions
3. **Reasoning**: Self-determines next action
4. **Goal-Driven**: Continues until mission complete
5. **Tool Use**: Dispatches specialized functions

### Design Principles
- **Modularity**: Each tool is independent
- **Simplicity**: No complex LLM — pure logic-based reasoning
- **Determinism**: Same input → same output
- **Professionalism**: Production-ready outputs (GIS-compatible)

---

## Related Context: topoVertex IA

The documentation references **topoVertex IA**, a related project involving a physical robot for terrain surveying with:
- Hardware: Raspberry Pi 4B + Arduino Mega
- Sensors: LiDAR (VL53L1X), GPS (NEO-8M), IMU (MPU-6050)
- Purpose: Autonomous terrain data collection with geodetic transformation (WGS84 → Lambert Nord Maroc)

**Note:** TOPO-AGENT is the **pure software component** — the AI brain that processes collected data, whether from real sensors or synthetic generation.

---

*Last Updated: 2026-04-04*  
*Memory Document for TOPO-AGENT Project Understanding*
