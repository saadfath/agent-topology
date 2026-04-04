# 🗺️ TOPO-AGENT — Agentic Terrain Analysis

> **Pure AI agent** for autonomous topographic surveying, slope classification, and terrain mapping.  
> No robot. No hardware. Just the agentic core.

---

## Architecture

```
[User Input: CSV or auto-generate]
              ↓
        [AGENT CORE]
        ┌─────────────────────────────────┐
        │  memory = {}                    │
        │  WHILE not DONE:                │
        │    decision = reason()          │
        │    result   = tool(memory)      │
        │    memory  += result            │
        └─────────────────────────────────┘
              ↓
    ┌─────────┴──────────┐
    ↓       ↓       ↓       ↓       ↓
[Tool1] [Tool2] [Tool3] [Tool4] [Tool5]
Point   Slope   Boundary Map     Report
Cloud   Classify Detect  Render  Generate
    └─────────┬──────────┘
              ↓
        [output/]
        map.png · report.md · boundary.geojson
```

## Quick Start

```bash
pip install -r requirements.txt
python main.py                        # synthetic terrain
python main.py --csv data/sample.csv  # from CSV
```

## Output

| File | Description |
|------|-------------|
| `output/map.png` | 4-panel visualization (DEM, slope, hillshade, 3D) |
| `output/report.md` | Full analysis report in Markdown |
| `output/boundary.geojson` | Steep-zone polygons (≥ 15°) |

## Tools

| # | Tool | Function |
|---|------|----------|
| 1 | **Point Cloud** | Generate synthetic terrain or load CSV |
| 2 | **Slope Classify** | DEM interpolation + gradient slope map |
| 3 | **Boundary Detect** | Extract steep zones → GeoJSON polygons |
| 4 | **Map Render** | 4-panel terrain visualization |
| 5 | **Report Generate** | Markdown analysis report |

## Tech Stack

- **Python 3.10+** — core runtime
- **NumPy / SciPy** — numerical computing + interpolation
- **Matplotlib** — visualization
- **Shapely** — geometric analysis + GeoJSON

---

*TOPO-AGENT — ENSET Challenge 2026*
