#!/usr/bin/env python3
"""
Enhanced Realtime Scanner with Comprehensive Metadata
Recommended approach for your barcode scanner project
"""

import time
import json
from datetime import datetime
from typing import Dict, List, Optional
from dataclasses import dataclass, asdict
import cv2

@dataclass
class ScanMetadata:
    """Structured metadata for each scan"""
    timestamp: str
    barcode_data: str
    barcode_type: str
    store_name: Optional[str]
    confidence: str
    score: float
    bcorp_certified: bool
    detection_time_ms: float
    frame_width: int
    frame_height: int
    camera_fps: float
    scan_session_id: str

class MetadataEnhancedScanner:
    """Your realtime scanner enhanced with metadata tracking"""
    
    def __init__(self):
        self.scan_metadata: List[ScanMetadata] = []
        self.session_id = datetime.now().strftime("%Y%m%d_%H%M%S")
        self.session_stats = {
            'total_scans': 0,
            'successful_matches': 0,
            'unknown_barcodes': 0,
            'session_start': datetime.now().isoformat(),
        }
    
    def track_scan(self, barcode_data: str, barcode_type: str, store_info: Dict, 
                   detection_time: float, frame_shape: tuple) -> ScanMetadata:
        """Track comprehensive metadata for each scan"""
        
        metadata = ScanMetadata(
            timestamp=datetime.now().isoformat(),
            barcode_data=barcode_data,
            barcode_type=barcode_type,
            store_name=store_info.get('store'),
            confidence=store_info.get('confidence', 'unknown'),
            score=store_info.get('score', 0.0),
            bcorp_certified=store_info.get('bcorp_certified', False),
            detection_time_ms=detection_time * 1000,
            frame_height=frame_shape[0],
            frame_width=frame_shape[1],
            camera_fps=30.0,  # Could get from cap.get(cv2.CAP_PROP_FPS)
            scan_session_id=self.session_id
        )
        
        self.scan_metadata.append(metadata)
        self.update_session_stats(store_info)
        return metadata
    
    def update_session_stats(self, store_info: Dict):
        """Update session statistics"""
        self.session_stats['total_scans'] += 1
        if store_info.get('store'):
            self.session_stats['successful_matches'] += 1
        else:
            self.session_stats['unknown_barcodes'] += 1
    
    def save_metadata(self, filename: str = None):
        """Save metadata to JSON file"""
        if filename is None:
            filename = f"scan_metadata_{self.session_id}.json"
        
        output_data = {
            'session_stats': self.session_stats,
            'scan_history': [asdict(scan) for scan in self.scan_metadata],
            'export_time': datetime.now().isoformat(),
        }
        
        with open(filename, 'w') as f:
            json.dump(output_data, f, indent=2)
        
        print(f"📊 Metadata saved to {filename}")
        return filename
    
    def get_analytics_summary(self) -> Dict:
        """Generate analytics summary from metadata"""
        if not self.scan_metadata:
            return {"message": "No scan data available"}
        
        # Store frequency analysis
        store_counts = {}
        total_detection_time = 0
        bcorp_count = 0
        
        for scan in self.scan_metadata:
            store = scan.store_name or "Unknown"
            store_counts[store] = store_counts.get(store, 0) + 1
            total_detection_time += scan.detection_time_ms
            if scan.bcorp_certified:
                bcorp_count += 1
        
        return {
            'session_summary': self.session_stats,
            'store_frequency': store_counts,
            'average_detection_time_ms': total_detection_time / len(self.scan_metadata),
            'bcorp_certified_scans': bcorp_count,
            'bcorp_percentage': (bcorp_count / len(self.scan_metadata)) * 100,
            'most_scanned_store': max(store_counts.items(), key=lambda x: x[1])[0],
        }

# Integration example for your realtime_scanner.py
def enhanced_barcode_processing_example():
    """Example of how to integrate into your existing scanner"""
    
    metadata_tracker = MetadataEnhancedScanner()
    
    # In your main scanning loop, replace:
    # Current: print(f"🔍 BARCODE DETECTED: {barcode_data}")
    # With:
    
    start_time = time.time()
    # ... your existing barcode identification logic ...
    detection_time = time.time() - start_time
    
    # Track metadata
    scan_metadata = metadata_tracker.track_scan(
        barcode_data="0197591525217",
        barcode_type="EAN13", 
        store_info={'store': 'Nike', 'confidence': 'medium', 'score': 5.32, 'bcorp_certified': False},
        detection_time=detection_time,
        frame_shape=(1080, 1920, 3)
    )
    
    # Print enhanced information with metadata
    print(f"🔍 SCAN #{metadata_tracker.session_stats['total_scans']}")
    print(f"   📊 Detection Time: {scan_metadata.detection_time_ms:.1f}ms")
    print(f"   🏪 Store: {scan_metadata.store_name}")
    print(f"   📈 Session Stats: {metadata_tracker.session_stats['successful_matches']}/{metadata_tracker.session_stats['total_scans']} successful")

if __name__ == "__main__":
    # Demo the metadata system
    enhanced_barcode_processing_example()
    
    tracker = MetadataEnhancedScanner()
    
    # Simulate some scans
    tracker.track_scan("0197591525217", "EAN13", 
                      {'store': 'Nike', 'confidence': 'medium', 'score': 5.32, 'bcorp_certified': False},
                      0.045, (1080, 1920, 3))
    
    tracker.track_scan("1906966123456", "EAN13",
                      {'store': 'Patagonia', 'confidence': 'high', 'score': 7.8, 'bcorp_certified': True},
                      0.032, (1080, 1920, 3))
    
    # Save metadata and show analytics
    tracker.save_metadata("demo_metadata.json")
    analytics = tracker.get_analytics_summary()
    print(f"📊 Analytics: {json.dumps(analytics, indent=2)}")