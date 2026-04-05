"""
MCP Drive Server — Google Drive Integration
Automatically uploads analysis results to Google Drive.
"""

import os
import json
from datetime import datetime
from typing import Dict, Any, List
from pathlib import Path


class MCPDriveServer:
    """
    MCP Server for Google Drive integration.
    
    Provides cloud backup of analysis results:
    - Automatic file uploads
    - Timestamped folder organization  
    - Shareable link generation
    
    Note: Requires Google Drive API credentials.
    For hackathon demo, uses simulated mode if credentials unavailable.
    """
    
    def __init__(self, credentials_path: str | None = None):
        """
        Initialize MCP Drive Server.
        
        Args:
            credentials_path: Path to Google OAuth2 credentials JSON
        """
        self.credentials_path = credentials_path or os.getenv("GOOGLE_CREDENTIALS_PATH")
        
        if not self.credentials_path or not os.path.exists(self.credentials_path):
            print("⚠️  WARNING: No Google Drive credentials. Running in simulation mode.")
            self.enabled = False
            self.simulation_links = []
        else:
            try:
                from google.oauth2.credentials import Credentials
                from googleapiclient.discovery import build
                from google.auth.transport.requests import Request
                from google_auth_oauthlib.flow import InstalledAppFlow
                
                # Initialize Drive API
                self.service = self._get_drive_service()
                self.enabled = True
                print("✅ MCP Drive Server initialized (Google Drive connected)")
            except Exception as e:
                print(f"⚠️  Drive API initialization failed: {e}")
                self.enabled = False
                self.simulation_links = []
    
    def _get_drive_service(self):
        """Initialize Google Drive API service."""
        from google.oauth2.credentials import Credentials
        from googleapiclient.discovery import build
        from google_auth_oauthlib.flow import InstalledAppFlow
        from google.auth.transport.requests import Request
        
        SCOPES = ['https://www.googleapis.com/auth/drive.file']
        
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
        
        return build('drive', 'v3', credentials=creds)
    
    # ═══════════════════════════════════════════════════════════
    # MCP TOOL: Upload Analysis Results to Drive
    # ═══════════════════════════════════════════════════════════
    
    def upload_analysis_results(self, output_dir: str = "output") -> Dict[str, Any]:
        """
        Upload all analysis outputs to Google Drive.
        
        Creates a timestamped folder and uploads:
        - map.png
        - terrain_3d_interactive.html
        - terrain_3d.stl  
        - boundary.geojson
        - terrain_analysis.csv
        - report.md
        - report_ai_enhanced.md
        
        Args:
            output_dir: Directory containing output files
        
        Returns:
            Upload results with folder link and file links
        """
        if not self.enabled:
            return self._simulate_upload(output_dir)
        
        try:
            # Create timestamped folder
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            folder_name = f"TOPO_AGENT_Analysis_{timestamp}"
            
            folder_metadata = {
                'name': folder_name,
                'mimeType': 'application/vnd.google-apps.folder'
            }
            folder = self.service.files().create(body=folder_metadata, fields='id,webViewLink').execute()
            folder_id = folder['id']
            folder_link = folder['webViewLink']
            
            # Upload all files
            uploaded_files = []
            output_path = Path(output_dir)
            
            for file_path in output_path.glob('*'):
                if file_path.is_file():
                    file_metadata = {
                        'name': file_path.name,
                        'parents': [folder_id]
                    }
                    
                    from googleapiclient.http import MediaFileUpload
                    media = MediaFileUpload(str(file_path), resumable=True)
                    
                    file = self.service.files().create(
                        body=file_metadata,
                        media_body=media,
                        fields='id,name,webViewLink'
                    ).execute()
                    
                    uploaded_files.append({
                        'name': file['name'],
                        'link': file['webViewLink']
                    })
            
            return {
                'status': 'success',
                'folder_name': folder_name,
                'folder_link': folder_link,
                'uploaded_files': len(uploaded_files),
                'files': uploaded_files,
                'mcp_server': 'google-drive',
                'timestamp': timestamp
            }
        
        except Exception as e:
            print(f"⚠️  Drive upload failed: {e}")
            return self._simulate_upload(output_dir)
    
    def _simulate_upload(self, output_dir: str) -> Dict[str, Any]:
        """Simulated upload for demo without credentials."""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        folder_name = f"TOPO_AGENT_Analysis_{timestamp}"
        
        # Count output files
        output_path = Path(output_dir)
        files = list(output_path.glob('*')) if output_path.exists() else []
        
        simulated_files = [
            {'name': f.name, 'link': f'https://drive.google.com/simulated/{f.name}'}
            for f in files if f.is_file()
        ]
        
        return {
            'status': 'simulated',
            'folder_name': folder_name,
            'folder_link': f'https://drive.google.com/simulated/folder/{folder_name}',
            'uploaded_files': len(simulated_files),
            'files': simulated_files,
            'mcp_server': 'google-drive-simulation',
            'timestamp': timestamp,
            'note': 'Simulation mode - set GOOGLE_CREDENTIALS_PATH for real uploads'
        }


# ═══════════════════════════════════════════════════════════════
# MCP SERVER SINGLETON
# ═══════════════════════════════════════════════════════════════

_mcp_drive_instance = None

def get_mcp_drive() -> MCPDriveServer:
    """Get or create MCP Drive Server singleton."""
    global _mcp_drive_instance
    if _mcp_drive_instance is None:
        _mcp_drive_instance = MCPDriveServer()
    return _mcp_drive_instance
