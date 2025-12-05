#!/usr/bin/env python3
"""
Barcode Scanner for Clothing Store Identification

This program scans barcodes and identifies which clothing store they belong to
based on barcode patterns and company prefixes.
"""

import cv2
import numpy as np
from pyzbar import pyzbar
from PIL import Image
import argparse
import sys
import os
import time


class ClothingStoreIdentifier:
    """Identifies clothing stores based on barcode data."""
    
    def __init__(self, database_file='store_database.json'):
        # Try to load from external database file first
        self.database_file = database_file
        if os.path.exists(database_file):
            try:
                import json
                with open(database_file, 'r') as f:
                    self.store_patterns = json.load(f)
                print(f"📚 Loaded store database from {database_file}")
            except Exception as e:
                print(f"⚠️  Error loading database file: {e}")
                print("🔄 Using default database")
                self._load_default_database()
        else:
            print("📝 Using default store database")
            self._load_default_database()
    
    def _load_default_database(self):
        """Load the default store identification database."""
        # Store identification database based on UPC company prefixes and patterns
        self.store_patterns = {
            # Major clothing retailers and their barcode patterns
            'H&M': {
                'prefixes': ['87123', '87124', '87125'],
                'patterns': ['871'],
                'description': 'H&M (Hennes & Mauritz) - Swedish multinational clothing retailer'
            },
            'Zara': {
                'prefixes': ['84123', '84124'],
                'patterns': ['841'],
                'description': 'Zara - Spanish multinational fast-fashion company'
            },
            'Gap': {
                'prefixes': ['03612', '03613'],
                'patterns': ['036'],
                'description': 'Gap Inc. - American clothing and accessories retailer'
            },
            'Forever 21': {
                'prefixes': ['88432', '88433'],
                'patterns': ['884'],
                'description': 'Forever 21 - American fast fashion retailer'
            },
            'Target': {
                'prefixes': ['49000', '49001', '49002', '49003'],
                'patterns': ['490'],
                'description': 'Target - American big box department store chain'
            },
            'Walmart': {
                'prefixes': ['68113', '68114', '68115'],
                'patterns': ['681'],
                'description': 'Walmart - American multinational retail corporation'
            },
            'Uniqlo': {
                'prefixes': ['49123', '49124'],
                'patterns': ['491'],
                'description': 'Uniqlo - Japanese casual wear designer and retailer'
            },
            'Old Navy': {
                'prefixes': ['03614', '03615'],
                'patterns': ['036'],
                'description': 'Old Navy - American clothing and accessories retailing company'
            }
        }
    
    def identify_store(self, barcode_data):
        """
        Identify the store based on barcode data.
        
        Args:
            barcode_data (str): The decoded barcode string
            
        Returns:
            dict: Store information or None if not found
        """
        if not barcode_data or len(barcode_data) < 5:
            return None
            
        # Sort stores by prefix specificity (longer prefixes first)
        sorted_stores = sorted(
            self.store_patterns.items(),
            key=lambda x: max(len(prefix) for prefix in x[1]['prefixes']),
            reverse=True
        )
        
        # Check against known store patterns
        for store_name, store_info in sorted_stores:
            # Check prefixes (most specific first)
            sorted_prefixes = sorted(store_info['prefixes'], key=len, reverse=True)
            for prefix in sorted_prefixes:
                if barcode_data.startswith(prefix):
                    store_score = store_info.get('score', 5.0)
                    bcorp_certified = store_info.get('bcorp_certified', False)
                    
                    return {
                        'store': store_name,
                        'description': store_info['description'],
                        'match_type': 'prefix',
                        'matched_pattern': prefix,
                        'score': store_score,
                        'quality_rating': store_info.get('quality_rating', 'Unknown'),
                        'bcorp_certified': bcorp_certified,
                        'confidence': 'high' if store_score >= 7.0 else 'medium'
                    }
        
        # If no prefix match, check patterns
        for store_name, store_info in sorted_stores:
            for pattern in store_info['patterns']:
                if barcode_data.startswith(pattern):
                    store_score = store_info.get('score', 5.0)
                    bcorp_certified = store_info.get('bcorp_certified', False)
                    
                    return {
                        'store': store_name,
                        'description': store_info['description'],
                        'match_type': 'pattern',
                        'matched_pattern': pattern,
                        'score': store_score,
                        'quality_rating': store_info.get('quality_rating', 'Unknown'),
                        'bcorp_certified': bcorp_certified,
                        'confidence': 'medium' if store_score >= 6.0 else 'low'
                    }
        
        return None


