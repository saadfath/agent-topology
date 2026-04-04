# 📖 TOPO-AGENT — Everything Explained (Simply)

> This document explains **every single file**, **every function**, **every line of thinking** in this project. If you can read, you can understand this.

---

## 🧠 What Is This Project?

Imagine you have a piece of land — hills, valleys, flat areas. You want to know:

- **How high** is each spot?
- **How steep** are the slopes?
- **Where is it dangerous** (too steep to build)?
- **What should we do** with each zone?

This project is an **AI Agent** that answers all of that **by itself**. You press one button, and it:

1. Creates fake terrain data (or reads a real CSV file)
2. Figures out where the slopes are
3. Finds the dangerous steep zones
4. Draws beautiful maps
5. Writes a full report

**No human tells it what to do step by step.** It **thinks** → **decides** → **acts** → **remembers** → **repeats** until it's done. That's what makes it an **agent**.

---

## 🏗️ Project Structure — The Big Picture

```
topo-agent/
├── main.py              ← You run this. That's it.
├── agent/
│   ├── __init__.py      ← Empty file that says "this folder is a Python package"
│   ├── core.py          ← THE BRAIN — decides what to do next
│   └── memory.py        ← THE MEMORY — remembers what it already did
├── tools/
│   ├── __init__.py      ← Empty file (same as above)
│   ├── point_cloud.py   ← Tool 1: creates terrain points
│   ├── slope.py         ← Tool 2: calculates slopes
│   ├── boundary.py      ← Tool 3: finds danger zones
│   ├── renderer.py      ← Tool 4: draws the maps
│   └── reporter.py      ← Tool 5: writes the report
├── data/
│   └── sample.csv       ← Example terrain data
├── output/              ← Where results go (created automatically)
│   ├── map.png          ← The maps (4 panels)
│   ├── report.md        ← The written report
│   └── boundary.geojson ← Danger zone shapes (for GIS software)
├── requirements.txt     ← List of Python libraries we need
├── .gitignore           ← Tells git which files to ignore
└── README.md            ← Quick intro for the project
```

---

## 📄 File-by-File Breakdown

---

### 1. `main.py` — The Start Button

```python
import argparse
from agent.core import TopoAgent
```

**What this does:** Imports two things:
- `argparse` — a built-in Python tool that reads command-line arguments (like `--csv`)
- `TopoAgent` — our AI agent brain (from `agent/core.py`)

```python
def main():
    parser = argparse.ArgumentParser(description="TOPO-AGENT — Agentic Terrain Analysis")
    parser.add_argument("--csv", type=str, default=None,
                        help="Path to CSV file with x, y, z columns")
    args = parser.parse_args()
```

**What this does:** Sets up a command-line option. When you run:
- `python main.py` → uses fake generated terrain
- `python main.py --csv data/sample.csv` → uses your real data file

```python
    agent = TopoAgent(csv_path=args.csv)
    agent.run()
```

**What this does:** Creates the agent and tells it "GO". That's it. The agent handles everything from here.

```python
if __name__ == "__main__":
    main()
```

**What this does:** Standard Python thing — "only run `main()` if this file is executed directly" (not when imported by another file).

**TL;DR:** This file does ONE thing: create the agent and press GO.

---

### 2. `agent/memory.py` — The Agent's Notebook

Think of this as a notebook where the agent writes down what it learned.

```python
class Memory:
    def __init__(self):
        self.state = {}
```

**What this does:** Creates an empty dictionary (like a blank notebook). `state` is just a Python dictionary = a list of key-value pairs like:
```
{
    "elevation": { ... results from tool 1 ... },
    "slope":     { ... results from tool 2 ... },
}
```

```python
    def update(self, key, value):
        self.state[key] = value
```

**What this does:** Writes something in the notebook. Example: `memory.update("elevation", {"z_max": 36.5})` → now the notebook has `elevation` saved.

```python
    def has(self, key):
        return key in self.state
```

**What this does:** Checks "did I already write this down?" Returns `True` or `False`.

