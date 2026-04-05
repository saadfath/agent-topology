#!/usr/bin/env python3
"""
═══════════════════════════════════════════════════════════════════
TOPO-AGENT — FastAPI Server with Dashboard
═══════════════════════════════════════════════════════════════════

Simple agentic backend with web dashboard.

Usage:
    python server.py
    
Then open: http://localhost:8000

Author: TOPO-AGENT Team
Date: 2026-04-05
"""

from fastapi import FastAPI, File, UploadFile, BackgroundTasks
from fastapi.responses import HTMLResponse, FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
import os
import json
from datetime import datetime
from pathlib import Path

# Import agent
from agent.core import TopoAgent

app = FastAPI(title="TOPO-AGENT Dashboard", version="1.0.0")

# CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Serve output files
if os.path.exists("output"):
    app.mount("/output", StaticFiles(directory="output"), name="output")

# ═══════════════════════════════════════════════════════════════════
# IN-MEMORY DATABASE (Simple for demo)
# ═══════════════════════════════════════════════════════════════════

ANALYSIS_HISTORY = []  # Store recent analyses


# ═══════════════════════════════════════════════════════════════════
# DASHBOARD HTML
# ═══════════════════════════════════════════════════════════════════

@app.get("/", response_class=HTMLResponse)
async def dashboard():
    """Main dashboard page"""
    
    html = """
    <!DOCTYPE html>
    <html lang="fr">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>TOPO-AGENT — Dashboard</title>
        <style>
            * { margin: 0; padding: 0; box-sizing: border-box; }
            
            body {
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                min-height: 100vh;
                padding: 20px;
            }
            
            .container {
                max-width: 1400px;
                margin: 0 auto;
            }
            
            .header {
                background: white;
                padding: 30px;
                border-radius: 15px;
                box-shadow: 0 10px 40px rgba(0,0,0,0.2);
                margin-bottom: 30px;
                text-align: center;
            }
            
            .header h1 {
                color: #764ba2;
                font-size: 2.5em;
                margin-bottom: 10px;
            }
            
            .header p {
                color: #666;
                font-size: 1.1em;
            }
            
            .grid {
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(350px, 1fr));
                gap: 25px;
                margin-bottom: 30px;
            }
            
            .card {
                background: white;
                padding: 25px;
                border-radius: 15px;
                box-shadow: 0 5px 20px rgba(0,0,0,0.1);
            }
            
            .card h2 {
                color: #764ba2;
                margin-bottom: 20px;
                font-size: 1.5em;
            }
            
            .upload-zone {
                border: 3px dashed #764ba2;
                border-radius: 10px;
                padding: 40px;
                text-align: center;
                cursor: pointer;
                transition: all 0.3s;
            }
            
            .upload-zone:hover {
                background: #f8f8ff;
                border-color: #667eea;
            }
            
            button {
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
                border: none;
                padding: 15px 30px;
                border-radius: 8px;
                font-size: 1.1em;
                cursor: pointer;
                transition: transform 0.2s;
                width: 100%;
                margin-top: 15px;
            }
            
            button:hover {
                transform: translateY(-2px);
                box-shadow: 0 5px 15px rgba(0,0,0,0.3);
            }
            
            .status {
                margin-top: 20px;
                padding: 15px;
                border-radius: 8px;
                display: none;
            }
            
            .status.loading {
                background: #fff3cd;
                border-left: 4px solid #ffc107;
                display: block;
            }
            
            .status.success {
                background: #d4edda;
                border-left: 4px solid #28a745;
                display: block;
            }
            
            .status.error {
                background: #f8d7da;
                border-left: 4px solid #dc3545;
                display: block;
            }
            
            .results {
                display: none;
            }
            
            .results.show {
                display: block;
            }
            
            .metric {
                display: flex;
                justify-content: space-between;
                padding: 12px;
                margin: 8px 0;
                background: #f8f9fa;
                border-radius: 6px;
            }
            
            .metric-value {
                font-weight: bold;
                color: #764ba2;
            }
            
            .outputs {
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
                gap: 15px;
                margin-top: 20px;
            }
            
            .output-card {
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
                padding: 20px;
                border-radius: 10px;
                text-align: center;
                cursor: pointer;
                transition: transform 0.2s;
            }
            
            .output-card:hover {
                transform: scale(1.05);
            }
        </style>
    </head>
    <body>
        <div class="container">
            <div class="header">
                <h1>🗺️ TOPO-AGENT</h1>
                <p>Intelligence Artificielle Agentique pour Analyse Topographique</p>
                <p style="font-size: 0.9em; margin-top: 10px; color: #999;">
                    ENSET Challenge 2026 | Architecture: Think → Act → Observe
                </p>
            </div>
            
            <div class="grid">
                <!-- Upload Section -->
                <div class="card">
                    <h2>📤 Importer Terrain (CSV)</h2>
                    <div class="upload-zone" onclick="document.getElementById('fileInput').click()">
                        <p style="font-size: 3em; margin-bottom: 10px;">📁</p>
                        <p><strong>Cliquez pour sélectionner</strong></p>
                        <p style="font-size: 0.9em; color: #666; margin-top: 10px;">
                            Fichier CSV avec colonnes: x, y, z
                        </p>
                    </div>
                    <input type="file" id="fileInput" accept=".csv" style="display: none;" onchange="handleFileSelect(event)">
                    <button onclick="analyzeCSV()">🚀 Lancer l'Analyse</button>
                    
                    <div id="uploadStatus" class="status"></div>
                </div>
                
                <!-- Quick Test Section -->
                <div class="card">
                    <h2>⚡ Test Rapide (Générer)</h2>
                    <p style="margin-bottom: 20px; color: #666;">
                        Utiliser le simulateur intégré
                    </p>
                    
                    <button onclick="generateTerrain('safe')">
                        🟢 Terrain SÛR (Plat, <5°)
                    </button>
                    
                    <button onclick="generateTerrain('dangerous')">
                        🔴 Terrain DANGEREUX (>15°)
                    </button>
                    
                    <button onclick="generateTerrain('mixed')">
                        🟡 Terrain MIXTE
                    </button>
                    
                    <div id="testStatus" class="status"></div>
                </div>
                
                <!-- Results Section -->
                <div class="card" id="resultsCard" style="grid-column: 1 / -1;">
                    <h2>📊 Résultats de l'Analyse</h2>
                    
                    <div id="results" class="results">
                        <div class="metric">
                            <span>📍 Points Analysés</span>
                            <span class="metric-value" id="points">-</span>
                        </div>
                        <div class="metric">
                            <span>📏 Altitude Min/Max</span>
                            <span class="metric-value" id="altitude">-</span>
                        </div>
                        <div class="metric">
                            <span>🟢 Zones Plates (<5°)</span>
                            <span class="metric-value" id="flat">-</span>
                        </div>
                        <div class="metric">
                            <span>🟡 Zones Modérées (5-15°)</span>
                            <span class="metric-value" id="medium">-</span>
                        </div>
                        <div class="metric">
                            <span>🔴 Zones Dangereuses (≥15°)</span>
                            <span class="metric-value" id="steep">-</span>
                        </div>
                        <div class="metric">
                            <span>⚠️ Pente Maximale</span>
                            <span class="metric-value" id="maxslope">-</span>
                        </div>
                        <div class="metric">
                            <span>⏱️ Temps d'Exécution</span>
                            <span class="metric-value" id="exectime">-</span>
                        </div>
                        
                        <h3 style="margin: 25px 0 15px 0; color: #764ba2;">📁 Fichiers Générés</h3>
                        <div class="outputs">
                            <div class="output-card" onclick="window.open('/output/map.png', '_blank')">
                                <p style="font-size: 2em;">🗺️</p>
                                <p><strong>Carte 4-Panneaux</strong></p>
                                <p style="font-size: 0.8em; margin-top: 5px;">map.png</p>
                            </div>
                            
                            <div class="output-card" onclick="window.open('/output/terrain_3d_interactive.html', '_blank')">
                                <p style="font-size: 2em;">🌐</p>
                                <p><strong>3D Interactif</strong></p>
                                <p style="font-size: 0.8em; margin-top: 5px;">Plotly HTML</p>
                            </div>
                            
                            <div class="output-card" onclick="window.open('/output/report.md', '_blank')">
                                <p style="font-size: 2em;">📄</p>
                                <p><strong>Rapport</strong></p>
                                <p style="font-size: 0.8em; margin-top: 5px;">report.md</p>
                            </div>
                            
                            <div class="output-card" onclick="window.open('/output/terrain_analysis.csv', '_blank')">
                                <p style="font-size: 2em;">📊</p>
                                <p><strong>Données CSV</strong></p>
                                <p style="font-size: 0.8em; margin-top: 5px;">terrain_analysis.csv</p>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </div>
        
        <script>
            let selectedFile = null;
            
            function handleFileSelect(event) {
                selectedFile = event.target.files[0];
                if (selectedFile) {
                    showStatus('uploadStatus', 'success', `✅ Fichier sélectionné: ${selectedFile.name}`);
                }
            }
            
            function showStatus(elementId, type, message) {
                const el = document.getElementById(elementId);
                el.className = `status ${type}`;
                el.textContent = message;
            }
            
            function showResults(data) {
                document.getElementById('points').textContent = data.n_points || '-';
                document.getElementById('altitude').textContent = `${data.z_min}m — ${data.z_max}m`;
                document.getElementById('flat').textContent = `${data.flat_pct}%`;
                document.getElementById('medium').textContent = `${data.medium_pct}%`;
                document.getElementById('steep').textContent = `${data.steep_pct}%`;
                document.getElementById('maxslope').textContent = `${data.max_slope}°`;
                document.getElementById('exectime').textContent = `${data.exec_time}s`;
                
                document.getElementById('results').classList.add('show');
            }
            
            async function analyzeCSV() {
                if (!selectedFile) {
                    showStatus('uploadStatus', 'error', '❌ Veuillez sélectionner un fichier CSV');
                    return;
                }
                
                showStatus('uploadStatus', 'loading', '⏳ Analyse en cours...');
                
                const formData = new FormData();
                formData.append('file', selectedFile);
                
                try {
                    const response = await fetch('/api/analyze', {
                        method: 'POST',
                        body: formData
                    });
                    
                    const result = await response.json();
                    
                    if (result.status === 'success') {
                        showStatus('uploadStatus', 'success', '✅ Analyse terminée avec succès!');
                        showResults(result.data);
                    } else {
                        showStatus('uploadStatus', 'error', `❌ Erreur: ${result.message}`);
                    }
                } catch (error) {
                    showStatus('uploadStatus', 'error', `❌ Erreur: ${error.message}`);
                }
            }
            
            async function generateTerrain(type) {
                showStatus('testStatus', 'loading', `⏳ Génération terrain ${type}...`);
                
                try {
                    const response = await fetch(`/api/generate/${type}`);
                    const result = await response.json();
                    
                    if (result.status === 'success') {
                        showStatus('testStatus', 'success', '✅ Terrain généré et analysé!');
                        showResults(result.data);
                    } else {
                        showStatus('testStatus', 'error', `❌ Erreur: ${result.message}`);
                    }
                } catch (error) {
                    showStatus('testStatus', 'error', `❌ Erreur: ${error.message}`);
                }
            }
        </script>
    </body>
    </html>
    """
    
    return html


