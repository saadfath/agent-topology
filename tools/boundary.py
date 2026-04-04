"""
Tool 3 — Boundary Detection → GeoJSON
Extracts steep-zone polygons from slope data using contour detection.
"""

import numpy as np
import json
import os


def detect_boundaries(memory: dict) -> dict:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from shapely.geometry import Polygon, mapping, MultiPolygon
    from shapely.ops import unary_union

    slope = np.load("/tmp/slope.npy")
    os.makedirs("output", exist_ok=True)

    # ── Extract steep-zone contours (slope ≥ 15°) ─────────
    fig, ax = plt.subplots()
    cs = ax.contour(slope, levels=[15.0])
    plt.close(fig)

    polygons = []
    # allsegs[i] = list of Nx2 arrays for level i
    for level_segs in cs.allsegs:
        for coords in level_segs:
            if len(coords) >= 4:
                try:
                    poly = Polygon(coords)
                    if poly.is_valid and poly.area > 10:
                        polygons.append(poly)
                except Exception:
                    continue

    # ── Merge overlapping polygons ─────────────────────────
    if polygons:
        merged = unary_union(polygons)
        if isinstance(merged, Polygon):
            merged = MultiPolygon([merged])
    else:
        merged = MultiPolygon()

    # ── Build GeoJSON ──────────────────────────────────────
    features = []
    for i, poly in enumerate(merged.geoms):
        features.append({
            "type": "Feature",
            "properties": {
                "id": i + 1,
                "zone": "steep",
                "slope_threshold": "≥ 15°",
            },
            "geometry": mapping(poly),
        })

    geojson = {
        "type": "FeatureCollection",
        "features": features,
    }

    with open("output/boundary.geojson", "w") as f:
        json.dump(geojson, f, indent=2)

    return {
        "n_zones":  len(features),
        "path":     "output/boundary.geojson",
    }
