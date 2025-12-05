#!/bin/bash
# Script to run the advanced barcode scanner with pop-ups and notifications

# Activate the virtual environment and run the advanced scanner
cd "$(dirname "$0")"
source barcode_env/bin/activate
echo "🚀 Starting Advanced Barcode Scanner with Pop-ups..."
echo ""
python advanced_scanner.py