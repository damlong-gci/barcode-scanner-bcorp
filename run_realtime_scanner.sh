#!/bin/bash
# Script to run the real-time barcode scanner

# Activate the virtual environment and run the real-time scanner
cd "$(dirname "$0")"
source barcode_env/bin/activate
echo "🚀 Starting Real-time Barcode Scanner..."
echo ""
python realtime_scanner.py