class BarcodeScanner:
    """Handles barcode scanning from images and camera."""
    
    def __init__(self):
        self.identifier = ClothingStoreIdentifier()
    
    def scan_image(self, image_path):
        """
        Scan barcode from an image file.
        
        Args:
            image_path (str): Path to the image file
            
        Returns:
            list: List of detected barcodes with store information
        """
        try:
            # Load image
            image = cv2.imread(image_path)
            if image is None:
                print(f"Error: Could not load image from {image_path}")
                return []
            
            # Convert to PIL Image for pyzbar
            pil_image = Image.fromarray(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
            
            # Decode barcodes
            barcodes = pyzbar.decode(pil_image)
            
            results = []
            for barcode in barcodes:
                # Extract barcode data
                barcode_data = barcode.data.decode('utf-8')
                barcode_type = barcode.type
                
                # Identify store
                store_info = self.identifier.identify_store(barcode_data)
                
                result = {
                    'data': barcode_data,
                    'type': barcode_type,
                    'store_info': store_info
                }
                results.append(result)
            
            return results
            
        except Exception as e:
            print(f"Error scanning image: {e}")
            return []
    
    def scan_camera(self):
        """
        Scan barcodes from camera feed in real-time.
        """
        # Initialize camera
        cap = cv2.VideoCapture(0)
        
        if not cap.isOpened():
            print("Error: Could not open camera")
            print("Make sure your camera is connected and not being used by another application")
            return
        
        # Set camera properties and warm up
        try:
            cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)  # Reduce buffer lag
        except Exception as e:
            print(f"Warning: Could not set camera properties: {e}")
        
        # Warm up camera
        print("🔧 Warming up camera...")
        for i in range(5):  # Read and discard first 5 frames
            ret, frame = cap.read()
            if ret:
                break
            time.sleep(0.1)
        
        if not ret:
            print("Error: Camera failed to initialize properly")
            cap.release()
            return
        
        print("Camera opened. Press 'q' to quit, 's' to scan current frame")
        
        failed_frame_count = 0
        max_failed_frames = 5
        
        try:
            while True:
                ret, frame = cap.read()
                if not ret:
                    failed_frame_count += 1
                    print(f"Warning: Failed to grab frame (attempt {failed_frame_count}/{max_failed_frames})")
                    
                    if failed_frame_count >= max_failed_frames:
                        print("Error: Too many failed frames. Exiting...")
                        break
                    
                    time.sleep(0.1)
                    continue
                
                # Reset failed frame counter on success
                failed_frame_count = 0
                
                # Display frame
                cv2.imshow('Barcode Scanner - Press "s" to scan, "q" to quit', frame)
                
                key = cv2.waitKey(1) & 0xFF
                
                if key == ord('q'):
                    break
                elif key == ord('s'):
                    # Scan current frame
                    pil_image = Image.fromarray(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
                    barcodes = pyzbar.decode(pil_image)
                    
                    if barcodes:
                        for barcode in barcodes:
                            barcode_data = barcode.data.decode('utf-8')
                            store_info = self.identifier.identify_store(barcode_data)
                            
                            print(f"\n--- Barcode Detected ---")
                            print(f"Data: {barcode_data}")
                            print(f"Type: {barcode.type}")
                            
                            if store_info:
                                print(f"Store: {store_info['store']}")
                                print(f"Description: {store_info['description']}")
                                print(f"Match Type: {store_info['match_type']}")
                                print(f"Matched Pattern: {store_info['matched_pattern']}")
                                if 'confidence' in store_info:
                                    print(f"Confidence: {store_info['confidence']}")
                            else:
                                print("Store: Unknown (not in database)")
                    else:
                        print("No barcodes detected in current frame")
        
        finally:
            cap.release()
            cv2.destroyAllWindows()
    
    def print_results(self, results):
        """Print barcode scan results in a formatted way."""
        if not results:
            print("No barcodes detected.")
            return
        
        print(f"\n=== Barcode Scan Results ===")
        print(f"Found {len(results)} barcode(s):\n")
        
        for i, result in enumerate(results, 1):
            print(f"Barcode #{i}:")
            print(f"  Data: {result['data']}")
            print(f"  Type: {result['type']}")
            
            if result['store_info']:
                store = result['store_info']
                print(f"  Store: {store['store']}")
                print(f"  Description: {store['description']}")
                print(f"  Match Type: {store['match_type']}")
                print(f"  Matched Pattern: {store['matched_pattern']}")
                print(f"  Score: {store.get('score', 'N/A')}/10.0 ({store.get('quality_rating', 'Unknown')})")
                print(f"  B-Corp Certified: {'Yes' if store.get('bcorp_certified', False) else 'No'}")
                print(f"  Confidence: {store.get('confidence', 'unknown').title()}")
            else:
                print(f"  Store: Unknown (not in database)")
            print()


def main():
    """Main function to handle command line arguments and run the scanner."""
    parser = argparse.ArgumentParser(
        description="Scan barcodes and identify clothing stores",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python barcode_scanner.py --image sample_barcode.jpg
  python barcode_scanner.py --camera
  python barcode_scanner.py --help
        """
    )
    
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--image', '-i', type=str, help='Path to image file containing barcode')
    group.add_argument('--camera', '-c', action='store_true', help='Use camera for real-time scanning')
    
    args = parser.parse_args()
    
    scanner = BarcodeScanner()
    
    if args.image:
        # Scan from image file
        if not os.path.exists(args.image):
            print(f"Error: Image file '{args.image}' not found.")
            sys.exit(1)
        
        print(f"Scanning barcode from image: {args.image}")
        results = scanner.scan_image(args.image)
        scanner.print_results(results)
    
    elif args.camera:
        # Scan from camera
        print("Starting camera-based barcode scanning...")
        scanner.scan_camera()


if __name__ == "__main__":
    main()