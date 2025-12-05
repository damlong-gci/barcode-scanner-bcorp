#!/bin/bash
# Script to package the project for sharing

echo "📦 Creating shareable package of Barcode Scanner project..."
echo "========================================================="
echo ""
echo "🔗 FULL CODE ACCESS INFORMATION:"
echo "   GitHub Repository: https://github.com/damianlong/barcode-scanner-bcorp"
echo "   Local Path: $(pwd)"
echo "   Setup Command: ./setup_for_new_user.sh"
echo "   Main Scanner: ./run_realtime_scanner.sh"
echo ""

# Get current directory name
PROJECT_DIR=$(basename "$(pwd)")
PACKAGE_NAME="barcode-scanner-$(date +%Y%m%d)"

# Create a temporary directory for packaging
TEMP_DIR="/tmp/${PACKAGE_NAME}"
mkdir -p "$TEMP_DIR"

echo "📁 Copying project files..."

# Copy all necessary files (excluding virtual environment and cache files)
cp -r . "$TEMP_DIR/" 2>/dev/null

# Remove virtual environment and other large/unnecessary files
rm -rf "$TEMP_DIR/barcode_env"
rm -rf "$TEMP_DIR/.git" 
rm -rf "$TEMP_DIR/__pycache__"
rm -rf "$TEMP_DIR/.DS_Store"
rm -rf "$TEMP_DIR/*.pyc"

# Create package info file
cat > "$TEMP_DIR/PACKAGE_INFO.md" << EOF
# 📦 Barcode Scanner Project Package

**Created:** $(date)
**From:** $(whoami)@$(hostname)
**Version:** Portable Package

## 🚀 Quick Setup Instructions

1. **Extract this package** to your desired location
2. **Open terminal** and navigate to the project folder
3. **Run the setup script:**
   \`\`\`bash
   ./setup_for_new_user.sh
   \`\`\`
4. **Start scanning:**
   \`\`\`bash
   ./run_realtime_scanner.sh
   \`\`\`

## 📋 What's Included

- ✅ All source code files
- ✅ Documentation and guides
- ✅ Sample test images
- ✅ Auto-setup script
- ✅ Requirements file
- ✅ Launcher scripts

## 💡 Need Help?

- Read README.md for overview
- Check COLLABORATION.md for team setup
- See STORE_GUIDE.md for adding stores

**Happy coding!** 🚀
EOF

# Create ZIP file
echo "🗜️  Creating ZIP archive..."
cd /tmp
zip -r "${PACKAGE_NAME}.zip" "$PACKAGE_NAME" > /dev/null 2>&1

# Move to Downloads folder
DOWNLOADS_DIR="$HOME/Downloads"
mv "/tmp/${PACKAGE_NAME}.zip" "$DOWNLOADS_DIR/"

# Clean up temp directory
rm -rf "$TEMP_DIR"

echo ""
echo "✅ Package created successfully!"
echo "📍 Location: $DOWNLOADS_DIR/${PACKAGE_NAME}.zip"
echo ""
echo "📊 Package contents:"
unzip -l "$DOWNLOADS_DIR/${PACKAGE_NAME}.zip" | head -20
echo ""
echo "📨 Ready to share! You can now:"
echo "   • Email the ZIP file"
echo "   • Upload to Google Drive/Dropbox"
echo "   • Share via USB drive"
echo "   • Send through messaging apps"
echo ""
echo "📏 Package size: $(ls -lh "$DOWNLOADS_DIR/${PACKAGE_NAME}.zip" | awk '{print $5}')"
echo ""
echo "🎯 Recipient instructions:"
echo "   1. Extract the ZIP file"
echo "   2. Run: ./setup_for_new_user.sh"
echo "   3. Start scanning: ./run_realtime_scanner.sh"