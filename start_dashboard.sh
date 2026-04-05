#!/bin/bash
# Start TOPO-AGENT Web Dashboard with Gemini AI
# Automatically configures API key and launches server

cd "$(dirname "$0")"

echo "╔══════════════════════════════════════════════════════════╗"
echo "║     TOPO-AGENT Web Dashboard — Starting with AI         ║"
echo "╚══════════════════════════════════════════════════════════╝"
echo ""

# Read Gemini API key from data/apis.txt
if [ -f "data/apis.txt" ]; then
    GEMINI_KEY=$(grep -i "gimini\|gemini" data/apis.txt | cut -d'=' -f2 | tr -d ' ')
    
    if [ -n "$GEMINI_KEY" ]; then
        export GEMINI_API_KEY="$GEMINI_KEY"
        echo "✅ Gemini API key loaded from data/apis.txt"
    else
        echo "⚠️  No API key found in data/apis.txt"
        echo "   Running in simulation mode"
    fi
else
    echo "⚠️  File data/apis.txt not found"
    echo "   Running in simulation mode"
fi

# Activate virtual environment
if [ -d ".venv" ]; then
    source .venv/bin/activate
    echo "✅ Virtual environment activated"
else
    echo "❌ Virtual environment not found at .venv/"
    exit 1
fi

# Kill any existing server on port 8000
OLD_PID=$(lsof -ti:8000 2>/dev/null)
if [ -n "$OLD_PID" ]; then
    echo "⚠️  Stopping old server (PID: $OLD_PID)"
    kill $OLD_PID 2>/dev/null
    sleep 2
fi

# Show AI status
echo ""
if [ -n "$GEMINI_API_KEY" ]; then
    echo "╔════════════════════════════════════════════════════════════╗"
    echo "║          LAUNCHING WITH REAL AI MODE                       ║"
    echo "╚════════════════════════════════════════════════════════════╝"
    echo ""
    echo "✨ Gemini 2.5 Flash AI: ENABLED"
    echo "✨ Tools 9-10: REAL AI analysis"
    echo "⚠️  Tools 11-12: Simulation (no Google credentials)"
else
    echo "╔════════════════════════════════════════════════════════════╗"
    echo "║          LAUNCHING WITH SIMULATION MODE                    ║"
    echo "╚════════════════════════════════════════════════════════════╝"
    echo ""
    echo "⚠️  All tools running in simulation mode"
fi

echo ""
echo "🌐 Starting FastAPI server..."
echo ""

# Start server in background
nohup python server.py > /tmp/topo-agent-server.log 2>&1 &
SERVER_PID=$!

# Wait for server to start
sleep 3

# Check if server is running
if ps -p $SERVER_PID > /dev/null 2>&1; then
    echo "╔════════════════════════════════════════════════════════════╗"
    echo "║              ✅ SERVER STARTED SUCCESSFULLY!                ║"
    echo "╚════════════════════════════════════════════════════════════╝"
    echo ""
    echo "🌐 Dashboard:     http://localhost:8000"
    echo "📡 API Docs:      http://localhost:8000/docs"
    echo "📊 Server PID:    $SERVER_PID"
    echo "📝 Logs:          tail -f /tmp/topo-agent-server.log"
    echo ""
    echo "Press Ctrl+C to stop the server"
    echo ""
    
    # Follow logs
    tail -f /tmp/topo-agent-server.log
else
    echo "❌ Server failed to start!"
    echo "Check logs: cat /tmp/topo-agent-server.log"
    exit 1
fi
