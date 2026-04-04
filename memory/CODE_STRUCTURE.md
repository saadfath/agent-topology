# 🏗️ TOPO-AGENT — Code Structure & Architecture

## Directory Tree

```
agent-topo/
├── agent/              # AI Agent Core
│   ├── __init__.py     # Package initializer (empty)
│   ├── core.py         # Main agent loop & reasoning engine
│   └── memory.py       # Memory state manager
│
├── tools/              # Specialized Processing Tools
│   ├── __init__.py     # Package initializer (empty)
│   ├── point_cloud.py  # Tool 1: Point cloud generation/loading
│   ├── slope.py        # Tool 2: DEM interpolation & slope analysis
│   ├── boundary.py     # Tool 3: Steep zone boundary detection
│   ├── renderer.py     # Tool 4: Multi-panel map visualization
│   └── reporter.py     # Tool 5: Markdown report generation
│
├── data/               # Input Data
│   └── sample.csv      # Example terrain data (X, Y, Z)
│
├── output/             # Generated Outputs (created at runtime)
│   ├── map.png         # 4-panel terrain visualization
│   ├── report.md       # Analysis report
│   └── boundary.geojson # Steep zones polygons
│
├── memory/             # Project understanding documentation
│   ├── PROJECT_OVERVIEW.md  # High-level concept & architecture
│   ├── CODE_STRUCTURE.md    # This file - detailed code analysis
│   └── ALGORITHMS.md        # Mathematical & algorithmic details
│
├── main.py             # Entry point - CLI interface
├── requirements.txt    # Python dependencies
├── README.md           # Quick start guide (French)
├── EXPLANATION.md      # Detailed technical explanation
└── .gitignore          # Git exclusion rules
```

---

## File-by-File Analysis

### 📍 `main.py` — Entry Point

**Purpose:** Command-line interface & agent launcher

**Code Flow:**
```python
argparse → parse --csv argument → create TopoAgent → agent.run()
```

**Key Elements:**
- Uses `argparse` for CLI argument parsing
- Single optional argument: `--csv` (path to CSV file)
- Instantiates `TopoAgent` with CSV path (or None for synthetic)
- Calls `agent.run()` to start autonomous execution

**No logic here** — pure delegation to the agent

---

### 🧠 `agent/core.py` — Agent Brain

**Purpose:** Autonomous reasoning loop & tool orchestration

#### Key Components:

**1. ANSI Color System**
```python
C = {
    "reset":  "\033[0m",
    "bold":   "\033[1m",
    "green":  "\033[92m",
    "cyan":   "\033[96m",
    # ...
}
```
- No external dependencies for terminal colors
- Used for beautiful CLI output

**2. Tool Registry**
```python
TOOLS = [
    {
        "name": "generate_point_cloud",
        "key":  "elevation",
        "desc": "Generate / load terrain point cloud",
        "fn":   generate_point_cloud,
    },
    # ... 4 more tools
]
```
- List of 5 tool definitions
- Each has: name, memory key, description, function reference
- Sequential order defines execution priority

**3. TopoAgent Class**

**Constructor:**
```python
def __init__(self, csv_path: str | None = None):
    self.memory = Memory()
    if csv_path:
        self.memory.update("csv_path", csv_path)
```
- Initializes empty memory
- Stores CSV path if provided

**Reasoning Method:**
```python
def reason(self) -> dict | None:
    for tool in TOOLS:
        if not self.memory.has(tool["key"]):
            return tool
    return None
```
- **Pure logic**: Check each tool's memory key
- Return first missing tool
- Return None when all complete
- **This is the "intelligence"** — simple but effective

**Main Loop:**
```python
def run(self):
    while True:
        tool = self.reason()  # What's next?
        if tool is None:
            break            # Done!
        
        result = tool["fn"](self.memory.state)  # Execute
        self.memory.update(tool["key"], result)  # Remember
```

**Loop Structure:**
1. Print banner
2. While not complete:
   - Reason → get next tool
   - Execute tool with memory
   - Store result in memory
   - Print progress (colorized)
3. Print completion summary

---

### 💾 `agent/memory.py` — Memory Manager

**Purpose:** Simple key-value store for agent state

**Implementation:**
```python
class Memory:
    def __init__(self):
        self.state: dict = {}
    
    def update(self, key: str, value):
        self.state[key] = value
    
    def get(self, key: str, default=None):
        return self.state.get(key, default)
    
    def has(self, key: str) -> bool:
        return key in self.state
```

