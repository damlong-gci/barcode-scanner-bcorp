#!/usr/bin/env python3
"""
Store Database Manager
Tool to add, remove, and manage store barcode patterns
"""

import json
import os
from barcode_scanner import ClothingStoreIdentifier


class StoreDatabaseManager:
    """Manages the store barcode database."""
    
    def __init__(self, database_file='store_database.json'):
        self.database_file = database_file
        self.load_database()
    
    def _get_quality_rating(self, score):
        """Convert numeric score to quality rating."""
        if score >= 9.0:
            return "Excellent"
        elif score >= 7.5:
            return "Very Good"
        elif score >= 6.0:
            return "Good"
        elif score >= 4.5:
            return "Fair"
        elif score >= 3.0:
            return "Poor"
        else:
            return "Very Poor"
    
    def _migrate_old_database(self, store_patterns):
        """Migrate old database format to include scores."""
        migrated = False
        for store_name, store_info in store_patterns.items():
            if 'score' not in store_info:
                # Assign default scores based on data quality
                if len(store_info.get('prefixes', [])) >= 2:
                    score = 7.0  # Good quality - multiple prefixes
                elif len(store_info.get('prefixes', [])) == 1:
                    score = 6.0  # Fair quality - single prefix
                elif len(store_info.get('patterns', [])) >= 1:
                    score = 5.0  # Average quality - pattern-based
                else:
                    score = 3.0  # Poor quality - no data
                
                store_info['score'] = score
                store_info['quality_rating'] = self._get_quality_rating(score)
                store_info['bcorp_certified'] = score >= 7.0
                migrated = True
        
        return store_patterns, migrated
    
    def load_database(self):
        """Load store database from file or create default."""
        if os.path.exists(self.database_file):
            with open(self.database_file, 'r') as f:
                store_patterns = json.load(f)
            
            # Migrate old format if needed
            store_patterns, migrated = self._migrate_old_database(store_patterns)
            self.store_patterns = store_patterns
            
            if migrated:
                print("🔄 Migrated database to include scoring system")
                self.save_database()
        else:
            # Create default database from existing ClothingStoreIdentifier
            from barcode_scanner import ClothingStoreIdentifier
            identifier = ClothingStoreIdentifier()
            self.store_patterns = identifier.store_patterns
            
            # Add scores to default database
            self.store_patterns, _ = self._migrate_old_database(self.store_patterns)
            self.save_database()
    
    def save_database(self):
        """Save store database to file."""
        with open(self.database_file, 'w') as f:
            json.dump(self.store_patterns, f, indent=2)
        print(f"✅ Database saved to {self.database_file}")
    
    def add_store(self, store_name, prefixes=None, patterns=None, description="", score=5.0):
        """
        Add a new store to the database.
        
        Args:
            store_name (str): Name of the store
            prefixes (list): List of specific barcode prefixes (e.g., ['12345', '12346'])
            patterns (list): List of general patterns (e.g., ['123'])
            description (str): Description of the store
            score (float): Quality/confidence score (1.0-10.0, where 10 is highest confidence)
        """
        if prefixes is None:
            prefixes = []
        if patterns is None:
            patterns = []
        
        # Validate score
        score = max(1.0, min(10.0, float(score)))
        
        self.store_patterns[store_name] = {
            'prefixes': prefixes,
            'patterns': patterns,
            'description': description,
            'score': score,
            'quality_rating': self._get_quality_rating(score),
            'bcorp_certified': score >= 7.0  # Auto-certified if score is high
        }
        
        print(f"✅ Added store: {store_name}")
        print(f"   Prefixes: {prefixes}")
        print(f"   Patterns: {patterns}")
        print(f"   Description: {description}")
        print(f"   Score: {score}/10.0 ({self._get_quality_rating(score)})")
        print(f"   B-Corp Certified: {'Yes' if score >= 7.0 else 'No'}")
    
    def add_prefix_to_store(self, store_name, prefix):
        """Add a new prefix to an existing store."""
        if store_name not in self.store_patterns:
            print(f"❌ Store '{store_name}' not found!")
            return False
        
        if prefix not in self.store_patterns[store_name]['prefixes']:
            self.store_patterns[store_name]['prefixes'].append(prefix)
            print(f"✅ Added prefix '{prefix}' to {store_name}")
            return True
        else:
            print(f"⚠️  Prefix '{prefix}' already exists for {store_name}")
            return False
    
    def add_pattern_to_store(self, store_name, pattern):
        """Add a new pattern to an existing store."""
        if store_name not in self.store_patterns:
            print(f"❌ Store '{store_name}' not found!")
            return False
        
        if pattern not in self.store_patterns[store_name]['patterns']:
            self.store_patterns[store_name]['patterns'].append(pattern)
            print(f"✅ Added pattern '{pattern}' to {store_name}")
            return True
        else:
            print(f"⚠️  Pattern '{pattern}' already exists for {store_name}")
            return False
    
    def remove_store(self, store_name):
        """Remove a store from the database."""
        if store_name in self.store_patterns:
            del self.store_patterns[store_name]
            print(f"✅ Removed store: {store_name}")
            return True
        else:
            print(f"❌ Store '{store_name}' not found!")
            return False
    
    def list_stores(self):
        """List all stores in the database."""
        print("\n📋 Current Store Database:")
        print("=" * 80)
        
        # Sort stores by score (highest first)
        sorted_stores = sorted(
            self.store_patterns.items(), 
            key=lambda x: x[1].get('score', 0), 
            reverse=True
        )
        
        for store_name, store_info in sorted_stores:
            score = store_info.get('score', 0)
            quality_rating = store_info.get('quality_rating', 'Unknown')
            bcorp_certified = store_info.get('bcorp_certified', False)
            
            # Color coding for scores
            if score >= 8.0:
                emoji = "🟢"
            elif score >= 6.0:
                emoji = "🟡"
            elif score >= 4.0:
                emoji = "🟠"
            else:
                emoji = "🔴"
                
            bcorp_emoji = "🏆" if bcorp_certified else "⚠️"
            
            print(f"\n{emoji} 🏪 {store_name} {bcorp_emoji}")
            print(f"   📝 Description: {store_info['description']}")
            print(f"   🔢 Prefixes: {store_info.get('prefixes', [])}")
            print(f"   🎯 Patterns: {store_info.get('patterns', [])}")
            print(f"   ⭐ Score: {score}/10.0 ({quality_rating})")
            print(f"   🏆 B-Corp Certified: {'Yes' if bcorp_certified else 'No'}")
        
        # Summary statistics
        print(f"\n📊 Database Summary:")
        total_stores = len(self.store_patterns)
        bcorp_stores = sum(1 for s in self.store_patterns.values() if s.get('bcorp_certified', False))
        avg_score = sum(s.get('score', 0) for s in self.store_patterns.values()) / total_stores if total_stores > 0 else 0
        
        print(f"   Total Stores: {total_stores}")
        print(f"   B-Corp Certified: {bcorp_stores} ({bcorp_stores/total_stores*100:.1f}%)")
        print(f"   Average Score: {avg_score:.1f}/10.0")
    
    def test_barcode(self, barcode_data):
        """Test a barcode against the current database."""
        # Create a temporary identifier with current database
        from barcode_scanner import ClothingStoreIdentifier
        identifier = ClothingStoreIdentifier()
        identifier.store_patterns = self.store_patterns
        
        result = identifier.identify_store(barcode_data)
        
        print(f"\n🔍 Testing barcode: {barcode_data}")
        if result:
            store_info = self.store_patterns.get(result['store'], {})
            score = store_info.get('score', 0)
            quality_rating = store_info.get('quality_rating', 'Unknown')
            bcorp_certified = store_info.get('bcorp_certified', False)
            
            # Overall confidence based on match type and store score
            if result['match_type'] == 'prefix' and score >= 7.0:
                confidence = "Very High"
                confidence_emoji = "🟢"
            elif result['match_type'] == 'prefix' and score >= 5.0:
                confidence = "High"
                confidence_emoji = "🟡"
            elif result['match_type'] == 'pattern' and score >= 6.0:
                confidence = "Medium"
                confidence_emoji = "🟠"
            else:
                confidence = "Low"
                confidence_emoji = "🔴"
            
            print(f"   ✅ Match found!")
            print(f"   🏪 Store: {result['store']}")
            print(f"   🎯 Matched: {result['matched_pattern']} ({result['match_type']})")
            print(f"   📝 Description: {result['description']}")
            print(f"   ⭐ Store Score: {score}/10.0 ({quality_rating})")
            print(f"   🏆 B-Corp Certified: {'Yes' if bcorp_certified else 'No'}")
            print(f"   {confidence_emoji} Overall Confidence: {confidence}")
        else:
            print(f"   ❌ No match found")
            print(f"   💡 Consider adding this barcode to the database")
    
    def interactive_add_store(self):
        """Interactive mode to add a new store."""
        print("\n➕ Adding New Store")
        print("-" * 30)
        
        store_name = input("Store name: ")
        description = input("Store description: ")
        
        # Score input with validation
        while True:
            try:
                score_input = input("Quality score (1.0-10.0, higher = more reliable): ") or "5.0"
                score = float(score_input)
                if 1.0 <= score <= 10.0:
                    break
                else:
                    print("❌ Score must be between 1.0 and 10.0")
            except ValueError:
                print("❌ Please enter a valid number")
        
        print(f"   Score: {score}/10.0 ({self._get_quality_rating(score)})")
        print(f"   Will be B-Corp Certified: {'Yes' if score >= 7.0 else 'No'}")
        
        prefixes = []
        patterns = []
        
        print("\nAdd specific prefixes (exact barcode starts, e.g., '12345'):")
        print("Enter prefixes one by one, press Enter with empty input to finish:")
        while True:
            prefix = input("  Prefix: ").strip()
            if not prefix:
                break
            prefixes.append(prefix)
        
        print("\nAdd general patterns (broader matches, e.g., '123'):")
        print("Enter patterns one by one, press Enter with empty input to finish:")
        while True:
            pattern = input("  Pattern: ").strip()
            if not pattern:
                break
            patterns.append(pattern)
        
    def update_store_score(self, store_name, new_score):
        """Update the score for an existing store."""
        if store_name not in self.store_patterns:
            print(f"❌ Store '{store_name}' not found!")
            return False
        
        # Validate score
        new_score = max(1.0, min(10.0, float(new_score)))
        
        old_score = self.store_patterns[store_name].get('score', 0)
        self.store_patterns[store_name]['score'] = new_score
        self.store_patterns[store_name]['quality_rating'] = self._get_quality_rating(new_score)
        self.store_patterns[store_name]['bcorp_certified'] = new_score >= 7.0
        
        print(f"✅ Updated {store_name} score: {old_score}/10.0 → {new_score}/10.0")
        print(f"   Quality: {self._get_quality_rating(new_score)}")
        print(f"   B-Corp Certified: {'Yes' if new_score >= 7.0 else 'No'}")
        return True
    
    def get_stores_by_quality(self, min_score=7.0):
        """Get stores above a minimum quality score."""
        high_quality_stores = {
            name: info for name, info in self.store_patterns.items() 
            if info.get('score', 0) >= min_score
        }
        
        print(f"\n🏆 B-Corp Certified Stores (score >= {min_score}/10.0):")
        print("-" * 50)
        
        if not high_quality_stores:
            print("   No stores meet this criteria")
            return {}
        
        for store_name, store_info in high_quality_stores.items():
            score = store_info.get('score', 0)
            quality = store_info.get('quality_rating', 'Unknown')
            bcorp_status = "🏆" if store_info.get('bcorp_certified', False) else "⚠️"
            print(f"   {bcorp_status} {store_name}: {score}/10.0 ({quality})")
        
        return high_quality_stores


