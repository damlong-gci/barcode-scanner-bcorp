# 📋 Complete Code Index

## 🔗 **Where to Find the Full Code**

### **Primary Repository:**
- **GitHub**: `https://github.com/damianlong/barcode-scanner-bcorp`
- **Local Path**: `/Users/damianlong/Downloads/GCI_stuff-1/`

### **Setup Instructions:**
1. **Clone**: `git clone https://github.com/damianlong/barcode-scanner-bcorp.git`
2. **Setup**: `./setup_for_new_user.sh`
3. **Run**: `./run_realtime_scanner.sh`

---

## 📁 **Complete File Structure & Code Location**

### **🎯 Core Scanner Files**
| File | Purpose | Lines | Key Features |
|------|---------|-------|--------------|
| `realtime_scanner.py` | Main camera scanner | 309 | Live barcode detection, B-Corp popups |
| `barcode_scanner.py` | Core identification engine | 353 | Store matching, CLI interface |
| `advanced_scanner.py` | Enhanced scanner | 354 | Desktop notifications, visual overlays |
| `manage_stores.py` | Store database manager | 402 | Interactive store management |

### **🗄️ Database & Configuration**
| File | Purpose | Format |
|------|---------|--------|
| `store_database.json` | Store patterns & B-Corp data | JSON |
| `requirements.txt` | Python dependencies | Text |
| `metadata_enhanced_database.json` | Enhanced database schema | JSON |

### **🔧 Setup & Utilities**
| File | Purpose |
|------|---------|
| `setup_for_new_user.sh` | Automated environment setup |
| `camera_test.py` | Camera troubleshooting |
| `test_scanner.py` | Comprehensive testing |
| `code_analyzer.py` | Project metadata extraction |

### **📊 Metadata & Analytics**
| File | Purpose |
|------|---------|
| `metadata_enhanced_scanner.py` | Scan tracking & analytics |
| `git_metadata_extractor.py` | Git history analysis |
| `code_metadata.json` | Project structure data |

### **🚀 Launcher Scripts**
| File | Command | Purpose |
|------|---------|---------|
| `run_realtime_scanner.sh` | `./run_realtime_scanner.sh` | Start camera scanner |
| `run_advanced_scanner.sh` | `./run_advanced_scanner.sh` | Enhanced scanner |
| `run_store_manager.sh` | `./run_store_manager.sh` | Manage store database |
| `run_camera_test.sh` | `./run_camera_test.sh` | Test camera setup |

---

## 🏗️ **Architecture Overview**

```
barcode-scanner-bcorp/
├── 🎥 Scanner Core
│   ├── realtime_scanner.py     # Main camera interface
│   ├── barcode_scanner.py      # Core logic
│   └── advanced_scanner.py     # Enhanced features
├── 🗄️ Database
│   ├── store_database.json     # Store data
│   └── manage_stores.py        # Database management
├── 🔧 Tools & Utilities
│   ├── setup_for_new_user.sh   # Auto setup
│   ├── camera_test.py          # Diagnostics
│   └── test_scanner.py         # Testing
├── 📊 Analytics
│   ├── metadata_enhanced_scanner.py
│   ├── code_analyzer.py
│   └── git_metadata_extractor.py
└── 📚 Documentation
    ├── README.md               # Main documentation
    ├── USAGE.md               # User guide
    ├── COLLABORATION.md       # Developer guide
    └── STORE_GUIDE.md         # Store management
```

---

## 🔍 **Key Code Locations**

### **B-Corp Certification Logic:**
- **File**: `barcode_scanner.py`, lines 15-120
- **Database**: `store_database.json`, `bcorp_certified` field
- **Display**: `realtime_scanner.py`, lines 92-95

### **Camera Integration:**
- **Main Loop**: `realtime_scanner.py`, lines 175-260  
- **Error Handling**: `realtime_scanner.py`, lines 151-190
- **Frame Processing**: `realtime_scanner.py`, lines 200-240

### **Store Identification:**
- **Pattern Matching**: `barcode_scanner.py`, lines 70-150
- **Confidence Scoring**: `barcode_scanner.py`, lines 100-130
- **Database Queries**: `manage_stores.py`, lines 50-120

### **Visual Interface:**
- **Popup Overlays**: `realtime_scanner.py`, lines 62-140
- **Notifications**: `advanced_scanner.py`, lines 45-85
- **Console Output**: All scanner files, search for `print(f"🔍`

---

## 🚀 **Quick Access Commands**

### **View Specific Code Sections:**
```bash
# Core identification logic
cat barcode_scanner.py | sed -n '70,150p'

# Camera integration 
cat realtime_scanner.py | sed -n '175,260p'

# B-Corp certification display
grep -n "bcorp_certified\|B-Corp" *.py
```

### **Run Different Components:**
```bash
# Real-time scanner
./run_realtime_scanner.sh

# Store management
./run_store_manager.sh

# Camera diagnostics
./run_camera_test.sh
```

---

## 📞 **Contact & Collaboration**

- **Issues**: Create GitHub issues for bugs/features
- **Pull Requests**: Fork repo and submit PRs
- **Documentation**: See `COLLABORATION.md` for dev guidelines
- **Setup Help**: Run `./setup_for_new_user.sh` for automated setup

---

*Last Updated: December 5, 2025*
*Total Project Size: 10 Python files, 52 functions, 9 classes*