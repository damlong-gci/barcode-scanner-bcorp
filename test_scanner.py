#!/usr/bin/env python3
"""
Test script for the barcode scanner.
This generates sample barcodes for testing the store identification functionality.
"""

import qrcode
from PIL import Image, ImageDraw, ImageFont
import os


def create_sample_barcodes():
    """Create sample barcode images for testing."""
    
    # Create test_images directory
    os.makedirs('test_images', exist_ok=True)
    
    # Sample barcode data for different stores
    test_barcodes = {
        'hm_shirt.png': '871234567890',
        'zara_pants.png': '841234567890', 
        'gap_jacket.png': '036124567890',
        'forever21_dress.png': '884324567890',
        'target_shoes.png': '490004567890',
        'walmart_socks.png': '681134567890',
        'uniqlo_tshirt.png': '491234567890',
        'oldnavy_jeans.png': '036144567890',
        'unknown_brand.png': '123456789012'
    }
    
    print("Creating sample barcode images...")
    
    for filename, barcode_data in test_barcodes.items():
        # Create a simple text-based "barcode" image for testing
        # In a real scenario, you would use proper barcode generation libraries
        img = Image.new('RGB', (300, 150), color='white')
        draw = ImageDraw.Draw(img)
        
        # Try to use a default font, fallback to basic if not available
        try:
            font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 16)
        except:
            font = ImageFont.load_default()
        
        # Draw barcode data as text (simplified for demo)
        text = f"Barcode: {barcode_data}"
        bbox = draw.textbbox((0, 0), text, font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        
        x = (300 - text_width) // 2
        y = (150 - text_height) // 2
        
        draw.text((x, y), text, fill='black', font=font)
        
        # Save image
        filepath = os.path.join('test_images', filename)
        img.save(filepath)
        print(f"Created {filepath}")
    
    print(f"\nSample barcode images created in 'test_images/' directory")


def run_tests():
    """Run basic tests on the barcode scanner."""
    from barcode_scanner import ClothingStoreIdentifier
    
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
    ]
    
    print("\n=== Running Store Identification Tests ===")
    
    for barcode_data, expected_store in test_cases:
        result = identifier.identify_store(barcode_data)
        
        if result:
            actual_store = result['store']
            status = "✓ PASS" if actual_store == expected_store else "✗ FAIL"
        else:
            actual_store = None
            status = "✓ PASS" if expected_store is None else "✗ FAIL"
        
        print(f"{status} | Barcode: {barcode_data} | Expected: {expected_store} | Got: {actual_store}")
    
    print("\nTest completed!")


if __name__ == "__main__":
    create_sample_barcodes()
    run_tests()