def main():
    """Main interactive interface."""
    manager = StoreDatabaseManager()
    
    while True:
        print("\n" + "=" * 50)
        print("🏪 STORE DATABASE MANAGER")
        print("=" * 50)
        print("1. List all stores")
        print("2. Add new store")
        print("3. Add prefix to existing store")
        print("4. Add pattern to existing store")
        print("5. Remove store")
        print("6. Test barcode")
        print("7. Update store score")
        print("8. Show B-Corp certified stores")
        print("9. Save database")
        print("10. Quit")
        print("-" * 50)
        
        choice = input("Select option (1-10): ").strip()
        
        if choice == '1':
            manager.list_stores()
        
        elif choice == '2':
            manager.interactive_add_store()
        
        elif choice == '3':
            store_name = input("Store name: ")
            prefix = input("New prefix: ")
            manager.add_prefix_to_store(store_name, prefix)
        
        elif choice == '4':
            store_name = input("Store name: ")
            pattern = input("New pattern: ")
            manager.add_pattern_to_store(store_name, pattern)
        
        elif choice == '5':
            store_name = input("Store name to remove: ")
            manager.remove_store(store_name)
        
        elif choice == '6':
            barcode = input("Barcode to test: ")
            manager.test_barcode(barcode)
        
        elif choice == '7':
            store_name = input("Store name: ")
            try:
                score = float(input("New score (1.0-10.0): "))
                manager.update_store_score(store_name, score)
            except ValueError:
                print("❌ Invalid score format")
        
        elif choice == '8':
            try:
                min_score = float(input("Minimum score (default 7.0): ") or "7.0")
                manager.get_stores_by_quality(min_score)
            except ValueError:
                print("❌ Invalid score format")
        
        elif choice == '9':
            manager.save_database()
        
        elif choice == '10':
            manager.save_database()
            print("👋 Goodbye!")
            break
        
        else:
            print("❌ Invalid option. Please try again.")


if __name__ == "__main__":
    main()