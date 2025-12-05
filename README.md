# 🛒 Barcode Scanner for Clothing Store Identification

A real-time barcode scanner that identifies clothing stores based on product barcodes using computer vision and pattern matching, with B-Corp certification tracking.

![Demo](https://img.shields.io/badge/demo-camera%20ready-brightgreen) ![Python](https://img.shields.io/badge/python-3.14+-blue) ![Platform](https://img.shields.io/badge/platform-macOS%20%7C%20Linux%20%7C%20Windows-lightgrey)

## 📍 **Access the Full Code**

### **For Complete Code Access:**
- **GitHub Repository**: [barcode-scanner-bcorp](https://github.com/damianlong/barcode-scanner-bcorp)
- **Local Setup**: Use `./setup_for_new_user.sh` for automatic environment setup
- **Code Structure**: See [Project Architecture](#-project-architecture) below
- **Documentation**: Check `USAGE.md`, `COLLABORATION.md`, and `STORE_GUIDE.md`

### **Quick Clone & Run:**
```bash
git clone https://github.com/damianlong/barcode-scanner-bcorp.git
cd barcode-scanner-bcorp
./setup_for_new_user.sh
./run_realtime_scanner.sh
```

## ✨ Features

- 📱 **Real-time camera scanning** - Point and scan barcodes instantly
- 🏪 **Store identification** - Recognizes Nike, Patagonia, Brandi Melvil and more
- 🌱 **B-Corp certification tracking** - Visual indicators for certified businesses
- 🎯 **Multiple barcode formats** - UPC, EAN, Code128, and others
- 📊 **Scoring system** - Quality ratings from 1.0-10.0 scale
- 🛠️ **Easy store management** - Add new stores and barcode patterns
- 🖼️ **Image scanning** - Scan from image files too
- 🎨 **Visual feedback** - Pop-ups with store info and certification status

## 🏗️ Project Architecture

### **Core Files:**
- `realtime_scanner.py` - Main camera-based scanner with live detection
- `barcode_scanner.py` - Core identification engine and CLI interface  
- `manage_stores.py` - Interactive store database management
- `store_database.json` - Store patterns, scores, and B-Corp certification data

### **Advanced Features:**
- `advanced_scanner.py` - Enhanced scanner with desktop notifications
- `metadata_enhanced_scanner.py` - Comprehensive scan tracking and analytics
- `code_analyzer.py` - Project metadata extraction tool

### **Setup & Testing:**
- `setup_for_new_user.sh` - Automated environment setup
- `test_scanner.py` - Comprehensive test suite
- `camera_test.py` - Camera troubleshooting utility

## 🚀 Quick Start

### New Contributors Setup
```bash
git clone <your-repo-url>
cd barcode-scanner
./setup_for_new_user.sh
```

### Manual Installation

1. Clone this repository:
```bash
git clone https://github.com/damlong-gci/GCI_stuff.git
cd GCI_stuff
```

2. Install required dependencies:
```bash
pip install -r requirements.txt
```

**Note**: On some systems, you may need to install additional system packages for OpenCV:
- Ubuntu/Debian: `sudo apt-get install libzbar0`
- macOS: `brew install zbar`

## Usage

### Scan from Image File
```bash
python barcode_scanner.py --image path/to/barcode_image.jpg
```

### Real-time Camera Scanning
```bash
python barcode_scanner.py --camera
```

When using camera mode:
- Press 's' to scan the current frame
- Press 'q' to quit

### Help
```bash
python barcode_scanner.py --help
```

## Testing

Run the test script to verify functionality:
```bash
python test_scanner.py
```

This will:
1. Create sample barcode images in the `test_images/` directory
2. Run store identification tests

## How It Works

The program uses barcode company prefixes and patterns to identify stores:

- **H&M**: Prefixes 87123-87125
- **Zara**: Prefixes 84123-84124  
- **Gap**: Prefixes 03612-03613
- **Forever 21**: Prefixes 88432-88433
- **Target**: Prefixes 49000-49003
- **Walmart**: Prefixes 68113-68115
- **Uniqlo**: Prefixes 49123-49124
- **Old Navy**: Prefixes 03614-03615

## Dependencies

- `opencv-python`: For image processing and camera access
- `pyzbar`: For barcode decoding
- `Pillow`: For image manipulation
- `numpy`: For numerical operations

## Example Output

```
=== Barcode Scan Results ===
Found 1 barcode(s):

Barcode #1:
  Data: 871234567890
  Type: EAN13
  Store: H&M
  Description: H&M (Hennes & Mauritz) - Swedish multinational clothing retailer
  Match Type: prefix
  Matched Pattern: 87123
```

## Contributing

Feel free to contribute by:
- Adding more store patterns
- Improving barcode detection accuracy
- Adding support for additional barcode formats
- Enhancing the user interface

## License

This project is open source and available under the MIT License.
