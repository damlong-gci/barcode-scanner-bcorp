#!/usr/bin/env python3
"""
Simple test script for the barcode scanner functionality.
"""

from simple_scanner import ClothingStoreIdentifier


def run_basic_tests():
    """Run basic tests on the store identification functionality."""
    
    identifier = ClothingStoreIdentifier()
    
    test_cases = [
        ('871234567890', 'H&M'),
        ('841234567890', 'Zara'),
        ('036124567890', 'Gap'),
        ('884324567890', 'Forever 21'),
        ('490004567890', 'Target'),
        ('681134567890', 'Walmart'),
        ('491234567890', 'Uniqlo'),
        ('036144567890', 'Old Navy'),
        ('123456789012', None),  # Unknown
        ('', None),  # Empty string
        ('12', None),  # Too short
    ]
    
    print("=== Store Identification Tests ===\n")
    
    passed = 0
    total = len(test_cases)
    
    for barcode_data, expected_store in test_cases:
        result = identifier.identify_store(barcode_data)
        
        if result:
            actual_store = result['store']
            status = "✓ PASS" if actual_store == expected_store else "✗ FAIL"
        else:
            actual_store = None
            status = "✓ PASS" if expected_store is None else "✗ FAIL"
        
        if "PASS" in status:
            passed += 1
        
        print(f"{status} | Barcode: '{barcode_data}' | Expected: {expected_store} | Got: {actual_store}")
    
    print(f"\nTest Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed!")
        return True
    else:
        print("❌ Some tests failed!")
        return False


def demo_functionality():
    """Demonstrate the functionality with some examples."""
    
    print("\n=== Functionality Demo ===\n")
    
    from simple_scanner import SimpleBarcodeScanner
    
    scanner = SimpleBarcodeScanner()
    
    demo_barcodes = [
        ('871234567890', 'H&M barcode'),
        ('841234567890', 'Zara barcode'),
        ('036124567890', 'Gap barcode'),
        ('490004567890', 'Target barcode'),
        ('999999999999', 'Unknown store barcode'),
    ]
    
    for barcode_data, description in demo_barcodes:
        print(f"Testing {description}:")
        result = scanner.scan_manual_input(barcode_data)
        scanner.print_result(result)


if __name__ == "__main__":
    success = run_basic_tests()
    demo_functionality()
    
    if success:
        print("\n✅ All functionality working correctly!")
    else:
        print("\n❌ Some issues detected in testing!")
        exit(1)