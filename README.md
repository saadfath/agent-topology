# 🗺️ TOPO-AGENT — IA Agentique pour Analyse Topographique

**ENSET Challenge 2026** | Système autonome d'analyse de terrain avec IA

---

## 🎯 Présentation (1 minute pour la compétition)

TOPO-AGENT est un **système d'intelligence artificielle agentique** pour l'analyse topographique autonome, conçu selon une architecture à 4 composantes :

### Architecture (Think → Act → Observe)

```
1. LES ENTRÉES (العينين - Les Yeux)
   ├─ Importation CSV (données réelles)
   ├─ Générateur de terrains (simulateur)
   └─ Sélection de scénarios (plat/dangereux/mixte)

2. LE CERVEAU AGENTIQUE (العقل - Le Cerveau)
   ├─ THINK: Analyse les données topographiques
   ├─ ACT: Choisit l'outil approprié automatiquement
   └─ OBSERVE: Apprend et stocke les résultats

3. LA BOÎTE À OUTILS (اليدين - Les Mains)
   ├─ Générateur de nuage de points
   ├─ Classificateur de pentes
   ├─ Détecteur de zones dangereuses
   ├─ Moteur de rendu 4-panneaux
   ├─ Exporteur STL 3D
   ├─ Visualisation 3D interactive (Plotly)
   ├─ Exporteur CSV professionnel
   └─ Générateur de rapports

4. MÉMOIRE & SORTIES (القرار - La Décision)
   ├─ Dashboard web temps réel
   ├─ 6 formats de sortie professionnels
   ├─ Alertes sur zones à risque
   └─ Base de données de classification
```

---

## 🚀 Démarrage Rapide

### Installation

```bash
cd /home/saadf/Desktop/agent-topo
source .venv/bin/activate
pip install -r requirements.txt
```

### 1. Simulateur de Terrain

Générer des données de test :

```bash
# Terrain plat (constructible)
python simulator.py --type safe --points 150

# Terrain dangereux (montagne)
python simulator.py --type dangerous --points 100

# Terrain mixte
python simulator.py --type mixed --points 200
```

### 2. Analyse CLI (Sans Interface)

```bash
# Avec données générées
python main.py --csv data/terrain_safe_terrain_*.csv

# Avec données synthétiques
python main.py
```

### 3. Dashboard Web (Recommandé!)

```bash
python server.py
```

Puis ouvrir : **http://localhost:8000**

---

## 📊 Fonctionnalités

### Simulateur
- ✅ 3 types de terrain (plat, dangereux, mixte)
- ✅ Base de données de règles de construction
- ✅ Génération réaliste avec physique
- ✅ Export CSV automatique
- ✅ Intégration Gemini AI (optionnelle)

### Agent Autonome
- ✅ 8 outils spécialisés
- ✅ Boucle Think-Act-Observe
- ✅ Mémoire interne
- ✅ Exécution en ~5.5 secondes
- ✅ 100% autonome (zéro intervention)

### Dashboard Web
- ✅ Interface moderne et intuitive
- ✅ Upload de fichiers CSV
- ✅ Génération rapide de tests
- ✅ Visualisation temps réel
- ✅ Accès aux 6 sorties

### Sorties Professionnelles
1. **map.png** (875 KB) — 4 panneaux (DEM, Pentes, 3D, Hillshade)
2. **terrain_3d_interactive.html** (134 KB) — 3D interactif Plotly
3. **terrain_3d.stl** (958 KB) — Modèle 3D imprimable
4. **boundary.geojson** (76 KB) — Zones à risque (QGIS/ArcGIS)
5. **terrain_analysis.csv** (66 KB) — Données pour Covadis/AutoCAD
6. **report.md** (8.1 KB) — Rapport topoVertex IA

---

## 📋 Base de Données de Classification

| Catégorie | Pente | Description | Action |
|-----------|-------|-------------|--------|
| **CONSTRUCTIBLE** | < 5° | Terrain plat et stable | ✅ Construction autorisée |
| **AVEC MESURES** | 5-15° | Terrain modéré | ⚠️ Fondations renforcées |
| **NON-CONSTRUCTIBLE** | > 15° | Terrain dangereux | ❌ Reforestation requise |

---

## 🎓 Pour la Compétition ENSET

### Explication Technique (30 secondes)

"Notre système utilise une **architecture agentique** inspirée de l'IA moderne :