**Design Notes:**
- Deliberately simple (no persistence)
- Pure in-memory state
- Could be extended with serialization if needed
- Memory keys used:
  - `csv_path` (optional)
  - `elevation`
  - `slope`
  - `boundary`
  - `map`
  - `report`

---

### 🔧 `tools/point_cloud.py` — Tool 1

**Purpose:** Generate or load terrain point cloud

**Function Signature:**
```python
def generate_point_cloud(memory: dict) -> dict
```

**Input:** Memory dictionary (checks for `csv_path` key)

**Output:** Statistics dict
```python
{
    "n_points": 2000,
    "z_min": 0.12,
    "z_max": 42.37,
    "z_mean": 8.45
}
```

**Side Effect:** Saves `/tmp/xyz.npy` (3×N array: [X, Y, Z])

**Logic Paths:**

**Path A: CSV Mode**
```python
if csv_path and os.path.exists(csv_path):
    data = np.genfromtxt(csv_path, delimiter=",", skip_header=1)
    x, y, z = data[:, 0], data[:, 1], data[:, 2]
```

**Path B: Synthetic Mode**
```python
else:
    # Generate 2000 random points in 100×100 grid
    x = np.random.uniform(0, 100, 2000)
    y = np.random.uniform(0, 100, 2000)
    
    # Composite elevation model
    z = peak1 + peak2 + ridge + noise
```

**Terrain Model:**
1. **Peak 1** (broad hill): Gaussian at (30, 40), σ=300
2. **Peak 2** (sharp summit): Gaussian at (72, 65), σ=150
3. **Ridge**: Linear feature connecting peaks
4. **Noise**: Normal distribution (μ=0, σ=0.35)

---

### 📐 `tools/slope.py` — Tool 2

**Purpose:** Create DEM and compute slope map

**Function:** `classify_slope(memory: dict) -> dict`

**Process:**

**1. Load Point Cloud**
```python
xyz = np.load("/tmp/xyz.npy")
x, y, z = xyz[0], xyz[1], xyz[2]
```

**2. DEM Interpolation**
```python
res = 200  # 200×200 grid
xi = np.linspace(0, 100, res)
yi = np.linspace(0, 100, res)
xi_g, yi_g = np.meshgrid(xi, yi)
dem = griddata((x, y), z, (xi_g, yi_g), method="linear")
```
- Uses scipy's `griddata` with linear interpolation
- Fills NaN values with 0
- Applies Gaussian smoothing (σ=1.8) for noise reduction

**3. Slope Calculation**
```python
cell = xi[1] - xi[0]  # Cell size
dy, dx = np.gradient(dem, cell)
slope = np.degrees(np.arctan(np.sqrt(dx² + dy²)))
```
- Computes gradient in X and Y directions
- Calculates magnitude: √(dx² + dy²)
- Converts to degrees: arctan(magnitude)

**4. Classification**
```python
flat   = slope < 5°    # % of cells
medium = 5° ≤ slope < 15°
steep  = slope ≥ 15°
```

**Output:**
```python
{
    "flat_pct": 34.2,
    "medium_pct": 48.1,
    "steep_pct": 17.7,
    "max_slope": 28.4
}
```

**Side Effects:**
- Saves `/tmp/dem.npy` (200×200 elevation grid)
- Saves `/tmp/slope.npy` (200×200 slope grid in degrees)

---

### 🗺️ `tools/boundary.py` — Tool 3

**Purpose:** Extract steep zone boundaries as GeoJSON

**Function:** `detect_boundaries(memory: dict) -> dict`

**Process:**

**1. Contour Detection**
```python
cs = ax.contour(slope, levels=[15.0])
```
- Uses matplotlib to find 15° contour lines
- Returns closed paths in pixel coordinates

**2. Polygon Creation**
```python
for coords in level_segs:
    if len(coords) >= 4:
        poly = Polygon(coords)
        if poly.is_valid and poly.area > 10:
            polygons.append(poly)
```
- Filters: ≥4 points, valid geometry, area >10 units
- Uses Shapely for geometric validation

**3. Polygon Merging**
```python
merged = unary_union(polygons)
if isinstance(merged, Polygon):
    merged = MultiPolygon([merged])
```
- Combines overlapping zones
- Ensures MultiPolygon output

