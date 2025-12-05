#!/bin/bash
# Script to easily run the barcode scanner with the virtual environment

# Activate the virtual environment and run the test scanner
cd "$(dirname "$0")"
source barcode_env/bin/activate
python test_scanner.py