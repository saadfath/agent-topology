"""
MCP AI Server — Model Context Protocol for Gemini Integration
Provides AI-enhanced analysis tools via Gemini API.

This module acts as an MCP (Model Context Protocol) server,
exposing AI capabilities to the TOPO-AGENT tools.
"""

from google import genai
from google.genai import types
import json
import os
from typing import Dict, Any


class MCPAIServer:
    """
    MCP Server for Gemini AI integration.
    
    Provides two main AI services:
    1. Terrain boundary risk assessment
    2. Professional report generation
    
    Uses Gemini 2.0 Flash (free tier) for fast, high-quality analysis.
    """
    
    def __init__(self, api_key: str | None = None):
        """
        Initialize MCP AI Server with Gemini API.
        
        Args:
            api_key: Gemini API key (or reads from GEMINI_API_KEY env var)
        """
        # Configure API key
        if api_key is None:
            api_key = os.getenv("GEMINI_API_KEY", "")
        
        if not api_key:
            print("⚠️  WARNING: No GEMINI_API_KEY found. AI features will be simulated.")
            self.enabled = False
        else:
            # Initialize new Google GenAI client
            self.client = genai.Client(api_key=api_key)
            self.enabled = True
            print("✅ MCP AI Server initialized with Gemini 2.5 Flash")
    
    # ═══════════════════════════════════════════════════════════
    # MCP TOOL 1: Terrain Boundary Risk Assessment
    # ═══════════════════════════════════════════════════════════
    
    def analyze_terrain_boundaries(self, slope_data: Dict[str, Any], 
                                   geometric_zones: Dict[str, Any]) -> Dict[str, Any]:
        """
        AI-powered terrain risk assessment.
        
        Analyzes slope distribution and geometric zones to provide:
        - Risk level classification
        - Constructible area percentage
        - Safety recommendations
        - Warning alerts
        
        Args:
            slope_data: Slope statistics (flat_pct, medium_pct, steep_pct, max_slope)
            geometric_zones: Geometric boundary detection results
        
        Returns:
            AI analysis with risk assessment and recommendations
        """
        if not self.enabled:
            # Fallback: rule-based analysis
            return self._fallback_terrain_analysis(slope_data)
        
        # Build prompt for Gemini
        prompt = f"""You are a professional topographic engineer analyzing terrain safety for construction projects in Morocco.

TERRAIN DATA:
- Flat areas (< 5°): {slope_data.get('flat_pct', 0):.1f}%
- Moderate slopes (5-15°): {slope_data.get('medium_pct', 0):.1f}%
- Steep areas (> 15°): {slope_data.get('steep_pct', 0):.1f}%
- Maximum slope: {slope_data.get('max_slope', 0):.1f}°
- Detected danger zones: {geometric_zones.get('n_zones', 0)}

MOROCCAN STANDARDS (ANCFCC):
- Flat terrain (< 5°): Direct construction allowed
- Moderate (5-15°): Requires reinforced foundations
- Steep (> 15°): High risk, reforestation recommended

TASK:
Analyze this terrain and provide a professional risk assessment.

OUTPUT FORMAT (strict JSON):
{{
  "risk_level": "low|medium|high|critical",
  "constructible_percentage": <number 0-100>,
  "recommendations": ["recommendation 1", "recommendation 2", "recommendation 3"],
  "warnings": ["warning 1", "warning 2"],
  "construction_zones": {{
    "immediate": "description of areas ready for construction",
    "conditional": "areas requiring special measures",
    "prohibited": "areas to avoid"
  }},
  "professional_summary": "one-sentence expert assessment in French"
}}

Think like a senior geodetic engineer. Be precise and actionable."""

        try:
            # Call Gemini API with stable 1.5 Flash model
            response = self.client.models.generate_content(
                model='models/gemini-2.5-flash',
                contents=prompt
            )
            
            # Parse JSON response
            response_text = response.text.strip()
            
            # Clean markdown code blocks if present
            if response_text.startswith("```json"):
                response_text = response_text[7:]
            if response_text.startswith("```"):
                response_text = response_text[3:]
            if response_text.endswith("```"):
                response_text = response_text[:-3]
            # Parse AI response
            analysis = json.loads(response_text.strip())
            
            # Add metadata to confirm AI was used
            analysis["ai_used"] = True
            analysis["ai_model"] = "gemini-2.5-flash"
            analysis["mcp_version"] = "1.0"
            
            return analysis
        
        except Exception as e:
            print(f"⚠️  AI analysis failed: {e}")
            # Fallback to rule-based
            return self._fallback_terrain_analysis(slope_data)
    
    def _fallback_terrain_analysis(self, slope_data: Dict[str, Any]) -> Dict[str, Any]:
        """Rule-based fallback when AI is unavailable."""
        flat = slope_data.get('flat_pct', 0)
        steep = slope_data.get('steep_pct', 0)
        
        # Determine risk level
        if steep > 50:
            risk = "critical"
        elif steep > 25:
            risk = "high"
        elif flat > 60:
            risk = "low"
        else:
            risk = "medium"
        
        return {
            "risk_level": risk,
            "constructible_percentage": round(flat + slope_data.get('medium_pct', 0) * 0.5, 1),
            "recommendations": [
                "Analyse géotechnique recommandée",
                "Respecter les normes ANCFCC",
                "Consulter un ingénieur topographe"
            ],
            "warnings": [
                f"Zones abruptes: {steep:.1f}%",
                "Vérifier stabilité du sol"
            ],
            "construction_zones": {
                "immediate": f"Zones plates: {flat:.1f}%",
                "conditional": f"Zones modérées nécessitant fondations spéciales",
                "prohibited": f"Zones dangereuses (> 15°): {steep:.1f}%"
            },
            "professional_summary": f"Terrain classé {risk.upper()} avec {flat:.1f}% de surface constructible directement.",
            "ai_model": "rule-based-fallback",
            "mcp_version": "1.0"
        }
    
    # ═══════════════════════════════════════════════════════════
    # MCP TOOL 2: AI Report Generation
    # ═══════════════════════════════════════════════════════════
    
    def generate_professional_report(self, memory_data: Dict[str, Any]) -> str:
        """
        Generate AI-written professional analysis report.
        
        Creates a comprehensive topographic report in French,
        following topoVertex IA format with expert-level analysis.
        
        Args:
            memory_data: Complete agent memory state
        
        Returns:
            Markdown-formatted professional report
        """
        if not self.enabled:
            return self._fallback_report(memory_data)
        
        # Extract data
        elev = memory_data.get("elevation", {})
        slope = memory_data.get("slope", {})
        boundary = memory_data.get("boundary", {})
        ai_boundary = memory_data.get("ai_boundary", {})
        
        # Build comprehensive prompt
        prompt = f"""You are a senior topographic engineer writing a professional analysis report for ENSET Challenge 2026.

PROJECT: TOPO-AGENT — Autonomous Topographic Analysis System

ANALYSIS DATA:

1. ELEVATION (Altimétrie):
   - Number of points: {elev.get('n_points', 0)}
   - Min altitude: {elev.get('z_min', 0):.2f} m
   - Max altitude: {elev.get('z_max', 0):.2f} m
   - Mean altitude: {elev.get('z_mean', 0):.2f} m

2. SLOPE ANALYSIS (Pentes):
   - Flat areas (< 5°): {slope.get('flat_pct', 0):.1f}%
   - Moderate slopes (5-15°): {slope.get('medium_pct', 0):.1f}%
   - Steep areas (> 15°): {slope.get('steep_pct', 0):.1f}%
   - Maximum slope: {slope.get('max_slope', 0):.1f}°

3. BOUNDARY DETECTION:
   - Danger zones detected: {boundary.get('n_zones', 0)}

4. AI RISK ASSESSMENT:
   - Risk level: {ai_boundary.get('risk_level', 'N/A')}
   - Constructible area: {ai_boundary.get('constructible_percentage', 0):.1f}%
   - AI Summary: {ai_boundary.get('professional_summary', 'N/A')}

TASK:
Write a comprehensive professional report in French following this structure:

# Rapport d'Analyse Topographique — TOPO-AGENT IA

## 1. Résumé Exécutif
(3-4 sentences summarizing the key findings and overall terrain assessment)

## 2. Analyse Altimétrique Détaillée
(Detailed elevation analysis with interpretation)

## 3. Classification des Pentes
(Slope analysis with construction implications)

## 4. Évaluation des Risques par IA
(AI-based risk assessment and safety analysis)

## 5. Zones de Construction Recommandées
(Construction suitability by zone with technical justification)

## 6. Recommandations Techniques
(Specific actionable recommendations for engineers)

## 7. Conformité aux Normes Marocaines
(Reference to ANCFCC standards and geodetic requirements)

## 8. Conclusion Professionnelle
(Expert conclusion with final recommendations)

REQUIREMENTS:
- Write in professional French (technical terminology)
- Use precise numerical data from the analysis
- Reference Moroccan geodetic standards (ANCFCC, Lambert Nord Maroc)
- Include specific engineering recommendations
- Be authoritative but accessible
- Add technical depth suitable for competition jury

Generate ONLY the Markdown report. No code blocks, no explanations."""

        try:
            # Call Gemini API with stable 1.5 Flash model
            response = self.client.models.generate_content(
                model='gemini-2.5-flash',
                contents=prompt
            )
            report = response.text.strip()
            
            # Add AI metadata footer
            report += "\n\n---\n\n"
            report += "_Rapport généré par TOPO-AGENT avec analyse IA (Gemini 1.5 Flash)_\n"
            report += "_ENSET Challenge 2026 — Système d'Analyse Topographique Autonome_\n"
            
            return report
        
        except Exception as e:
            print(f"⚠️  AI report generation failed: {e}")
            return self._fallback_report(memory_data)
    
    def _fallback_report(self, memory_data: Dict[str, Any]) -> str:
        """Template-based fallback report."""
        elev = memory_data.get("elevation", {})
        slope = memory_data.get("slope", {})
        
        return f"""# Rapport d'Analyse Topographique — TOPO-AGENT IA

## 1. Résumé Exécutif

Analyse topographique basée sur {elev.get('n_points', 0)} points de mesure.
Altitude variant de {elev.get('z_min', 0):.2f}m à {elev.get('z_max', 0):.2f}m.
Terrain classifié avec {slope.get('flat_pct', 0):.1f}% de zones plates.

## 2. Données Altimétriques

- Points analysés: {elev.get('n_points', 0)}
- Altitude minimale: {elev.get('z_min', 0):.2f} m
- Altitude maximale: {elev.get('z_max', 0):.2f} m
- Altitude moyenne: {elev.get('z_mean', 0):.2f} m

## 3. Classification des Pentes

| Catégorie | Seuil | Surface |
|-----------|-------|---------|
| Plates | < 5° | {slope.get('flat_pct', 0):.1f}% |
| Modérées | 5-15° | {slope.get('medium_pct', 0):.1f}% |
| Fortes | > 15° | {slope.get('steep_pct', 0):.1f}% |

Pente maximale: {slope.get('max_slope', 0):.1f}°

## 4. Recommandations

- Zones plates: Construction directe possible
- Zones modérées: Fondations renforcées requises
- Zones fortes: Reforestation recommandée

---
_Rapport généré par TOPO-AGENT (mode template)_
_ENSET Challenge 2026_
"""


# ═══════════════════════════════════════════════════════════════
# MCP SERVER SINGLETON
# ═══════════════════════════════════════════════════════════════

_mcp_server_instance = None

def get_mcp_server() -> MCPAIServer:
    """Get or create MCP AI Server singleton."""
    global _mcp_server_instance
    if _mcp_server_instance is None:
        _mcp_server_instance = MCPAIServer()
    return _mcp_server_instance
