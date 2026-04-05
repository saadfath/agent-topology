"""
TOPO-AGENT — Agent Core
Autonomous reasoning loop with tool dispatch.

The agent operates in a continuous Perception → Reasoning → Action cycle:
1. Perception: Check memory state to see what's been completed
2. Reasoning: Decide which tool to execute next
3. Action: Call the appropriate tool and store results
4. Repeat until all tasks are complete
"""

import time
from agent.memory import Memory
from tools.point_cloud import generate_point_cloud
from tools.slope import classify_slope
from tools.boundary import detect_boundaries
from tools.renderer import render_map
from tools.stl_exporter import export_stl_model      # 3D terrain model export (STL)
from tools.plotly_3d import generate_interactive_3d   # Interactive 3D web visualization
from tools.csv_exporter import export_csv             # Professional CSV export
from tools.reporter import generate_report
from tools.ai_boundary import detect_boundaries_ai    # AI-enhanced boundary detection (MCP)
from tools.ai_reporter import generate_report_ai      # AI-enhanced report generation (MCP)
from tools.drive_uploader import upload_to_drive      # Google Drive backup (MCP)
from tools.sheets_logger import log_to_sheets         # Google Sheets logging (MCP)

# ── ANSI colors (no deps) ──────────────────────────────────
C = {
    "reset":  "\033[0m",
    "bold":   "\033[1m",
    "dim":    "\033[2m",
    "green":  "\033[92m",
    "cyan":   "\033[96m",
    "yellow": "\033[93m",
    "mag":    "\033[95m",
    "red":    "\033[91m",
    "blue":   "\033[94m",
    "gray":   "\033[90m",
}

BANNER = f"""
{C['cyan']}{C['bold']}╔══════════════════════════════════════════════════╗
║          TOPO-AGENT  ·  Agentic Terrain AI       ║
║       ──────────────────────────────────────      ║
║   Autonomous topographic analysis & mapping       ║
║              ENSET Challenge 2026                 ║
╚══════════════════════════════════════════════════╝{C['reset']}
"""

# ── Tool registry ──────────────────────────────────────────
# Each tool is registered with:
# - name: Function identifier
# - key: Memory key to check if tool has been executed
# - desc: Human-readable description of what the tool does
# - fn: The actual function to call
#
# Tools are executed sequentially in the order listed below.
# The agent will automatically execute each tool once.
TOOLS = [
    {
        "name": "generate_point_cloud",
        "key":  "elevation",
        "desc": "Generate / load terrain point cloud",
        "fn":   generate_point_cloud,
    },
    {
        "name": "classify_slope",
        "key":  "slope",
        "desc": "Interpolate DEM & classify slopes",
        "fn":   classify_slope,
    },
    {
        "name": "detect_boundaries",
        "key":  "boundary",
        "desc": "Extract steep-zone boundaries → GeoJSON",
        "fn":   detect_boundaries,
    },
    {
        "name": "render_map",
        "key":  "map",
        "desc": "Render DEM + slope + 3-D surface maps",
        "fn":   render_map,
    },
    {
        "name": "export_stl_model",
        "key":  "stl",
        "desc": "Export 3D terrain model as STL file",
        "fn":   export_stl_model,
    },
    {
        "name": "generate_interactive_3d",
        "key":  "plotly3d",
        "desc": "Generate interactive 3D web visualization (Plotly)",
        "fn":   generate_interactive_3d,
    },
    {
        "name": "export_csv",
        "key":  "csv",
        "desc": "Export professional CSV (Covadis/AutoCAD/QGIS)",
        "fn":   export_csv,
    },
    {
        "name": "generate_report",
        "key":  "report",
        "desc": "Generate Markdown analysis report",
        "fn":   generate_report,
    },
    {
        "name": "detect_boundaries_ai",
        "key":  "ai_boundary",
        "desc": "AI-enhanced boundary risk assessment (MCP + Gemini)",
        "fn":   detect_boundaries_ai,
    },
    {
        "name": "generate_report_ai",
        "key":  "ai_report",
        "desc": "AI-written professional report (MCP + Gemini)",
        "fn":   generate_report_ai,
    },
    {
        "name": "upload_to_drive",
        "key":  "drive_upload",
        "desc": "Backup results to Google Drive (MCP + Google Drive)",
        "fn":   upload_to_drive,
    },
    {
        "name": "log_to_sheets",
        "key":  "sheets_log",
        "desc": "Log analysis history to Google Sheets (MCP + Google Sheets)",
        "fn":   log_to_sheets,
    },
]


class TopoAgent:
    """Pure AI agent — reason → act → remember loop."""

    def __init__(self, csv_path: str | None = None):
        self.memory = Memory()
        if csv_path:
            self.memory.update("csv_path", csv_path)

    # ── Reasoning ──────────────────────────────────────────
    def reason(self) -> dict | None:
        """Return the next tool to execute, or None if done."""
        for tool in TOOLS:
            if not self.memory.has(tool["key"]):
                return tool
        return None

    # ── Main loop ──────────────────────────────────────────
    def run(self):
        print(BANNER)
        total_start = time.time()
        step = 0

        while True:
            tool = self.reason()
            if tool is None:
                break

            step += 1
            name = tool["name"]
            desc = tool["desc"]

            print(f"  {C['yellow']}▸ Step {step}{C['reset']}  "
                  f"{C['bold']}{name}(){C['reset']}  "
                  f"{C['dim']}— {desc}{C['reset']}")

            t0 = time.time()
            result = tool["fn"](self.memory.state)
            dt = time.time() - t0

            self.memory.update(tool["key"], result)

            # pretty-print result
            for k, v in result.items():
                print(f"           {C['gray']}{k}: {v}{C['reset']}")
            print(f"           {C['green']}✓ done in {dt:.2f}s{C['reset']}\n")

        total = time.time() - total_start

        print(f"{C['cyan']}{'─' * 52}{C['reset']}")
        print(f"  {C['green']}{C['bold']}✔ Agent completed — {step} steps in {total:.2f}s{C['reset']}")
        print(f"  {C['dim']}output/map.png · output/report.md · output/boundary.geojson{C['reset']}")
        print(f"  {C['dim']}output/terrain_3d.stl · output/terrain_3d_interactive.html{C['reset']}")
        print(f"  {C['dim']}output/terrain_analysis.csv · output/report_ai_enhanced.md{C['reset']}\n")
