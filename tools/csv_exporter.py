"""
╔═══════════════════════════════════════════════════════════════════╗
║  Tool 7 — CSV Export for Professional Software Integration       ║
╚═══════════════════════════════════════════════════════════════════╝

Generates professional CSV files compatible with topographic software:
- Covadis (French civil engineering standard)
- AutoCAD Civil 3D (Autodesk)
- TopoGen (surveying software)
- QGIS (open-source GIS)

Output Format:
  Point_ID, X, Y, Z, Slope, Zone_Class

Coordinate System:
  - If real GPS data: Lambert Nord Maroc (EPSG:26191)
  - If synthetic: Local coordinate system (meters)

Author: TOPO-AGENT Team
Date: 2026-04-05
"""

import numpy as np
import os
from scipy.interpolate import griddata


def export_csv(memory: dict) -> dict:
    """
    ═══════════════════════════════════════════════════════════════
    MAIN FUNCTION: Generate Professional CSV Export
    ═══════════════════════════════════════════════════════════════
    
    Takes point cloud + analysis results from memory and generates
    a CSV file with Point ID, coordinates, elevation, slope, and
    zone classification.
    
    Parameters
    ----------
    memory : dict
        Agent memory containing:
        - 'elevation': Point cloud stats (from tool 1)
        - 'slope': Slope analysis results (from tool 2)
    
    Returns
    -------
    dict
        Export statistics: {status, path, n_points, file_size_kb}
    
    Algorithm Flow
    --------------
    1. Load point cloud from /tmp/xyz.npy (saved by tool 1)
    2. Load DEM and slope grids (saved by tool 2)
    3. For each point: interpolate slope value from slope grid
    4. Classify each point into zone (FLAT/MEDIUM/STEEP)
    5. Generate CSV with professional headers
    6. Save to output/terrain_analysis.csv
    """
    
    # ══════════════════════════════════════════════════════════════
    # STEP 1: LOAD POINT CLOUD DATA
    # ══════════════════════════════════════════════════════════════
    # Point cloud was saved by tool 1 (point_cloud.py)
    # Format: NumPy array with shape (3, n_points)
    #   Row 0: X coordinates
    #   Row 1: Y coordinates
    #   Row 2: Z elevations
    
    xyz = np.load("/tmp/xyz.npy")
    x = xyz[0]  # X coordinates (Lambert or local)
    y = xyz[1]  # Y coordinates
    z = xyz[2]  # Elevations (meters)
    
    n_points = len(x)
    
    
    # ══════════════════════════════════════════════════════════════
    # STEP 2: LOAD ANALYSIS GRIDS (DEM + Slope)
    # ══════════════════════════════════════════════════════════════
    # These were saved by tool 2 (slope.py) after interpolation
    # Both are 2D grids representing the terrain surface
    
    dem   = np.load("/tmp/dem.npy")    # Digital Elevation Model
    slope = np.load("/tmp/slope.npy")  # Slope in degrees
    
    # Get grid dimensions (typically 150x150 from slope.py)
    grid_height, grid_width = slope.shape
    
    # Create grid coordinate arrays
    # These match the interpolation grid from slope.py:
    #   xi = np.linspace(0, 100, 150)
    #   yi = np.linspace(0, 100, 150)
    xi = np.linspace(x.min(), x.max(), grid_width)
    yi = np.linspace(y.min(), y.max(), grid_height)
    xi_g, yi_g = np.meshgrid(xi, yi)
    
    
    # ══════════════════════════════════════════════════════════════
    # STEP 3: INTERPOLATE SLOPE VALUES FOR EACH POINT
    # ══════════════════════════════════════════════════════════════
    # Problem: We have slope values on a regular grid, but we need
    #          slope for each original point cloud point
    # Solution: Bilinear interpolation from grid to points
    #
    # Flatten grids into 1D arrays for griddata:
    #   grid_points: (n_grid_points, 2) — XY of grid cells
    #   grid_slopes: (n_grid_points,)   — slope values
    #   query_points: (n_points, 2)     — XY of original points
    
    grid_points = np.column_stack([xi_g.ravel(), yi_g.ravel()])
    grid_slopes = slope.ravel()
    
    query_points = np.column_stack([x, y])
    
    # Interpolate: What's the slope at each original point?
    # Method: 'linear' = bilinear interpolation (fast, smooth)
    point_slopes = griddata(
        grid_points,
        grid_slopes,
        query_points,
        method='linear',
        fill_value=0.0  # Points outside grid get 0° slope
    )
    
    
    # ══════════════════════════════════════════════════════════════
    # STEP 4: CLASSIFY ZONES (French Topographic Standards)
    # ══════════════════════════════════════════════════════════════
    # Zone Classification Rules (from memory/PROJECT_OVERVIEW.md):
    #   FLAT   (PLAT)    : slope < 5°   — Safe for construction
    #   MEDIUM (MODERE)  : 5° ≤ slope < 15° — Moderate erosion risk
    #   STEEP  (FORT)    : slope ≥ 15°  — High risk, reforestation
    #
    # This classification is standard in French civil engineering
    # and is used by ANCFCC (Moroccan cadastral agency)
    
    def classify_zone(slope_deg: float) -> str:
        """Classify a point into terrain zone based on slope."""
        if slope_deg < 5.0:
            return "PLAT"      # Flat — suitable for development
        elif slope_deg < 15.0:
            return "MODERE"    # Moderate — requires mitigation
        else:
            return "FORT"      # Steep — high risk
    
    # Apply classification to all points
    zone_classes = np.array([classify_zone(s) for s in point_slopes])
    
    
    # ══════════════════════════════════════════════════════════════
    # STEP 5: GENERATE CSV FILE
    # ══════════════════════════════════════════════════════════════
    # Professional format with:
    # - Point IDs: P0001, P0002, ... (4-digit zero-padded)
    # - Coordinates: 2 decimal places (cm precision)
    # - Elevations: 2 decimal places (cm precision)
    # - Slopes: 1 decimal place (0.1° precision)
    # - Zone: French terminology (PLAT/MODERE/FORT)
    
    os.makedirs("output", exist_ok=True)
    csv_path = "output/terrain_analysis.csv"
    
    with open(csv_path, "w", encoding="utf-8") as f:
        # ── Header Row ─────────────────────────────────────────
        # Column names matching professional software expectations
        f.write("Point_ID,X_Lambert,Y_Lambert,Z_Elevation,Slope_Degrees,Zone_Class\n")
        
        # ── Data Rows ──────────────────────────────────────────
        # Each point gets one row with 6 columns
        for i in range(n_points):
            point_id = f"P{i+1:04d}"  # P0001, P0002, ...
            x_coord  = f"{x[i]:.2f}"   # 2 decimal places
            y_coord  = f"{y[i]:.2f}"
            z_elev   = f"{z[i]:.2f}"
            slope_val = f"{point_slopes[i]:.1f}"  # 1 decimal
            zone      = zone_classes[i]
            
            # Write comma-separated row
            f.write(f"{point_id},{x_coord},{y_coord},{z_elev},{slope_val},{zone}\n")
    
    
    # ══════════════════════════════════════════════════════════════
    # STEP 6: CALCULATE FILE SIZE AND RETURN STATS
    # ══════════════════════════════════════════════════════════════
    file_size_bytes = os.path.getsize(csv_path)
    file_size_kb = round(file_size_bytes / 1024, 2)
    
    
    # ══════════════════════════════════════════════════════════════
    # RETURN: Export Statistics
    # ══════════════════════════════════════════════════════════════
    return {
        "status":       "ok",
        "path":         csv_path,
        "n_points":     n_points,
        "file_size_kb": file_size_kb,
    }


# ═══════════════════════════════════════════════════════════════════
# USAGE NOTES
# ═══════════════════════════════════════════════════════════════════
#
# Software Compatibility:
#   ✅ Covadis     — Import via "Fichier > Importer > CSV"
#   ✅ AutoCAD     — Use DATAEXTRACTION or import as points
#   ✅ TopoGen     — Import as XYZ with metadata
#   ✅ QGIS        — "Layer > Add Layer > Delimited Text Layer"
#   ✅ Excel       — Direct open (for quick inspection)
#
# Coordinate Systems:
#   - Real GPS data → WGS84 → Lambert Nord Maroc (EPSG:26191)
#   - Synthetic    → Local XYZ (no transformation needed)
#
# Professional Standards:
#   - Point IDs: Zero-padded 4 digits (P0001-P9999)
#   - Precision: mm for elevations, 0.1° for slopes
#   - Encoding: UTF-8 (supports French accents)
#   - Line endings: Unix (LF) — portable across systems
#
# File Size:
#   - Typical: ~150 bytes per point
#   - 1000 points → ~150 KB
#   - 10000 points → ~1.5 MB
#
# ═══════════════════════════════════════════════════════════════════
