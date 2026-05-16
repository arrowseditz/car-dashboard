#!/bin/bash

echo "=========================================="
echo "   Car Sales Dashboard Launcher"
echo "=========================================="
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed"
    echo "Please install Python from: https://www.python.org/downloads/"
    exit 1
fi

echo "[1/3] Installing dependencies..."
echo ""
python3 -m pip install streamlit pandas plotly numpy -q

if [ $? -ne 0 ]; then
    echo "ERROR: Failed to install dependencies"
    exit 1
fi

echo ""
echo "[2/3] Dependencies installed successfully!"
echo ""
echo "[3/3] Starting dashboard..."
echo ""
echo "The dashboard will open at: http://localhost:8501"
echo ""
echo "Press Ctrl+C to stop the dashboard"
echo ""

python3 -m streamlit run dashboard.py
