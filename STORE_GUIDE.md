# 🏪 Adding Stores and Barcodes - Quick Guide

## Methods to Add New Stores/Barcodes

### 📱 **Method 1: Interactive Store Manager (Recommended)**
```bash
./run_store_manager.sh
```
**Features:**
- User-friendly menu interface
- Add new stores step-by-step
- Add prefixes/patterns to existing stores
- Test barcodes against database
- Save/load from external JSON file

### 🛠️ **Method 2: Direct Code Editing**
Edit `barcode_scanner.py` around line 25-85 in the `store_patterns` dictionary.

### 📄 **Method 3: JSON Database File**
Create/edit `store_database.json` with your custom patterns.

## 🎯 Understanding Prefixes vs Patterns

### **Prefixes** (Exact matches)
- **Use for**: Specific, known barcode starts
- **Example**: `'12345'` matches barcodes starting with exactly "12345"
- **Best for**: When you have actual barcode samples

### **Patterns** (Broader matches)  
- **Use for**: General company/manufacturer codes
- **Example**: `'123'` matches any barcode starting with "123"
- **Best for**: When you know the general manufacturer prefix

## 📋 Example: Adding a New Store

### Using the Store Manager:
1. Run `./run_store_manager.sh`
2. Choose "2. Add new store"
3. Enter store details:
   ```
   Store name: Nike
   Store description: Nike - American multinational corporation
   Prefix: 12345678901  (specific barcode you found)
   Pattern: 123          (general Nike manufacturer code)
   ```

### Manual JSON Format:
```json
{
  "Nike": {
    "prefixes": ["12345678901", "12345678902"],
    "patterns": ["123", "124"],
    "description": "Nike - American multinational corporation"
  }
}
```

## 🔍 How to Find Barcode Patterns

1. **Scan real products** with the camera scanner
2. **Look for common prefixes** in barcodes from the same store
3. **Research UPC company codes** online
4. **Test patterns** using the store manager's test feature

## 📊 Barcode Types Supported

- **UPC-A** (12 digits) - Most common in US
- **UPC-E** (8 digits) - Compressed UPC
- **EAN-13** (13 digits) - European standard
- **Code 128** - Variable length
- **And many more!**

## 🚀 Quick Examples

### Add Popular Stores:
```bash
# Nike (example patterns)
Prefixes: ["886061", "886062"]
Patterns: ["886"]

# Adidas (example patterns)  
Prefixes: ["491234", "491235"]
Patterns: ["491"]

# Levi's (example patterns)
Prefixes: ["037100", "037101"] 
Patterns: ["037"]
```

## 💡 Pro Tips

1. **Start specific, go general**: Use exact prefixes first, add patterns later
2. **Test with real barcodes**: Always test with actual product barcodes
3. **Backup your database**: The JSON file is saved automatically
4. **Check for conflicts**: Make sure patterns don't overlap between stores
5. **Use the test feature**: Verify your patterns work before using them

## 🔧 Troubleshooting

- **Pattern too broad?** Use longer, more specific prefixes
- **Not detecting store?** Check if barcode matches your patterns exactly
- **False positives?** Make patterns more specific or use exact prefixes
- **Database not loading?** Check JSON syntax in `store_database.json`

## 📁 Files Created
- `store_database.json` - Your custom store database
- `manage_stores.py` - Store management tool
- `run_store_manager.sh` - Easy launcher script