# ═══════════════════════════════════════════════════════════════════
# API ENDPOINTS
# ═══════════════════════════════════════════════════════════════════

@app.post("/api/analyze")
async def analyze_terrain(file: UploadFile = File(...)):
    """Analyze uploaded CSV file"""
    
    try:
        # Save uploaded file
        filepath = f"data/upload_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
        os.makedirs("data", exist_ok=True)
        
        with open(filepath, 'wb') as f:
            content = await file.read()
            f.write(content)
        
        # Run agent analysis
        import time
        start = time.time()
        
        agent = TopoAgent(csv_path=filepath)
        agent.run()
        
        exec_time = round(time.time() - start, 2)
        
        # Extract results from memory
        memory = agent.memory.state
        
        result_data = {
            "n_points": memory.get('elevation', {}).get('n_points', 0),
            "z_min": memory.get('elevation', {}).get('z_min', 0),
            "z_max": memory.get('elevation', {}).get('z_max', 0),
            "flat_pct": memory.get('slope', {}).get('flat_pct', 0),
            "medium_pct": memory.get('slope', {}).get('medium_pct', 0),
            "steep_pct": memory.get('slope', {}).get('steep_pct', 0),
            "max_slope": memory.get('slope', {}).get('max_slope', 0),
            "exec_time": exec_time
        }
        
        ANALYSIS_HISTORY.append({
            "timestamp": datetime.now().isoformat(),
            "file": file.filename,
            "results": result_data
        })
        
        return {
            "status": "success",
            "data": result_data
        }
        
    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }


