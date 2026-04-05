#!/bin/bash
# Run TOPO-AGENT with Gemini AI enabled
# Automatically reads API key from data/apis.txt

cd "$(dirname "$0")"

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
    echo "   Run: python -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt"
    exit 1
fi

# Show mode
if [ -n "$GEMINI_API_KEY" ]; then
    echo ""
    echo "╔════════════════════════════════════════════════════════════╗"
    echo "║          TOPO-AGENT v2.0 — REAL AI MODE                    ║"
    echo "╚════════════════════════════════════════════════════════════╝"
    echo ""
    echo "✨ Gemini 2.5 Flash AI: ENABLED"
    echo "✨ Tools 9-10: REAL AI analysis"
    echo "⚠️  Tools 11-12: Simulation (no Google credentials)"
    echo ""
else
    echo ""
    echo "╔════════════════════════════════════════════════════════════╗"
    echo "║       TOPO-AGENT v2.0 — SIMULATION MODE                    ║"
    echo "╚════════════════════════════════════════════════════════════╝"
    echo ""
    echo "⚠️  All tools running in simulation mode"
    echo ""
fi

# Run main agent
python main.py "$@"
