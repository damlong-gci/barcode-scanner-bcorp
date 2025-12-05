# Usage Examples for Clothing Store Barcode Scanner

This document provides examples of how to use the barcode scanner program.

## Quick Start (Simplified Scanner)

The `simple_scanner.py` works without camera dependencies and is perfect for testing and manual barcode entry.

### Analyze a Single Barcode
```bash
python3 simple_scanner.py --barcode 871234567890
```

Output:
```
=== Barcode Analysis Result ===
Barcode Data: 871234567890
Store: H&M
Description: H&M (Hennes & Mauritz) - Swedish multinational clothing retailer
Match Type: prefix
Matched Pattern: 87123
```

### Interactive Mode
```bash
python3 simple_scanner.py --interactive
```

This allows you to enter multiple barcodes:
```
=== Interactive Barcode Scanner ===
Enter barcode data to identify stores. Type 'quit' to exit.

Enter barcode data: 841234567890
=== Barcode Analysis Result ===
Barcode Data: 841234567890
Store: Zara
Description: Zara - Spanish multinational fast-fashion company
Match Type: prefix
Matched Pattern: 84123

Enter barcode data: quit
Goodbye!
```

### List All Supported Stores
```bash
python3 simple_scanner.py --list-stores
```

### Demo Mode (Default)
```bash
python3 simple_scanner.py
```

## Full Scanner (With Camera Support)

The `barcode_scanner.py` provides full functionality including camera scanning. First install dependencies:

```bash
pip install -r requirements.txt
```

### Scan from Image File
```bash
python3 barcode_scanner.py --image sample_barcode.jpg
```

### Real-time Camera Scanning
```bash
python3 barcode_scanner.py --camera
```

## Example Barcodes for Testing

Here are some sample barcodes you can use for testing:

| Store | Sample Barcode | Expected Result |
|-------|----------------|-----------------|
| H&M | 871234567890 | H&M |
| Zara | 841234567890 | Zara |
| Gap | 036124567890 | Gap |
| Forever 21 | 884324567890 | Forever 21 |
| Target | 490004567890 | Target |
| Walmart | 681134567890 | Walmart |
| Uniqlo | 491234567890 | Uniqlo |
| Old Navy | 036144567890 | Old Navy |
| Unknown | 123456789012 | Unknown (not in database) |

## Testing the Implementation

Run the test suite:
```bash
python3 test_simple.py
```

This will run all tests and demonstrate the functionality.

## Adding New Stores

To add support for new clothing stores, edit the `store_patterns` dictionary in the `ClothingStoreIdentifier` class:

```python
'New Store': {
    'prefixes': ['12345', '12346'],
    'patterns': ['123'],
    'description': 'New Store - Description of the store'
}
```

## Notes

- The program uses UPC company prefixes to identify stores
- More specific prefixes take priority over general patterns
- The database includes major clothing retailers but can be expanded
- For real barcode scanning, the full scanner with camera support is recommended