```python
    def get(self, key, default=None):
        return self.state.get(key, default)
```

**What this does:** Reads from the notebook. If the key doesn't exist, returns `default` (usually `None`= nothing).

```python
    def dump(self):
        return dict(self.state)
```

**What this does:** Returns a copy of the entire notebook. Useful for debugging.

**TL;DR:** This is a simple dictionary wrapper. The agent writes results here after each tool, and checks here to decide what to do next.

---

### 3. `agent/core.py` — THE BRAIN (Most Important File)

This is the heart of the whole project. Let's go section by section.

#### 3a. Colors

```python
C = {
    "reset":  "\033[0m",
    "bold":   "\033[1m",
    "green":  "\033[92m",
    ...
}
```

**What this does:** These are ANSI escape codes — special text that makes the terminal show colors. `\033[92m` = green text. `\033[0m` = back to normal. This is purely cosmetic — makes the output look pretty.

#### 3b. Banner

```python
BANNER = f"""
╔══════════════════════════════════════════════════╗
║          TOPO-AGENT  ·  Agentic Terrain AI       ║
...
"""
```

**What this does:** The fancy box that appears when you run the agent. Just decoration.

#### 3c. Tool Registry

```python
TOOLS = [
    {
        "name": "generate_point_cloud",
        "key":  "elevation",
        "fn":   generate_point_cloud,
    },
    {
        "name": "classify_slope",
        "key":  "slope",
        "fn":   classify_slope,
    },
    ...
]
```

**What this does:** This is the list of all 5 tools the agent can use. Each tool has:
- `name` — what to call it (for display)
- `key` — the memory key it writes to (so the brain can check "did I already do this?")
- `fn` — the actual Python function to call

**Why a list?** Because order matters. The agent MUST do them in this order:
1. First generate points (you need data before anything)
2. Then calculate slopes (you need the DEM first)
3. Then find boundaries (you need slopes first)
4. Then draw maps (you need DEM + slopes)
5. Then write report (you need all the numbers)

#### 3d. The Reasoning Function — `reason()`

```python
def reason(self):
    for tool in TOOLS:
        if not self.memory.has(tool["key"]):
            return tool
    return None
```

**What this does:** THIS IS THE AI DECISION-MAKING. It's beautifully simple:

