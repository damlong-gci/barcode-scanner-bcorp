#!/bin/bash
# Script to test camera functionality

# Activate the virtual environment and run camera test
cd "$(dirname "$0")"
source barcode_env/bin/activate
echo "🔧 Testing Camera Setup..."
echo ""
python camera_test.py