"""
Tool 10 — AI-Enhanced Report Generation
Uses Gemini via MCP to write professional analysis reports.
"""

import os
from tools.mcp_ai import get_mcp_server


def generate_report_ai(memory: dict) -> dict:
    """
    Generate AI-written professional topographic report.
    
    Leverages MCP AI Server to create a comprehensive analysis
    report in French, following topoVertex IA professional format.
    
    The AI analyzes:
    - Elevation data (altimetry)
    - Slope distribution (terrain classification)
    - Boundary zones (safety areas)
    - AI risk assessment (from ai_boundary tool)
    
    And produces:
    - Executive summary
    - Detailed technical analysis
    - Risk assessment
    - Construction recommendations
    - Compliance with Moroccan standards (ANCFCC)
    - Professional conclusion
    
    Args:
        memory: Complete agent memory state
    
    Returns:
        Report generation metadata:
        - status: "ok" or "error"
        - path: Path to generated report file
        - ai_model: Model used for generation
        - report_length: Number of lines
    """
    
    # ① Get MCP AI Server
    mcp_server = get_mcp_server()
    
    # ② Request AI report generation
    ai_report_content = mcp_server.generate_professional_report(memory)
    
    # ③ Save to file
    os.makedirs("output", exist_ok=True)
    report_path = "output/report_ai_enhanced.md"
    
    with open(report_path, "w", encoding="utf-8") as f:
        f.write(ai_report_content)
    
    # ④ Calculate metadata
    lines = ai_report_content.count('\n') + 1
    file_size_kb = round(len(ai_report_content.encode('utf-8')) / 1024, 2)
    
    # ⑤ Return result metadata
    return {
        "status": "ok",
        "path": report_path,
        "ai_model": "gemini-2.0-flash-exp" if mcp_server.enabled else "template-fallback",
        "report_length_lines": lines,
        "file_size_kb": file_size_kb,
        "mcp_enabled": mcp_server.enabled
    }
