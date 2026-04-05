#!/usr/bin/env python3
"""
═══════════════════════════════════════════════════════════════════
TOPO-AGENT SIMULATOR — Générateur de Terrains de Test
═══════════════════════════════════════════════════════════════════

Script simple pour générer des fichiers CSV de test avec différents
scénarios de terrain (constructible ou non).

Usage:
    python simulator.py --type safe        # Terrain plat (constructible)
    python simulator.py --type dangerous   # Terrain pentu (non-constructible)
    python simulator.py --type mixed       # Terrain mixte
    python simulator.py --gemini           # Utiliser Gemini AI (nécessite API key)

Auteur: TOPO-AGENT Team
Date: 2026-04-05
"""

import argparse
import numpy as np
import csv
import os
from datetime import datetime


# ═══════════════════════════════════════════════════════════════════
# BASE DE DONNÉES: Règles de Classification du Terrain
# ═══════════════════════════════════════════════════════════════════

LAND_DATABASE = {
    "CONSTRUCTIBLE": {
        "description": "Terrain adapté pour la construction",
        "slope_max": 5.0,  # Pente maximale en degrés
        "criteria": [
            "Pente < 5° (terrain plat)",
            "Sol stable sans glissements",
            "Accès routier possible",
            "Pas de risque d'inondation"
        ],
        "examples": ["Plaine agricole", "Plateau urbanisé", "Zone industrielle"]
    },
    
    "CONSTRUCTIBLE_AVEC_MESURES": {
        "description": "Construction possible avec précautions",
        "slope_range": (5.0, 15.0),
        "criteria": [
            "Pente 5-15° (terrain modéré)",
            "Fondations renforcées nécessaires",
            "Drainage et anti-érosion requis",
            "Études géotechniques obligatoires"
        ],
        "examples": ["Collines douces", "Zones résidentielles en pente"]
    },
    
    "NON_CONSTRUCTIBLE": {
        "description": "Terrain interdit à la construction",
        "slope_min": 15.0,
        "criteria": [
            "Pente > 15° (terrain dangereux)",
            "Risque élevé de glissement",
            "Érosion rapide du sol",
            "Reforestation recommandée"
        ],
        "examples": ["Montagnes abruptes", "Falaises", "Ravins"]
    }
}


# ═══════════════════════════════════════════════════════════════════
# GÉNÉRATEURS DE TERRAIN
# ═══════════════════════════════════════════════════════════════════

def generate_safe_terrain(n_points=200, area_size=100):
    """
    Génère un terrain PLAT et SÛR (constructible).
    Pentes < 5°, idéal pour construction.
    """
    print("🟢 Génération: Terrain CONSTRUCTIBLE (plat, pente < 5°)")
    
    np.random.seed(int(datetime.now().timestamp()) % 1000)
    
    # Grille régulière pour terrain plat
    x = np.random.uniform(0, area_size, n_points)
    y = np.random.uniform(0, area_size, n_points)
    
    # Élévation très douce (terrain quasi-plat avec légères ondulations)
    z = (
        2.0 * np.sin(x / 30) +       # Ondulations douces
        1.5 * np.cos(y / 25) +       # Variation légère
        np.random.normal(0, 0.3, n_points)  # Bruit minimal
    )
    
    # Garantir terrain plat (élévation positive)
    z = np.abs(z) + 50.0  # Base à 50m
    
    return x, y, z, "SAFE_TERRAIN"


def generate_dangerous_terrain(n_points=200, area_size=100):
    """
    Génère un terrain DANGEREUX (non-constructible).
    Pentes > 15°, montagne abrupte.
    """
    print("🔴 Génération: Terrain NON-CONSTRUCTIBLE (montagne, pente > 15°)")
    
    np.random.seed(int(datetime.now().timestamp()) % 1000)
    
    x = np.random.uniform(0, area_size, n_points)
    y = np.random.uniform(0, area_size, n_points)
    
    # Relief montagneux avec pentes fortes
    z = (
        40 * np.exp(-((x - 30)**2 + (y - 40)**2) / 200) +  # Pic #1
        35 * np.exp(-((x - 70)**2 + (y - 60)**2) / 150) +  # Pic #2
        25 * np.sin(x / 10) * np.cos(y / 12) +             # Vallées abruptes
        np.random.normal(0, 2.0, n_points)                  # Bruit fort
    )
    
    # Accentuer les pentes (terrain accidenté)
    z = z * 1.5 + 100.0
    
    return x, y, z, "DANGEROUS_TERRAIN"


