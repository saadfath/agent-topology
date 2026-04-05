#!/usr/bin/env python3
"""
Test Script for Tools 9-12 (AI and Google MCP Tools)
Shows exactly what works in simulation vs real mode
"""

import os
import sys

def check_gemini_api():
    """Check if Gemini API key is configured"""
    api_key = os.getenv('GEMINI_API_KEY')
    if api_key:
        print(f"✅ Gemini API Key: Found ({len(api_key)} chars)")
        return True
    else:
        print("❌ Gemini API Key: Not found")
        print("   → Get free key: https://aistudio.google.com/app/apikey")
        print("   → Set: export GEMINI_API_KEY='your-key-here'")
        return False

def check_google_credentials():
    """Check if Google OAuth credentials are configured"""
    creds_path = os.getenv('GOOGLE_CREDENTIALS_PATH')
    if creds_path and os.path.exists(creds_path):
        print(f"✅ Google Credentials: Found at {creds_path}")
        return True
    else:
        print("❌ Google Credentials: Not found")
        print("   → Setup guide: See GOOGLE_MCP_SETUP.md")
        print("   → Set: export GOOGLE_CREDENTIALS_PATH='/path/to/credentials.json'")
        return False

def check_google_sheets_id():
    """Check if Google Sheets ID is configured"""
    sheet_id = os.getenv('TOPO_AGENT_SHEET_ID')
    if sheet_id:
        print(f"✅ Google Sheet ID: {sheet_id}")
        return True
    else:
        print("❌ Google Sheet ID: Not found")
        print("   → Create a Google Sheet")
        print("   → Set: export TOPO_AGENT_SHEET_ID='your-sheet-id'")
        return False

def test_tool_9_10():
    """Test AI tools (Gemini)"""
    print("\n" + "="*70)
    print("TESTING TOOLS 9-10: AI with Gemini")
    print("="*70)
    
    from tools.mcp_ai import get_mcp_server
    
    server = get_mcp_server()
    
    # Test data matching actual tool interface
    slope_data = {
        'flat_pct': 1.9,
        'medium_pct': 0.3,
        'steep_pct': 97.8,
        'max_slope': 45.2
    }
    
    geometric_zones = {
        'n_zones': 3,
        'total_area': 10000,
        'safe_zones': 190
    }
    
    print("\n📍 Tool 9: AI Boundary Detection")
    print("-" * 70)
    result = server.analyze_terrain_boundaries(slope_data, geometric_zones)
    print(f"Risk Level: {result.get('risk_level', 'N/A')}")
    print(f"Constructible: {result.get('constructible_percentage', 'N/A')}%")
    recs = result.get('recommendations', 'N/A')
    if isinstance(recs, str):
        print(f"Recommendations: {recs[:100]}...")
    else:
        print(f"Recommendations: {recs}")
    
    if result.get('ai_used', False):
        print("✅ REAL MODE: Gemini AI analyzed the terrain")
    else:
        print("⚠️  SIMULATION MODE: Using fallback logic")
    
    print("\n📍 Tool 10: AI Report Generator")
    print("-" * 70)
    
    # Test data for report
    report_data = {
        'total_points': 200,
        'elevation_range': [50, 166],
        'steep_percentage': 97.8,
        'risk_level': result.get('risk_level', 'CRITICAL')
    }
    
    report = server.generate_professional_report(report_data)
    print(f"Report Length: {len(report)} chars")
    print(f"First 200 chars: {report[:200]}...")
    
    if "SIMULATION" not in report:
        print("✅ REAL MODE: Gemini generated custom report")
    else:
        print("⚠️  SIMULATION MODE: Using template")

def test_tool_11():
    """Test Google Drive upload"""
    print("\n" + "="*70)
    print("TESTING TOOL 11: Google Drive Upload")
    print("="*70)
    
    from tools.mcp_drive import get_mcp_drive
    
    server = get_mcp_drive()
    
    print(f"\n📤 Testing Drive upload (simulation)")
    print("-" * 70)
    
    # Call with correct signature (output_dir only)
    result = server.upload_analysis_results(output_dir="/tmp")
    
    print(f"Status: {result.get('status', 'N/A')}")
    print(f"Files: {result.get('uploaded_files', [])}") 
    print(f"Folder: {result.get('folder_url', 'N/A')}")
    
    if result.get('folder_url') and "drive.google.com" in result['folder_url'] and "SIMULATION" not in result['folder_url']:
        print("✅ REAL MODE: Files uploaded to Google Drive")
    else:
        print("⚠️  SIMULATION MODE: No actual upload")

