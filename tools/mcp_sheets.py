"""
MCP Sheets Server — Google Sheets Integration
Automatically logs analysis history to Google Sheets.
"""

import os
import json
from datetime import datetime
from typing import Dict, Any, List


class MCPSheetsServer:
    """
    MCP Server for Google Sheets integration.
    
    Provides analysis history logging:
    - Automatic row appending
    - Searchable database
    - Statistical tracking
    
    Note: Requires Google Sheets API credentials.
    For hackathon demo, uses simulated mode if credentials unavailable.
    """
    
    def __init__(self, credentials_path: str | None = None):
        """
        Initialize MCP Sheets Server.
        
        Args:
            credentials_path: Path to Google OAuth2 credentials JSON
        """
        self.credentials_path = credentials_path or os.getenv("GOOGLE_CREDENTIALS_PATH")
        self.spreadsheet_id = os.getenv("TOPO_AGENT_SHEET_ID", "")
        
        if not self.credentials_path or not os.path.exists(self.credentials_path):
            print("⚠️  WARNING: No Google Sheets credentials. Running in simulation mode.")
            self.enabled = False
            self.log_history = []
        else:
            try:
                from google.oauth2.credentials import Credentials
                from googleapiclient.discovery import build
                
                # Initialize Sheets API
                self.service = self._get_sheets_service()
                self.enabled = True
                print("✅ MCP Sheets Server initialized (Google Sheets connected)")
            except Exception as e:
                print(f"⚠️  Sheets API initialization failed: {e}")
                self.enabled = False
                self.log_history = []
    
    def _get_sheets_service(self):
        """Initialize Google Sheets API service."""
        from google.oauth2.credentials import Credentials
        from googleapiclient.discovery import build
        from google_auth_oauthlib.flow import InstalledAppFlow
        from google.auth.transport.requests import Request
        
        SCOPES = ['https://www.googleapis.com/auth/spreadsheets']
        
        creds = None
        token_path = 'token.json'
        
        if os.path.exists(token_path):
            creds = Credentials.from_authorized_user_file(token_path, SCOPES)
        
        if not creds or not creds.valid:
            if creds and creds.expired and creds.refresh_token:
                creds.refresh(Request())
            else:
                flow = InstalledAppFlow.from_client_secrets_file(
                    self.credentials_path, SCOPES)
                creds = flow.run_local_server(port=0)
            
            with open(token_path, 'w') as token:
                token.write(creds.to_json())
        
        return build('sheets', 'v4', credentials=creds)
    
    # ═══════════════════════════════════════════════════════════
    # MCP TOOL: Log Analysis to Google Sheets
    # ═══════════════════════════════════════════════════════════
    
    def log_analysis(self, memory_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Log analysis results to Google Sheets.
        
        Appends a new row with:
        - Timestamp
        - Terrain type (inferred from slopes)
        - Risk level (from AI analysis)
        - Slope distribution
        - Altitude range
        - Number of points
        - Constructible percentage
        
        Args:
            memory_data: Complete agent memory state
        
        Returns:
            Logging result with row number and sheet link
        """
        if not self.enabled:
            return self._simulate_logging(memory_data)
        
        try:
            # Extract data
            elev = memory_data.get('elevation', {})
            slope = memory_data.get('slope', {})
            ai_boundary = memory_data.get('ai_boundary', {})
            
            # Prepare row data
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            terrain_type = self._classify_terrain(slope)
            risk_level = ai_boundary.get('ai_risk_level', 'N/A')
            
            row_data = [
                timestamp,
                terrain_type,
                risk_level,
                f"{slope.get('flat_pct', 0):.1f}%",
                f"{slope.get('medium_pct', 0):.1f}%",
                f"{slope.get('steep_pct', 0):.1f}%",
                f"{elev.get('z_min', 0):.1f}m",
                f"{elev.get('z_max', 0):.1f}m",
                f"{elev.get('z_mean', 0):.1f}m",
                elev.get('n_points', 0),
                f"{ai_boundary.get('ai_constructible_pct', 0):.1f}%"
            ]
            
            # Append to sheet
            range_name = 'Analysis_Log!A:K'
            body = {'values': [row_data]}
            
            result = self.service.spreadsheets().values().append(
                spreadsheetId=self.spreadsheet_id,
                range=range_name,
                valueInputOption='RAW',
                body=body
            ).execute()
            
            updated_range = result.get('updates', {}).get('updatedRange', '')
            sheet_link = f"https://docs.google.com/spreadsheets/d/{self.spreadsheet_id}"
            
            return {
                'status': 'success',
                'sheet_link': sheet_link,
                'updated_range': updated_range,
                'row_data': row_data,
                'mcp_server': 'google-sheets',
                'timestamp': timestamp
            }
        
        except Exception as e:
            print(f"⚠️  Sheets logging failed: {e}")
            return self._simulate_logging(memory_data)
    
    def _classify_terrain(self, slope_data: Dict[str, Any]) -> str:
        """Classify terrain type from slope distribution."""
        flat = slope_data.get('flat_pct', 0)
        steep = slope_data.get('steep_pct', 0)
        
        if steep > 50:
            return "DANGEROUS"
        elif flat > 60:
            return "SAFE"
        else:
            return "MIXED"
    
    def _simulate_logging(self, memory_data: Dict[str, Any]) -> Dict[str, Any]:
        """Simulated logging for demo without credentials."""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        elev = memory_data.get('elevation', {})
        slope = memory_data.get('slope', {})
        ai_boundary = memory_data.get('ai_boundary', {})
        
        terrain_type = self._classify_terrain(slope)
        risk_level = ai_boundary.get('ai_risk_level', 'N/A')
        
        row_data = [
            timestamp,
            terrain_type,
            risk_level,
            f"{slope.get('flat_pct', 0):.1f}%",
            f"{slope.get('medium_pct', 0):.1f}%",
            f"{slope.get('steep_pct', 0):.1f}%",
            f"{elev.get('z_min', 0):.1f}m",
            f"{elev.get('z_max', 0):.1f}m",
            f"{elev.get('z_mean', 0):.1f}m",
            elev.get('n_points', 0),
            f"{ai_boundary.get('ai_constructible_pct', 0):.1f}%"
        ]
        
        # Store in memory for demo
        self.log_history.append(row_data)
        
        return {
            'status': 'simulated',
            'sheet_link': 'https://docs.google.com/spreadsheets/d/simulated',
            'updated_range': f'A{len(self.log_history)+1}:K{len(self.log_history)+1}',
            'row_data': row_data,
            'mcp_server': 'google-sheets-simulation',
            'timestamp': timestamp,
            'total_logged': len(self.log_history),
            'note': 'Simulation mode - set GOOGLE_CREDENTIALS_PATH for real logging'
        }


# ═══════════════════════════════════════════════════════════════
# MCP SERVER SINGLETON
# ═══════════════════════════════════════════════════════════════

_mcp_sheets_instance = None

def get_mcp_sheets() -> MCPSheetsServer:
    """Get or create MCP Sheets Server singleton."""
    global _mcp_sheets_instance
    if _mcp_sheets_instance is None:
        _mcp_sheets_instance = MCPSheetsServer()
    return _mcp_sheets_instance
