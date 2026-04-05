"""
Tool 11 — Google Drive Uploader
Automatically backs up analysis results to Google Drive via MCP.
"""

from tools.mcp_drive import get_mcp_drive


def upload_to_drive(memory: dict) -> dict:
    """
    Upload all analysis outputs to Google Drive.
    
    Autonomously creates a timestamped folder and uploads:
    - All PNG/HTML/STL/GeoJSON/CSV/MD files from output/
    - Returns shareable links for easy access
    
    This showcases true agentic behavior:
    - Agent decides to backup results
    - No manual file management
    - Professional cloud storage
    
    Args:
        memory: Agent memory state (unused, but maintains interface)
    
    Returns:
        Upload results with folder link and file count
    """
    # Get MCP Drive Server
    mcp_drive = get_mcp_drive()
    
    # Upload all outputs
    result = mcp_drive.upload_analysis_results(output_dir="output")
    
    return result
