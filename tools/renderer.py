"""
Tool 4 — Map Renderer
Generates a polished multi-panel terrain visualization.
"""

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors
from matplotlib.colors import LightSource
import os


def render_map(memory: dict) -> dict:
    dem   = np.load("/tmp/dem.npy")
    slope = np.load("/tmp/slope.npy")
    os.makedirs("output", exist_ok=True)

    # ── Figure setup (dark theme) ──────────────────────────
    fig = plt.figure(figsize=(18, 10))
    fig.patch.set_facecolor("#0d0d1a")
    fig.suptitle("TOPO-AGENT  ·  Terrain Analysis",
                 color="white", fontsize=16, fontweight="bold", y=0.97)

    gs = fig.add_gridspec(2, 2, hspace=0.32, wspace=0.25,
                          left=0.05, right=0.95, top=0.91, bottom=0.05)

    # ── Shared styling ─────────────────────────────────────
    def style_ax(ax, title):
        ax.set_facecolor("#0d0d1a")
        ax.set_title(title, color="white", fontsize=11, pad=8)
        ax.tick_params(colors="gray", labelsize=8)
        for s in ax.spines.values():
            s.set_edgecolor("#333")

    # ── Panel 1 — DEM + Contours ───────────────────────────
    ax1 = fig.add_subplot(gs[0, 0])
    im1 = ax1.imshow(dem, cmap="terrain", origin="lower",
                     extent=[0, 100, 0, 100])
    ax1.contour(dem, levels=12, colors="white", linewidths=0.3, alpha=0.5,
                extent=[0, 100, 0, 100])
    cb1 = plt.colorbar(im1, ax=ax1, fraction=0.046, pad=0.04)
    cb1.set_label("Elevation (m)", color="gray", fontsize=9)
    cb1.ax.tick_params(colors="gray", labelsize=8)
    style_ax(ax1, "DEM — Digital Elevation Model")

    # ── Panel 2 — Slope Map ────────────────────────────────
    ax2 = fig.add_subplot(gs[0, 1])
    slope_cmap = mcolors.LinearSegmentedColormap.from_list(
        "slope", ["#1d9e75", "#a8e063", "#f5c842", "#e8593c", "#9e1c3c"])
    im2 = ax2.imshow(slope, cmap=slope_cmap, origin="lower",
                     vmin=0, vmax=35, extent=[0, 100, 0, 100])
    cb2 = plt.colorbar(im2, ax=ax2, fraction=0.046, pad=0.04)
    cb2.set_label("Slope (°)", color="gray", fontsize=9)
    cb2.ax.tick_params(colors="gray", labelsize=8)
    style_ax(ax2, "Slope Classification Map")

    # ── Panel 3 — Hillshade ────────────────────────────────
    ax3 = fig.add_subplot(gs[1, 0])
    ls = LightSource(azdeg=315, altdeg=45)
    hillshade = ls.hillshade(dem, vert_exag=3)
    rgb = ls.shade(dem, cmap=plt.cm.terrain, vert_exag=3,
                   blend_mode="soft")
    ax3.imshow(rgb, origin="lower", extent=[0, 100, 0, 100])
    ax3.contour(dem, levels=10, colors="black", linewidths=0.25, alpha=0.4,
                extent=[0, 100, 0, 100])
    style_ax(ax3, "Hillshade + Elevation")

    # ── Panel 4 — 3D Surface ──────────────────────────────
    ax4 = fig.add_subplot(gs[1, 1], projection="3d")
    ax4.set_facecolor("#0d0d1a")
    res = dem.shape[0]
    X = np.linspace(0, 100, res)
    Y = np.linspace(0, 100, res)
    X, Y = np.meshgrid(X, Y)
    stride = max(1, res // 60)
    ax4.plot_surface(X, Y, dem, cmap="terrain",
                     rstride=stride, cstride=stride,
                     linewidth=0, antialiased=True, alpha=0.9)
    ax4.set_xlabel("X", color="gray", fontsize=8)
    ax4.set_ylabel("Y", color="gray", fontsize=8)
    ax4.set_zlabel("Z (m)", color="gray", fontsize=8)
    ax4.set_title("3-D Surface", color="white", fontsize=11, pad=2)
    ax4.tick_params(colors="gray", labelsize=7)
    ax4.xaxis.pane.fill = False
    ax4.yaxis.pane.fill = False
    ax4.zaxis.pane.fill = False
    ax4.xaxis.pane.set_edgecolor("#222")
    ax4.yaxis.pane.set_edgecolor("#222")
    ax4.zaxis.pane.set_edgecolor("#222")
    ax4.view_init(elev=30, azim=225)

    # ── Save ───────────────────────────────────────────────
    plt.savefig("output/map.png", dpi=180, bbox_inches="tight",
                facecolor=fig.get_facecolor())
    plt.close()

    return {"status": "ok", "path": "output/map.png"}