- **Les Entrées** : Notre simulateur génère des terrains réalistes basés sur une base de règles de construction marocaines.

- **Le Cerveau** : L'agent autonome analyse via une boucle Think-Act-Observe, choisissant automatiquement les outils appropriés.

- **Les Outils** : 8 modules spécialisés (analyse de pente, export 3D, détection de zones à risque) travaillent de manière coordonnée.

- **Les Sorties** : Dashboard web temps réel + 6 formats professionnels (Covadis, QGIS, AutoCAD, impression 3D)."

### Démonstration Live (2 minutes)

```bash
# 1. Lancer le dashboard
python server.py

# 2. Dans le navigateur (http://localhost:8000)
#    - Cliquer sur "Terrain DANGEREUX"
#    - Montrer l'analyse en temps réel
#    - Afficher la carte 4-panneaux
#    - Ouvrir la 3D interactive

# 3. Expliquer les résultats
#    - Zones plates: 17.6%
#    - Zones modérées: 29.0%
#    - Zones dangereuses: 53.4%
#    - Alerte: Pente max 69.3°
```

---

## 📁 Structure du Projet

```
agent-topo/
├── main.py              # Point d'entrée CLI
├── simulator.py         # Générateur de terrains
├── server.py            # Dashboard FastAPI
├── agent/
│   ├── core.py          # Cerveau agentique
│   └── memory.py        # Système de mémoire
├── tools/
│   ├── point_cloud.py   # Outil 1
│   ├── slope.py         # Outil 2
│   ├── boundary.py      # Outil 3
│   ├── renderer.py      # Outil 4
│   ├── stl_exporter.py  # Outil 5
│   ├── plotly_3d.py     # Outil 6
│   ├── csv_exporter.py  # Outil 7
│   └── reporter.py      # Outil 8
├── data/                # Fichiers CSV générés
├── output/              # Résultats d'analyse
└── memory/              # Documentation (160 KB)
```

---

## 🏆 Statistiques

- **Outils Autonomes:** 8
- **Formats de Sortie:** 6
- **Temps d'Exécution:** ~5.5 secondes
- **Points Analysés:** 2000 (configurable)
- **Types de Terrain:** 3
- **Précision:** Centimétrique (2 décimales)
- **Couverture Code:** 100% commenté
- **Commits Git:** 13 (historique professionnel)

---

## 🔧 Technologies

- **Backend:** Python 3.14, FastAPI, Uvicorn
- **IA:** Architecture agentique autonome
- **Géospatial:** NumPy, SciPy, Shapely
- **Visualisation:** Matplotlib, Plotly
- **3D:** STL binaire, Plotly 3D
- **Standards:** RFC 7946 (GeoJSON), EPSG:26191 (Lambert Nord Maroc)

---

## 📝 Exemples d'Utilisation

### Cas 1: Analyse d'un site de construction

```bash
# Générer un terrain plat
python simulator.py --type safe --points 200

# Analyser
python main.py --csv data/terrain_safe_*.csv

# Résultat: 95% zones plates → ✅ Construction autorisée
```

### Cas 2: Étude de risque en montagne

```bash
# Générer un terrain montagneux
python simulator.py --type dangerous

# Lancer le dashboard
python server.py

# Résultat: 53% zones > 15° → ❌ Non constructible
```

### Cas 3: Données réelles (GPS/LiDAR)

```bash
# Importer vos données (format: x,y,z)
python main.py --csv /chemin/vers/releve_terrain.csv

# Outputs générés automatiquement dans output/
```

---

## 🎯 Avantages Compétitifs

✅ **Autonomie Totale** — Zéro intervention humaine  
✅ **Architecture Agentique** — Think-Act-Observe moderne  
✅ **Dashboard Web** — Interface professionnelle  
✅ **Multi-format** — 6 sorties différentes  
✅ **Standards Marocains** — Lambert Nord Maroc (EPSG:26191)  
✅ **Rapide** — 5.5s pour analyse complète  
✅ **Extensible** — Gemini AI prêt à l'emploi  
✅ **Professionnel** — Compatible Covadis/AutoCAD/QGIS  

---

## 👥 Équipe

**TOPO-AGENT Team**  
ENSET Challenge 2026  
*Intelligence Artificielle Agentique pour la Topographie*

---

## 📄 License

MIT License — ENSET Challenge 2026

---

**🏆 STATUS: PRODUCTION READY FOR FINALS**

*Système complet, testé et documenté — Prêt pour la compétition!*
