#!/bin/bash
# Setup script for new contributors to the barcode scanner project

echo "🚀 Setting up Barcode Scanner Project for New User..."
echo "=================================================="

# Check if running on macOS
if [[ "$OSTYPE" == "darwin"* ]]; then
    echo "✅ Detected macOS"
    
    # Check if Homebrew is installed
    if ! command -v brew &> /dev/null; then
        echo "📦 Installing Homebrew..."
        /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
        
        # Add Homebrew to PATH for Apple Silicon Macs
        echo 'eval "$(/opt/homebrew/bin/brew shellenv)"' >> ~/.zprofile
        eval "$(/opt/homebrew/bin/brew shellenv)"
    else
        echo "✅ Homebrew already installed"
    fi
    
    # Install system dependencies
    echo "📚 Installing system dependencies..."
    brew install zbar python
    
    PYTHON_CMD="/opt/homebrew/bin/python3"
else
    echo "⚠️  Non-macOS detected. Please install:"
    echo "   - Python 3.9+"
    echo "   - zbar library"
    echo "   - OpenCV dependencies"
    
    PYTHON_CMD="python3"
fi

# Create virtual environment
echo "🐍 Creating Python virtual environment..."
$PYTHON_CMD -m venv barcode_env

# Activate virtual environment
echo "🔌 Activating virtual environment..."
source barcode_env/bin/activate

# Install Python dependencies
echo "📦 Installing Python packages..."
pip install -r requirements.txt qrcode

# Make scripts executable
echo "🔧 Setting up executable scripts..."
chmod +x *.sh

# Test installation
echo "🧪 Testing installation..."
echo "Testing basic imports..."
python -c "
try:
    import cv2
    import pyzbar
    from PIL import Image
    import numpy as np
    import qrcode
    print('✅ All dependencies imported successfully!')
except ImportError as e:
    print(f'❌ Import error: {e}')
    exit(1)
"

# Create initial database
echo "🏪 Initializing store database..."
python -c "
from barcode_scanner import ClothingStoreIdentifier
import json

identifier = ClothingStoreIdentifier()
with open('store_database.json', 'w') as f:
    json.dump(identifier.store_patterns, f, indent=2)
print('✅ Store database initialized')
"

echo ""
echo "🎉 Setup Complete!"
echo "=================="
echo ""
echo "📋 Available Commands:"
echo "  ./run_scanner.sh           - Run test scanner"
echo "  ./run_realtime_scanner.sh  - Real-time camera scanner"
echo "  ./run_store_manager.sh     - Manage store database"
echo ""
echo "📖 Documentation:"
echo "  README.md           - Project overview"
echo "  STORE_GUIDE.md      - How to add stores"
echo "  COLLABORATION.md    - Team collaboration guide"
echo ""
echo "🚀 Quick Start:"
echo "  1. Run: ./run_realtime_scanner.sh"
echo "  2. Point camera at a barcode"
echo "  3. See store identification in action!"
echo ""
echo "💡 Need help? Check the documentation or ask the team!"
echo "Happy coding! 🚀"