def generate_mixed_terrain(n_points=200, area_size=100):
    """
    Génère un terrain MIXTE (zones constructibles ET dangereuses).
    Combine plateaux plats et pentes raides.
    """
    print("🟡 Génération: Terrain MIXTE (zones variées)")
    
    np.random.seed(int(datetime.now().timestamp()) % 1000)
    
    x = np.random.uniform(0, area_size, n_points)
    y = np.random.uniform(0, area_size, n_points)
    
    # Plateau plat à gauche, montagne à droite
    z = np.where(
        x < 50,  # Moitié gauche = plat
        5.0 + np.random.normal(0, 0.5, n_points),
        30 * np.exp(-((x - 75)**2 + (y - 50)**2) / 300) + 10  # Moitié droite = montagne
    )
    
    return x, y, z, "MIXED_TERRAIN"


# ═══════════════════════════════════════════════════════════════════
# EXPORT CSV
# ═══════════════════════════════════════════════════════════════════

def save_to_csv(x, y, z, terrain_type, output_dir="data"):
    """Sauvegarde les données de terrain dans un fichier CSV."""
    
    os.makedirs(output_dir, exist_ok=True)
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{output_dir}/terrain_{terrain_type.lower()}_{timestamp}.csv"
    
    with open(filename, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['x', 'y', 'z'])  # En-tête
        
        for i in range(len(x)):
            writer.writerow([
                f"{x[i]:.2f}",
                f"{y[i]:.2f}",
                f"{z[i]:.2f}"
            ])
    
    print(f"\n✅ Fichier généré: {filename}")
    print(f"   📊 Points: {len(x)}")
    print(f"   📏 Altitude: {z.min():.2f}m — {z.max():.2f}m")
    print(f"   🎯 Type: {terrain_type}")
    print(f"\n🚀 Testez avec:")
    print(f"   python main.py --csv {filename}")
    
    return filename


# ═══════════════════════════════════════════════════════════════════
# GEMINI AI GENERATOR (Optionnel - nécessite API key)
# ═══════════════════════════════════════════════════════════════════

def generate_with_gemini(scenario_description):
    """
    BONUS: Utilise Gemini AI pour générer des terrains réalistes.
    Nécessite: export GEMINI_API_KEY="votre_clé"
    """
    try:
        import google.generativeai as genai
        
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            print("⚠️  Variable GEMINI_API_KEY non définie")
            print("   Utilisez: export GEMINI_API_KEY='votre_clé'")
            return None
        
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel('gemini-pro')
        
        prompt = f"""Génère 50 points topographiques (X, Y, Z) pour un terrain de type: {scenario_description}
        Format: ligne par ligne, séparés par virgules
        X et Y entre 0 et 100, Z = altitude en mètres
        Sois réaliste et cohérent."""
        
        print("🤖 Gemini AI génère le terrain...")
        response = model.generate_content(prompt)
        
        # Parse la réponse (simplifié - à améliorer)
        # TODO: parser correctement la réponse de Gemini
        print("⚠️  Gemini activé mais parsing non implémenté")
        print("   Utilise les générateurs par défaut pour l'instant")
        return None
        
    except ImportError:
        print("⚠️  google-generativeai non installé")
        return None
    except Exception as e:
        print(f"⚠️  Erreur Gemini: {e}")
        return None


# ═══════════════════════════════════════════════════════════════════
# MAIN
# ═══════════════════════════════════════════════════════════════════

def main():
    parser = argparse.ArgumentParser(
        description="TOPO-AGENT Simulator — Générateur de terrains de test"
    )
    
    parser.add_argument(
        '--type',
        choices=['safe', 'dangerous', 'mixed'],
        default='mixed',
        help="Type de terrain à générer"
    )
    
    parser.add_argument(
        '--points',
        type=int,
        default=200,
        help="Nombre de points à générer (défaut: 200)"
    )
    
    parser.add_argument(
        '--gemini',
        action='store_true',
        help="Utiliser Gemini AI (nécessite GEMINI_API_KEY)"
    )
    
    args = parser.parse_args()
    
    print("╔══════════════════════════════════════════════════════════╗")
    print("║       TOPO-AGENT SIMULATOR — Générateur de Test         ║")
    print("╚══════════════════════════════════════════════════════════╝")
    print()
    
    # Afficher les règles de classification
    print("📋 BASE DE DONNÉES: Règles de Classification\n")
    for category, info in LAND_DATABASE.items():
        print(f"• {category}: {info['description']}")
        for criterion in info['criteria'][:2]:  # 2 premiers critères
            print(f"  - {criterion}")
        print()
    
    print("─────────────────────────────────────────────────────────\n")
    
    # Générer avec Gemini (si activé)
    if args.gemini:
        result = generate_with_gemini(args.type)
        if result:
            return
    
    # Génération normale
    if args.type == 'safe':
        x, y, z, terrain_type = generate_safe_terrain(args.points)
    elif args.type == 'dangerous':
        x, y, z, terrain_type = generate_dangerous_terrain(args.points)
    else:  # mixed
        x, y, z, terrain_type = generate_mixed_terrain(args.points)
    
    # Sauvegarder
    save_to_csv(x, y, z, terrain_type)


if __name__ == "__main__":
    main()
