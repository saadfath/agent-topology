"""
Tool 2 — Slope Classification
Interpolates a DEM from point cloud, computes slope gradient map.
"""

import numpy as np
from scipy.interpolate import griddata
from scipy.ndimage import gaussian_filter


def classify_slope(memory: dict) -> dict:
    xyz = np.load("/tmp/xyz.npy")
    x, y, z = xyz[0], xyz[1], xyz[2]

    # ── DEM interpolation ──────────────────────────────────
    res = 200  # grid resolution
    xi = np.linspace(0, 100, res)
    yi = np.linspace(0, 100, res)
    xi_g, yi_g = np.meshgrid(xi, yi)
    dem = griddata((x, y), z, (xi_g, yi_g), method="linear")
    dem = gaussian_filter(np.nan_to_num(dem, nan=0.0), sigma=1.8)

    # ── Slope from gradient ────────────────────────────────
    cell = xi[1] - xi[0]
    dy, dx = np.gradient(dem, cell)
    slope = np.degrees(np.arctan(np.sqrt(dx**2 + dy**2)))

    np.save("/tmp/dem.npy", dem)
    np.save("/tmp/slope.npy", slope)

    flat   = float(np.sum(slope < 5))   / slope.size * 100
    medium = float(np.sum((slope >= 5) & (slope < 15))) / slope.size * 100
    steep  = float(np.sum(slope >= 15)) / slope.size * 100

    return {
        "flat_pct":   round(flat, 1),
        "medium_pct": round(medium, 1),
        "steep_pct":  round(steep, 1),
        "max_slope":  round(float(slope.max()), 1),
    }
