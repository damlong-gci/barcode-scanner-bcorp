#!/bin/bash
# Script to run the store database manager

# Activate the virtual environment and run the store manager
cd "$(dirname "$0")"
source barcode_env/bin/activate
echo "🏪 Starting Store Database Manager..."
echo ""
python manage_stores.py