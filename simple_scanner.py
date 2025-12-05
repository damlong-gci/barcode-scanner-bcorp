#!/usr/bin/env python3
"""
Simplified Barcode Scanner for Clothing Store Identification

This program identifies clothing stores based on barcode patterns without camera dependencies.
For demonstration and testing purposes.
"""

import argparse
import sys
import os


class ClothingStoreIdentifier:
    """Identifies clothing stores based on barcode data."""
    
    def __init__(self):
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
                    return {
                        'store': store_name,
                        'description': store_info['description'],
                        'match_type': 'prefix',
                        'matched_pattern': prefix
                    }
        
        # If no prefix match, check patterns
        for store_name, store_info in sorted_stores:
            for pattern in store_info['patterns']:
                if barcode_data.startswith(pattern):
                    return {
                        'store': store_name,
                        'description': store_info['description'],
                        'match_type': 'pattern',
                        'matched_pattern': pattern,
                        'confidence': 'medium'
                    }
        
        return None
    
    def list_supported_stores(self):
        """List all supported stores and their patterns."""
        print("=== Supported Clothing Stores ===\n")
        
        for store_name, store_info in self.store_patterns.items():
            print(f"Store: {store_name}")
            print(f"Description: {store_info['description']}")
            print(f"Barcode Prefixes: {', '.join(store_info['prefixes'])}")
            print(f"Pattern: {', '.join(store_info['patterns'])}")
            print("-" * 50)


class SimpleBarcodeScanner:
    """Handles barcode identification from manual input."""
    
    def __init__(self):
        self.identifier = ClothingStoreIdentifier()
    
    def scan_manual_input(self, barcode_data):
        """
        Identify store from manually entered barcode data.
        
        Args:
            barcode_data (str): The barcode string to analyze
            
        Returns:
            dict: Store information result
        """
        store_info = self.identifier.identify_store(barcode_data)
        
        result = {
            'data': barcode_data,
            'store_info': store_info
        }
        
        return result
    
    def print_result(self, result):
        """Print barcode scan result in a formatted way."""
        print(f"\n=== Barcode Analysis Result ===")
        print(f"Barcode Data: {result['data']}")
        
        if result['store_info']:
            store = result['store_info']
            print(f"Store: {store['store']}")
            print(f"Description: {store['description']}")
            print(f"Match Type: {store['match_type']}")
            print(f"Matched Pattern: {store['matched_pattern']}")
            if 'confidence' in store:
                print(f"Confidence: {store['confidence']}")
        else:
            print(f"Store: Unknown (not in database)")
        print()


def main():
    """Main function to handle command line arguments and run the scanner."""
    parser = argparse.ArgumentParser(
        description="Identify clothing stores from barcode data",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python simple_scanner.py --barcode 871234567890
  python simple_scanner.py --interactive
  python simple_scanner.py --list-stores
        """
    )
    
    group = parser.add_mutually_exclusive_group()
    group.add_argument('--barcode', '-b', type=str, help='Barcode data to analyze')
    group.add_argument('--interactive', '-i', action='store_true', help='Interactive mode for multiple barcodes')
    group.add_argument('--list-stores', '-l', action='store_true', help='List all supported stores')
    
    args = parser.parse_args()
    
    scanner = SimpleBarcodeScanner()
    
    if args.barcode:
        # Analyze single barcode
        result = scanner.scan_manual_input(args.barcode)
        scanner.print_result(result)
    
    elif args.interactive:
        # Interactive mode
        print("=== Interactive Barcode Scanner ===")
        print("Enter barcode data to identify stores. Type 'quit' to exit.\n")
        
        while True:
            try:
                barcode_input = input("Enter barcode data: ").strip()
                
                if barcode_input.lower() in ['quit', 'exit', 'q']:
                    print("Goodbye!")
                    break
                
                if not barcode_input:
                    continue
                
                result = scanner.scan_manual_input(barcode_input)
                scanner.print_result(result)
                
            except KeyboardInterrupt:
                print("\nGoodbye!")
                break
    
    elif args.list_stores:
        # List supported stores
        scanner.identifier.list_supported_stores()
    
    else:
        # Default: show help and run a demo
        parser.print_help()
        print("\n=== Demo Mode ===")
        print("Testing with sample barcodes:\n")
        
        demo_barcodes = [
            '871234567890',  # H&M
            '841234567890',  # Zara
            '036124567890',  # Gap
            '884324567890',  # Forever 21
            '123456789012',  # Unknown
        ]
        
        for barcode in demo_barcodes:
            result = scanner.scan_manual_input(barcode)
            scanner.print_result(result)


if __name__ == "__main__":
    main()