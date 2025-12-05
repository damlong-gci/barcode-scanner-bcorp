#!/bin/bash
# Script to run the barcode scanner with camera

# Activate the virtual environment and run the camera scanner
cd "$(dirname "$0")"
source barcode_env/bin/activate
echo "Starting camera barcode scanner..."
echo "Instructions:"
echo "- Point your camera at a barcode"
echo "- Press 's' to scan the current frame"
echo "- Press 'q' to quit"
echo ""
python barcode_scanner.py --camera