@app.get("/api/generate/{terrain_type}")
async def generate_and_analyze(terrain_type: str):
    """Generate terrain and analyze it"""
    
    try:
        import subprocess
        import time
        
        # Generate terrain using simulator
        result = subprocess.run(
            ['python', 'simulator.py', '--type', terrain_type, '--points', '150'],
            capture_output=True,
            text=True
        )
        
        if result.returncode != 0:
            return {"status": "error", "message": "Simulator failed"}
        
        # Find generated file (most recent in data/)
        data_dir = Path("data")
        files = sorted(data_dir.glob(f"terrain_{terrain_type}*.csv"), key=os.path.getmtime, reverse=True)
        
        if not files:
            return {"status": "error", "message": "No file generated"}
        
        csv_file = str(files[0])
        
        # Run agent analysis
        start = time.time()
        agent = TopoAgent(csv_path=csv_file)
        agent.run()
        exec_time = round(time.time() - start, 2)
        
        # Extract results
        memory = agent.memory.state
        
        result_data = {
            "n_points": memory.get('elevation', {}).get('n_points', 0),
            "z_min": memory.get('elevation', {}).get('z_min', 0),
            "z_max": memory.get('elevation', {}).get('z_max', 0),
            "flat_pct": memory.get('slope', {}).get('flat_pct', 0),
            "medium_pct": memory.get('slope', {}).get('medium_pct', 0),
            "steep_pct": memory.get('slope', {}).get('steep_pct', 0),
            "max_slope": memory.get('slope', {}).get('max_slope', 0),
            "exec_time": exec_time
        }
        
        return {
            "status": "success",
            "data": result_data
        }
        
    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }


@app.get("/api/history")
async def get_history():
    """Get analysis history"""
    return {"history": ANALYSIS_HISTORY}


# ═══════════════════════════════════════════════════════════════════
# RUN SERVER
# ═══════════════════════════════════════════════════════════════════

if __name__ == "__main__":
    print("╔══════════════════════════════════════════════════════════╗")
    print("║         TOPO-AGENT — FastAPI Server Starting            ║")
    print("╚══════════════════════════════════════════════════════════╝")
    print()
    print("🌐 Dashboard: http://localhost:8000")
    print("📡 API Docs:  http://localhost:8000/docs")
    print()
    
    uvicorn.run(app, host="0.0.0.0", port=8000, log_level="info")
