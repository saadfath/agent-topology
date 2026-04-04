"""
TOPO-AGENT — Agent Core
Autonomous reasoning loop with tool dispatch.
"""

import time
from agent.memory import Memory
from tools.point_cloud import generate_point_cloud
from tools.slope import classify_slope
from tools.boundary import detect_boundaries
from tools.renderer import render_map
from tools.reporter import generate_report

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
        "name": "generate_report",
        "key":  "report",
        "desc": "Generate Markdown analysis report",
        "fn":   generate_report,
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
        print(f"  {C['dim']}output/map.png · output/report.md · output/boundary.geojson{C['reset']}\n")
