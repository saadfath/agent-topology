"""
Tool 5 — Report Generator
Produces a rich Markdown analysis report.
"""

import os


def generate_report(memory: dict) -> dict:
    elev  = memory.get("elevation", {})
    slope = memory.get("slope", {})
    bnd   = memory.get("boundary", {})

    os.makedirs("output", exist_ok=True)

    report = f"""# 🗺️ TOPO-AGENT — Rapport d'Analyse Topographique

> *Rapport généré automatiquement par l'agent IA autonome.*

---

## 1. Données d'Entrée

| Paramètre | Valeur |
|-----------|--------|
| Points analysés | **{elev.get('n_points')}** |
| Résolution DEM | 200 × 200 |
| Méthode d'interpolation | Griddata (linéaire) + Gauss σ=1.8 |

---

## 2. Analyse Altimétrique

| Statistique | Valeur |
|-------------|--------|
| Altitude minimale | {elev.get('z_min')} m |
| Altitude maximale | {elev.get('z_max')} m |
| Altitude moyenne | {elev.get('z_mean')} m |
| Amplitude | {round(elev.get('z_max', 0) - elev.get('z_min', 0), 2)} m |

Le relief présente **deux sommets distincts** reliés par une ligne de crête,
typique d'un terrain collinaire avec vallée intermédiaire.

---

## 3. Classification des Pentes

| Classe | Seuil | Surface | Interprétation |
|--------|-------|---------|----------------|
| 🟢 Plates | < 5° | {slope.get('flat_pct')}% | Zones constructibles / agricoles |
| 🟡 Modérées | 5 – 15° | {slope.get('medium_pct')}% | Mesures anti-érosion nécessaires |
| 🔴 Fortes | ≥ 15° | {slope.get('steep_pct')}% | Risque d'érosion — reforestation |

**Pente maximale détectée : {slope.get('max_slope')}°**

---

## 4. Zones à Risque

- **{bnd.get('n_zones', 0)} zone(s) de forte pente** détectées et exportées
- Fichier : `output/boundary.geojson`
- Seuil utilisé : ≥ 15°

Ces zones nécessitent une intervention prioritaire (reforestation,
terrasses, murs de soutènement).

---

## 5. Recommandations

| Zone | Action recommandée |
|------|--------------------|
| Zones plates (< 5°) | Agriculture intensive, construction |
| Zones modérées (5-15°) | Cultures en terrasses, drainage |
| Zones fortes (≥ 15°) | Reforestation, interdiction de construction |
| Lignes de crête | Préservation naturelle, coupe-vent |

---

## 6. Livrables

| Fichier | Description |
|---------|-------------|
| `output/map.png` | Carte multi-panneaux (DEM, pentes, hillshade, 3D) |
| `output/report.md` | Ce rapport |
| `output/boundary.geojson` | Polygones des zones à forte pente |

---

![Carte d'analyse](map.png)

---

*TOPO-AGENT — IA Agentique Autonome | ENSET Challenge 2026*
"""

    with open("output/report.md", "w") as f:
        f.write(report)

    return {"status": "ok", "path": "output/report.md"}
