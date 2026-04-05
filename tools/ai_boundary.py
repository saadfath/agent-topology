"""
Tool 9 — AI-Enhanced Boundary Detection
Combines geometric analysis with AI risk assessment via MCP.
"""

from tools.boundary import detect_boundaries
from tools.mcp_ai import get_mcp_server


def detect_boundaries_ai(memory: dict) -> dict:
    """
    AI-enhanced boundary detection with risk assessment.
    
    Process:
    1. Run geometric boundary detection (original algorithm)
    2. Send slope data + geometric zones to MCP AI Server
    3. Receive AI risk assessment and recommendations
    4. Merge geometric + AI results
    
    Args:
        memory: Agent memory state (must contain "slope" key)
    
    Returns:
        Combined geometric and AI analysis results:
        - All original boundary data (n_zones, path, etc.)
        - AI risk assessment (risk_level, constructible_percentage)
        - AI recommendations (actionable suggestions)
        - AI warnings (safety alerts)
        - Construction zone classification
    """
    
    # ① Geometric analysis (original algorithm)
    geometric_result = detect_boundaries(memory)
    
    # ② Get MCP AI Server
    mcp_server = get_mcp_server()
    
    # ③ Prepare data for AI analysis
    slope_data = memory.get("slope", {})
    
    # ④ Request AI risk assessment via MCP
    ai_analysis = mcp_server.analyze_terrain_boundaries(
        slope_data=slope_data,
        geometric_zones=geometric_result
    )
    
    # ⑤ Merge results
    combined_result = {
        # Original geometric data
        **geometric_result,
        
        # AI-enhanced analysis
        "ai_risk_level": ai_analysis.get("risk_level", "unknown"),
        "ai_constructible_pct": ai_analysis.get("constructible_percentage", 0),
        "ai_recommendations": ai_analysis.get("recommendations", []),
        "ai_warnings": ai_analysis.get("warnings", []),
        "ai_construction_zones": ai_analysis.get("construction_zones", {}),
        "ai_summary": ai_analysis.get("professional_summary", ""),
        "ai_model": ai_analysis.get("ai_model", "unknown"),
        "mcp_version": ai_analysis.get("mcp_version", "1.0"),
    }
    
    return combined_result
