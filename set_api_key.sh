#!/bin/bash
# Helper script to set Gemini API key for AI features

echo "╔════════════════════════════════════════════════════════╗"
echo "║  TOPO-AGENT — Gemini API Key Configuration            ║"
echo "╚════════════════════════════════════════════════════════╝"
echo ""

if [ -n "$1" ]; then
    # API key provided as argument
    export GEMINI_API_KEY="$1"
    echo "✅ GEMINI_API_KEY set for current session"
    echo ""
    echo "To make it permanent, add to your ~/.bashrc or ~/.zshrc:"
    echo "  export GEMINI_API_KEY='$1'"
else
    echo "📝 Get your free Gemini API key at:"
    echo "   https://aistudio.google.com/app/apikey"
    echo ""
    echo "Usage:"
    echo "  source set_api_key.sh YOUR_API_KEY"
    echo ""
    echo "Or set manually:"
    echo "  export GEMINI_API_KEY='your-key-here'"
fi