1. Go through each tool in order
2. Check: "Is this tool's result already in memory?"
3. If NOT → "I should run this tool next" → return it
4. If ALL tools have results in memory → return `None` (= we're done)

**Example walkthrough:**
- Memory is empty `{}` → checks "elevation" → NOT in memory → returns Tool 1
- Memory has `{elevation: ...}` → checks "elevation" → YES → checks "slope" → NOT in memory → returns Tool 2
- Memory has everything → returns `None` → agent stops

**This is the "agentic" part.** The agent doesn't follow a hard-coded script. It inspects its own memory and reasons about what's missing.

#### 3e. The Main Loop — `run()`

```python
def run(self):
    print(BANNER)
    total_start = time.time()
    step = 0

    while True:
        tool = self.reason()       # Ask: "What should I do next?"
        if tool is None:           # If nothing left to do...
            break                  # ...STOP

        step += 1
        t0 = time.time()
        result = tool["fn"](self.memory.state)   # RUN the tool
        dt = time.time() - t0

        self.memory.update(tool["key"], result)   # SAVE the result

        # Print what happened (with colors and timing)
        for k, v in result.items():
            print(f"  {k}: {v}")
        print(f"  ✓ done in {dt:.2f}s")
```

**What this does — THE AGENTIC LOOP:**

```
WHILE forever:
    1. THINK  → reason() → "What's missing?"
    2. If nothing missing → STOP
    3. ACT    → call the tool function
    4. REMEMBER → save result to memory
    5. Go back to step 1
```

This is the core pattern of ANY AI agent:
**Perceive → Reason → Act → Remember → Repeat**

**TL;DR:** The brain loops through: "What haven't I done? → Do it → Save the result → Check again." Stops when everything is done.

---

### 4. `tools/point_cloud.py` — Tool 1: Create the Terrain

This tool generates the raw terrain data: X, Y, Z coordinates (like GPS points with altitude).

#### If you have a CSV file:

```python
if csv_path and os.path.exists(csv_path):
    data = np.genfromtxt(csv_path, delimiter=",", skip_header=1)
    x, y, z = data[:, 0], data[:, 1], data[:, 2]
```

**What this does:** Reads a CSV file like:
```
x,y,z
12.3,15.7,8.2
14.1,18.9,9.5
```
And puts each column into arrays `x`, `y`, `z`.

#### If you DON'T have a CSV (synthetic mode):

```python
np.random.seed(7)
n = 2000
x = np.random.uniform(0, 100, n)
y = np.random.uniform(0, 100, n)
```

**What this does:**
- `seed(7)` → makes the "random" numbers the same every time (reproducible)
- Creates 2000 random X,Y positions in a 100×100 meter area

```python
z1 = 28 * np.exp(-((x - 30)**2 + (y - 40)**2) / 300)
z2 = 22 * np.exp(-((x - 72)**2 + (y - 65)**2) / 150)
ridge = 10 * np.exp(-((y - (0.6 * x + 15))**2) / 120)
noise = np.random.normal(0, 0.35, n)
z = z1 + z2 + ridge + noise
```

**What this does — THE MATH (simplified):**

- `z1` = a big hill centered at position (30, 40). The formula `exp(-distance²/300)` makes a bell-shaped hill. The further you are from the center, the lower it gets. `28` = max height of 28 meters.
- `z2` = a second, sharper hill at position (72, 65). Sharper because `/150` is smaller than `/300`.
- `ridge` = a line of elevated terrain connecting the two hills. `y - (0.6x + 15)` is a line equation — points close to this line get elevated.
- `noise` = tiny random variations (±0.35m) to make it look natural, not perfectly smooth.
- `z = z1 + z2 + ridge + noise` = add them all up.

**Result:** A terrain with two peaks connected by a ridge. Like two hills with a saddle between them.

```python
np.save("/tmp/xyz.npy", np.stack([x, y, z]))
```

**What this does:** Saves the data to a temporary file so the next tool can read it. `.npy` is NumPy's binary format (fast to read/write).

```python
return {"n_points": len(x), "z_min": ..., "z_max": ..., "z_mean": ...}
```

**What this does:** Returns a summary (number of points, min/max/mean altitude) that gets saved to memory.

**TL;DR:** Creates 2000 fake terrain points with two hills and a ridge, saves them for the next tool.

---

### 5. `tools/slope.py` — Tool 2: Calculate Slopes

This tool takes the scattered points and creates a smooth grid (DEM), then calculates how steep each spot is.

#### Step 1: Load the points

```python
xyz = np.load("/tmp/xyz.npy")
x, y, z = xyz[0], xyz[1], xyz[2]
```

#### Step 2: Create a regular grid (DEM)

```python
res = 200
xi = np.linspace(0, 100, res)
yi = np.linspace(0, 100, res)
xi_g, yi_g = np.meshgrid(xi, yi)
dem = griddata((x, y), z, (xi_g, yi_g), method="linear")
dem = gaussian_filter(np.nan_to_num(dem, nan=0.0), sigma=1.8)
```

**What this does (in simple terms):**

1. The original points are scattered randomly (like rain drops on a map)
2. We need a nice regular **grid** (like graph paper) — 200 rows × 200 columns
3. `griddata` **interpolates** = guesses the height at each grid cell based on nearby known points
4. `gaussian_filter` **smooths** the result slightly (removes spiky artifacts)

**DEM = Digital Elevation Model** = a height grid. Think of it as a spreadsheet where each cell contains the height at that spot.

#### Step 3: Calculate slope

```python
cell = xi[1] - xi[0]        # distance between grid cells
dy, dx = np.gradient(dem, cell)   # rate of change in X and Y
slope = np.degrees(np.arctan(np.sqrt(dx**2 + dy**2)))
```

**What this does (in simple terms):**

- **Gradient** = "how fast does the height change?" If height changes a lot over a short distance → steep slope.
- `dx` = how fast height changes left-to-right
- `dy` = how fast height changes up-down
- `sqrt(dx² + dy²)` = total steepness (Pythagoras — combining both directions)
- `arctan` + `degrees` = convert to degrees (0° = flat, 45° = very steep, 90° = cliff)

#### Step 4: Classify

```python
flat   = np.sum(slope < 5)   / slope.size * 100   # % of area < 5°
medium = np.sum((slope >= 5) & (slope < 15)) / slope.size * 100
steep  = np.sum(slope >= 15) / slope.size * 100
```

**What this does:**
- Count how many cells are flat (< 5°), moderate (5-15°), or steep (≥ 15°)
- Convert to percentages

**TL;DR:** Creates a smooth height grid from scattered points, then calculates slope angle at every spot and classifies them as flat/moderate/steep.

---

### 6. `tools/boundary.py` — Tool 3: Find Danger Zones

This tool finds the **outlines** of steep areas and saves them as shapes (polygons).

```python
cs = ax.contour(slope, levels=[15.0])
```

**What this does:** Draws contour lines at exactly 15° slope. A contour line = a line where all points have the same value (like altitude lines on a hiking map, but for slope).

```python
for level_segs in cs.allsegs:
    for coords in level_segs:
        if len(coords) >= 4:
            poly = Polygon(coords)
            if poly.is_valid and poly.area > 10:
                polygons.append(poly)
```

**What this does:**
1. Get all the contour line segments
2. Each segment is a list of (x, y) points forming a closed shape
3. Convert each shape into a `Polygon` (using the Shapely library)
4. Only keep valid polygons that are big enough (area > 10 = ignore tiny speckles)

```python
merged = unary_union(polygons)
```

**What this does:** If two steep zones overlap, merge them into one shape.

```python
geojson = {
    "type": "FeatureCollection",
    "features": features,
}
with open("output/boundary.geojson", "w") as f:
    json.dump(geojson, f, indent=2)
```

**What this does:** Saves the polygons as **GeoJSON** — a standard format that any GIS software (QGIS, Google Earth, etc.) can open. Each polygon has properties like `zone: "steep"` and `slope_threshold: "≥ 15°"`.

**TL;DR:** Draws the outline around every steep area (≥15°), saves them as shapes in a GeoJSON file.

---

### 7. `tools/renderer.py` — Tool 4: Draw the Maps

This tool creates the big beautiful 4-panel image.

#### Setup

```python
fig = plt.figure(figsize=(18, 10))
fig.patch.set_facecolor("#0d0d1a")
```

**What this does:** Creates a figure that's 18×10 inches with a dark navy background (`#0d0d1a`).

```python
gs = fig.add_gridspec(2, 2, ...)
```

**What this does:** Divides the figure into a 2×2 grid (4 panels).

#### Panel 1 — DEM + Contour Lines (top-left)

```python
im1 = ax1.imshow(dem, cmap="terrain", origin="lower")
ax1.contour(dem, levels=12, colors="white", linewidths=0.3, alpha=0.5)
```

**What this does:**
- Shows the height grid as a colored image. `cmap="terrain"` = green for low, brown for mid, white for high.
- Overlays 12 white contour lines (like a topographic map).

#### Panel 2 — Slope Map (top-right)

```python
slope_cmap = LinearSegmentedColormap.from_list(
    "slope", ["#1d9e75", "#a8e063", "#f5c842", "#e8593c", "#9e1c3c"])
im2 = ax2.imshow(slope, cmap=slope_cmap, vmin=0, vmax=35)
```

**What this does:**
- Shows slope angles as colors
- Custom color scale: green (flat) → yellow (moderate) → red (steep) → dark red (very steep)

#### Panel 3 — Hillshade (bottom-left)

```python
ls = LightSource(azdeg=315, altdeg=45)
rgb = ls.shade(dem, cmap=plt.cm.terrain, vert_exag=3, blend_mode="soft")
```

**What this does:**
- Simulates sunlight hitting the terrain from the northwest at 45° angle
- `vert_exag=3` = exaggerates height by 3× so the 3D effect is more dramatic
- Creates a realistic shaded relief image (like satellite imagery of mountains)

#### Panel 4 — 3D Surface (bottom-right)

```python
ax4 = fig.add_subplot(gs[1, 1], projection="3d")
ax4.plot_surface(X, Y, dem, cmap="terrain", ...)
ax4.view_init(elev=30, azim=225)
```

**What this does:**
- Creates an actual 3D view of the terrain you can see from an angle
- `elev=30` = looking from 30° above
- `azim=225` = camera rotated to see from the southwest

```python
plt.savefig("output/map.png", dpi=180, ...)
```

**What this does:** Saves the whole figure as a high-resolution PNG image (180 DPI = sharp enough for presentations).

**TL;DR:** Draws 4 different views of the terrain (height map, slope map, hillshade, 3D) in one image file.

---

### 8. `tools/reporter.py` — Tool 5: Write the Report

This is the simplest tool — it just formats all the numbers into a nice Markdown document.

```python
elev  = memory.get("elevation", {})
slope = memory.get("slope", {})
bnd   = memory.get("boundary", {})
```

**What this does:** Reads all the results from memory (what previous tools saved).

```python
report = f"""# 🗺️ TOPO-AGENT — Rapport d'Analyse Topographique
...
| Altitude minimale | {elev.get('z_min')} m |
| Altitude maximale | {elev.get('z_max')} m |
...
"""
```

**What this does:** Creates a big string with all the numbers filled in. The `f"""..."""` is a Python f-string — `{elev.get('z_min')}` gets replaced by the actual number.

The report includes:
- **Input data summary** (how many points, grid resolution)
- **Altitude statistics** (min, max, mean)
- **Slope classification table** (% flat, moderate, steep)
- **Risk zones** (number of dangerous areas)
- **Recommendations** (what to do with each zone type)
- **List of output files**

```python
with open("output/report.md", "w") as f:
    f.write(report)
```

**What this does:** Saves the report as a Markdown file.

**TL;DR:** Takes all the numbers from memory, fills them into a template, saves a nice report.

---

### 9. `data/sample.csv` — Example Data

```csv
x,y,z
12.3,15.7,8.2
14.1,18.9,9.5
...
```

Just 25 rows of (x, y, z) coordinates. You can replace this with real survey data — same format, any number of rows.

---

### 10. `requirements.txt` — Dependencies

```
numpy      ← math (arrays, linear algebra)
scipy      ← interpolation + filtering
matplotlib ← drawing charts and maps
shapely    ← geometry (polygons for GeoJSON)
```

These are the ONLY 4 libraries needed. Install with `pip install -r requirements.txt`.

---

### 11. `.gitignore`

Tells git to ignore:
- `__pycache__/` — Python's compiled cache (auto-generated)
- `.venv/` — virtual environment (huge, not needed in repo)
- `output/` — generated files (the agent regenerates them every run)
- `*.npy` — temporary data files

---

## 🔄 How It All Connects — The Full Flow

```
YOU type: python main.py
    │
    ▼
main.py creates TopoAgent and calls agent.run()
    │
    ▼
agent.run() starts the LOOP:
    │
    ├─ Step 1: reason() → memory is empty → need "elevation"
    │           → calls point_cloud.generate_point_cloud()
    │           → creates 2000 random terrain points
    │           → saves to /tmp/xyz.npy
    │           → returns {n_points: 2000, z_min: -0.94, ...}
    │           → memory saves this under "elevation"
    │
    ├─ Step 2: reason() → memory has elevation, missing "slope"
    │           → calls slope.classify_slope()
    │           → loads points, creates 200×200 DEM grid
    │           → calculates slope at every cell
    │           → saves DEM + slope to /tmp/
    │           → returns {flat_pct: 17.6, steep_pct: 53.4, ...}
    │           → memory saves this under "slope"
    │
    ├─ Step 3: reason() → missing "boundary"
    │           → calls boundary.detect_boundaries()
    │           → finds contours at 15° slope threshold
    │           → converts to polygons → merges overlapping ones
    │           → saves output/boundary.geojson
    │           → returns {n_zones: 17}
    │           → memory saves this under "boundary"
    │
    ├─ Step 4: reason() → missing "map"
    │           → calls renderer.render_map()
    │           → draws 4-panel figure (DEM, slope, hillshade, 3D)
    │           → saves output/map.png
    │           → returns {status: "ok", path: "output/map.png"}
    │           → memory saves this under "map"
    │
    ├─ Step 5: reason() → missing "report"
    │           → calls reporter.generate_report()
    │           → reads all memory, fills in markdown template
    │           → saves output/report.md
    │           → returns {status: "ok", path: "output/report.md"}
    │           → memory saves this under "report"
    │
    └─ Step 6: reason() → ALL keys present → returns None → STOP

DONE. 5 steps, ~3 seconds.
```

---

## 🤖 Why Is This "Agentic"?

A regular script would be:
```python
step1()
step2()
step3()
# Hard-coded. No thinking.
```

Our agent does:
```python
while True:
    what_to_do = think()      # inspect memory, decide
    if nothing_to_do: break
    result = do(what_to_do)   # execute the tool
    remember(result)          # save to memory
```

**The difference:**
- The agent **inspects its own state** (memory) to decide what to do
- It doesn't follow a fixed script — it **reasons** about what's missing
- If you add a new tool to the `TOOLS` list, the agent will automatically include it
- If a tool fails, you could add retry logic to `reason()` without changing any tool code

This is the same pattern used by LLM-based agents (like ChatGPT with tools), just simplified for a specific domain.

---

## 📊 Understanding the Output

### `output/map.png` — The 4-Panel Map

| Panel | Position | Shows |
|-------|----------|-------|
| DEM | Top-left | Height colored green→brown→white, with contour lines |
| Slope | Top-right | Slope angle colored green→yellow→red |
| Hillshade | Bottom-left | Simulated sunlight hitting the terrain |
| 3D Surface | Bottom-right | 3D perspective view of the terrain |

### `output/report.md` — The Analysis Report

A Markdown document with tables showing all statistics, a classification of slopes, identification of risk zones, and recommendations for land use.

### `output/boundary.geojson` — The Danger Zones

A GeoJSON file containing polygons for every area with slope ≥ 15°. You can:
- Open it in QGIS
- Upload to geojson.io to view on a map
- Import into any GIS application

---

## 🧪 Key Math Concepts (Even Simpler)

### What is a Gaussian/Bell curve?
`exp(-x²)` makes a hill shape: highest at center (x=0), decreasing smoothly to zero further away. We use this to make realistic terrain hills.

### What is interpolation?
You have 2000 scattered points. You need values on a 200×200 grid. Interpolation = "guess the missing values based on nearby known values." Like filling in a coloring book when you only have some dots.

### What is a gradient?
"How fast is the height changing?" If you walk 1 meter and the ground rises 1 meter = 45° slope. If the ground stays flat = 0° slope. Gradient measures this rate of change.

### What is a contour line?
A line connecting all points at the same value. Like the lines on a topographic hiking map — each line = one altitude. We use them for slope values to find the boundaries of steep zones.

### What is GeoJSON?
A standard file format for geographic shapes (points, lines, polygons). It's just JSON with coordinates. Any mapping software can read it.

---

## ▶️ How to Run

```bash
# Install dependencies (first time only)
cd ~/Desktop/agent-topo
python -m venv .venv
source .venv/bin/activate.fish   # or: source .venv/bin/activate (bash)
pip install -r requirements.txt

# Run with synthetic terrain
python main.py

# Run with your own CSV data
python main.py --csv data/sample.csv
```

---

*TOPO-AGENT — ENSET Challenge 2026*