def test_tool_12():
    """Test Google Sheets logging"""
    print("\n" + "="*70)
    print("TESTING TOOL 12: Google Sheets Logging")
    print("="*70)
    
    from tools.mcp_sheets import get_mcp_sheets
    
    server = get_mcp_sheets()
    
    # Test data
    test_data = {
        'analysis_id': 'TEST-001',
        'timestamp': '2026-04-05T07:48:00Z',
        'total_points': 200,
        'steep_percentage': 97.8,
        'risk_level': 'CRITICAL'
    }
    
    print(f"\n📊 Logging test analysis: {test_data['analysis_id']}")
    print("-" * 70)
    
    result = server.log_analysis(test_data)
    
    print(f"Status: {result['status']}")
    print(f"Row ID: {result.get('row_id', 'N/A')}")
    print(f"Sheet URL: {result.get('sheet_url', 'N/A')}")
    
    if result.get('sheet_url') and "SIMULATION" not in result.get('sheet_url', ''):
        print("✅ REAL MODE: Logged to Google Sheets")
    else:
        print("⚠️  SIMULATION MODE: No actual logging")

def main():
    print("╔" + "="*68 + "╗")
    print("║" + " "*15 + "TOPO-AGENT TOOLS 9-12 VALIDATOR" + " "*22 + "║")
    print("╚" + "="*68 + "╝\n")
    
    print("Checking API Configuration:")
    print("-" * 70)
    
    has_gemini = check_gemini_api()
    has_google_creds = check_google_credentials()
    has_sheet_id = check_google_sheets_id()
    
    print("\n" + "="*70)
    print("SUMMARY")
    print("="*70)
    
    # Tools 9-10 status
    if has_gemini:
        print("✅ Tools 9-10 (AI): READY - Will use real Gemini API")
    else:
        print("⚠️  Tools 9-10 (AI): SIMULATION MODE - Need Gemini API key")
    
    # Tool 11 status
    if has_google_creds:
        print("✅ Tool 11 (Drive): READY - Will upload to Google Drive")
    else:
        print("⚠️  Tool 11 (Drive): SIMULATION MODE - Need OAuth credentials")
    
    # Tool 12 status
    if has_google_creds and has_sheet_id:
        print("✅ Tool 12 (Sheets): READY - Will log to Google Sheets")
    elif has_google_creds:
        print("⚠️  Tool 12 (Sheets): NEED SHEET ID - Have credentials but no sheet")
    else:
        print("⚠️  Tool 12 (Sheets): SIMULATION MODE - Need OAuth credentials")
    
    # Run tests
    print("\n" + "="*70)
    print("RUNNING FUNCTIONALITY TESTS")
    print("="*70)
    
    try:
        test_tool_9_10()
    except Exception as e:
        print(f"❌ Tools 9-10 test failed: {e}")
    
    try:
        test_tool_11()
    except Exception as e:
        print(f"❌ Tool 11 test failed: {e}")
    
    try:
        test_tool_12()
    except Exception as e:
        print(f"❌ Tool 12 test failed: {e}")
    
    # Final summary
    print("\n" + "="*70)
    print("QUICK SETUP COMMANDS")
    print("="*70)
    
    if not has_gemini:
        print("\n🔑 Enable Gemini AI (Tools 9-10):")
        print("   export GEMINI_API_KEY='your-key-from-aistudio.google.com'")
    
    if not has_google_creds:
        print("\n🔑 Enable Google Drive/Sheets (Tools 11-12):")
        print("   1. Follow guide: GOOGLE_MCP_SETUP.md")
        print("   2. export GOOGLE_CREDENTIALS_PATH='/path/to/credentials.json'")
        print("   3. export TOPO_AGENT_SHEET_ID='your-sheet-id'")
    
    print("\n" + "="*70)
    print("✅ Validation Complete!")
    print("="*70)

if __name__ == '__main__':
    main()
