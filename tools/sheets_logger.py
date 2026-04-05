"""
Tool 12 — Google Sheets Logger
Automatically logs analysis history to Google Sheets via MCP.
"""

from tools.mcp_sheets import get_mcp_sheets


def log_to_sheets(memory: dict) -> dict:
    """
    Log analysis results to Google Sheets.
    
    Autonomously appends a new row with:
    - Timestamp
    - Terrain classification
    - Risk assessment
    - Slope distribution
    - Altitude statistics
    - Constructible percentage
    
    This creates a searchable database of all analyses over time,
    showcasing agent's ability to maintain persistent records.
    
    Args:
        memory: Complete agent memory state
    
    Returns:
        Logging result with sheet link and row number
    """
    # Get MCP Sheets Server
    mcp_sheets = get_mcp_sheets()
    
    # Log to spreadsheet
    result = mcp_sheets.log_analysis(memory)
    
    return result
