#!/bin/bash
# WFM Scheduling Agents - Web App Launcher
# Double-click this file to start the webapp!

echo "🚀 Starting WFM Scheduling Agents Web App..."
echo ""
echo "The app will open in your browser automatically."
echo "If it doesn't open, visit: http://localhost:8501"
echo ""
echo "Press Ctrl+C to stop the server."
echo ""

cd "$(dirname "$0")"
streamlit run app.py