**4. GeoJSON Export**
```python
geojson = {
    "type": "FeatureCollection",
    "features": [
        {
            "type": "Feature",
            "properties": {
                "id": 1,
                "zone": "steep",
                "slope_threshold": "≥ 15°"
            },
            "geometry": mapping(poly)
        },
        # ...
    ]
}
```

**Output:** `{"n_zones": 3, "path": "output/boundary.geojson"}`

---

### 🎨 `tools/renderer.py` — Tool 4

**Purpose:** Generate 4-panel visualization

**Function:** `render_map(memory: dict) -> dict`

**Design:** 2×2 grid, dark theme (#0d0d1a), 18×10 inches, 180 DPI

**Panel Specifications:**

**Panel 1: DEM + Contours**
- Colormap: `terrain` (built-in)
- 12 white contour lines (α=0.5, lw=0.3)
- Colorbar labeled "Elevation (m)"

**Panel 2: Slope Map**
- Custom colormap: green → yellow → orange → red → dark red
- Range: 0-35°
- Colorbar labeled "Slope (°)"

**Panel 3: Hillshade**
- Light source: azimuth=315°, altitude=45°
- Vertical exaggeration: 3×
- Soft blending mode
- Black contours (α=0.4)

**Panel 4: 3D Surface**
- `plot_surface` with terrain colormap
- Stride optimization: `max(1, res // 60)`
- View angle: elevation=30°, azimuth=225°
- Transparent panes, gray edges

**Common Styling:**
```python
def style_ax(ax, title):
    ax.set_facecolor("#0d0d1a")
    ax.set_title(title, color="white", fontsize=11)
    ax.tick_params(colors="gray", labelsize=8)
    for s in ax.spines.values():
        s.set_edgecolor("#333")
```

**Output:** `{"status": "ok", "path": "output/map.png"}`

---

### 📄 `tools/reporter.py` — Tool 5

**Purpose:** Generate Markdown analysis report

**Function:** `generate_report(memory: dict) -> dict`

**Inputs from Memory:**
- `elevation`: Point cloud stats
- `slope`: Classification results
- `boundary`: Zone count

**Report Structure:**
1. Title + subtitle
2. Input data table (points, resolution, method)
3. Elevation statistics (min/max/mean/amplitude)
4. Slope classification table with interpretations
5. Risk zones summary
6. Recommendations per zone type
7. Deliverables list
8. Embedded map reference

**Special Features:**
- Uses emoji icons (🟢🟡🔴) for visual clarity
- Bilingual (French - technical domain standard)
- Professional formatting with tables
- Action-oriented recommendations

**Output:** `{"status": "ok", "path": "output/report.md"}`

---

## Data Flow Diagram

```
┌─────────────┐
│   main.py   │
│  --csv arg  │
└──────┬──────┘
       │
       ↓
┌─────────────────────────────────────┐
│       agent/core.py                 │
│                                     │
│  memory = Memory()                  │
│  while not complete:                │
│    tool = reason()                  │
│    result = tool.fn(memory.state)   │
│    memory.update(key, result)       │
└──────┬──────────────────────────────┘
       │
       ↓
┌──────────────────────────────────────┐
│         Tool Execution               │
│                                      │
│  [1] point_cloud → /tmp/xyz.npy      │
│  [2] slope → /tmp/{dem,slope}.npy    │
│  [3] boundary → output/boundary.json │
│  [4] renderer → output/map.png       │
│  [5] reporter → output/report.md     │
└──────────────────────────────────────┘
```

---

## Key Design Patterns

### 1. Registry Pattern
**TOOLS list** acts as a registry of available actions

### 2. Strategy Pattern
Each tool implements the same interface: `fn(memory) -> dict`

### 3. Memory Pattern
Agent maintains state between actions (like Redux/Vuex)

### 4. Chain of Responsibility
Agent checks each tool sequentially until finding next action

### 5. Template Method
All tools follow: load → process → save → return stats

---

## Error Handling

**Notable:** Minimal error handling — assumes:
- Valid input data format
- Sufficient disk space
- All dependencies installed
- /tmp directory writable

**Production considerations:**
- Add try/except blocks in tools
- Validate CSV format in point_cloud
- Handle missing files gracefully
- Check GeoJSON polygon validity

---

*Code Structure Analysis Complete*  
*Last Updated: 2026-04-04*
