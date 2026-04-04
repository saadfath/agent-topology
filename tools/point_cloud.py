"""
Tool 1 — Point Cloud Generation / CSV Ingestion
Generates synthetic terrain or loads a user-provided CSV.
"""

import numpy as np
import os


def generate_point_cloud(memory: dict) -> dict:
    csv_path = memory.get("csv_path")

    if csv_path and os.path.exists(csv_path):
        # ── Load from CSV ──────────────────────────────────
        data = np.genfromtxt(csv_path, delimiter=",", skip_header=1)
        x, y, z = data[:, 0], data[:, 1], data[:, 2]
    else:
        # ── Synthetic dual-peak + ridge terrain ────────────
        np.random.seed(7)
        n = 2000
        x = np.random.uniform(0, 100, n)
        y = np.random.uniform(0, 100, n)

        # Peak 1 — broad hill
        z1 = 28 * np.exp(-((x - 30)**2 + (y - 40)**2) / 300)
        # Peak 2 — sharp summit
        z2 = 22 * np.exp(-((x - 72)**2 + (y - 65)**2) / 150)
        # Ridge connecting peaks
        ridge = 10 * np.exp(-((y - (0.6 * x + 15))**2) / 120)
        # Noise
        noise = np.random.normal(0, 0.35, n)

        z = z1 + z2 + ridge + noise

    np.save("/tmp/xyz.npy", np.stack([x, y, z]))

    return {
        "n_points": len(x),
        "z_min":  round(float(z.min()), 2),
        "z_max":  round(float(z.max()), 2),
        "z_mean": round(float(z.mean()), 2),
    }
