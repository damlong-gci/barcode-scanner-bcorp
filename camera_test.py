#!/usr/bin/env python3
"""
Camera troubleshooting script for the barcode scanner
"""

import cv2
import sys

def test_camera():
    """Test camera functionality and provide diagnostics."""
    print("🔍 Camera Troubleshooting")
    print("=" * 40)
    
    # Try different camera indices
    for camera_id in range(5):  # Check first 5 camera indices
        print(f"\nTesting Camera {camera_id}...")
        
        cap = cv2.VideoCapture(camera_id)
        
        if cap.isOpened():
            # Get camera properties
            width = cap.get(cv2.CAP_PROP_FRAME_WIDTH)
            height = cap.get(cv2.CAP_PROP_FRAME_HEIGHT)
            fps = cap.get(cv2.CAP_PROP_FPS)
            
            print(f"✅ Camera {camera_id} detected!")
            print(f"   Resolution: {width}x{height}")
            print(f"   FPS: {fps}")
            
            # Try to capture a frame
            ret, frame = cap.read()
            if ret and frame is not None:
                print(f"   ✅ Frame capture successful!")
                print(f"   Frame shape: {frame.shape}")
                
                # Test for a few seconds
                print(f"   Testing for 3 seconds...")
                for i in range(30):  # ~1 second at 30fps
                    ret, frame = cap.read()
                    if not ret:
                        print(f"   ❌ Frame capture failed at frame {i}")
                        break
                else:
                    print(f"   ✅ Stable frame capture confirmed!")
                    cap.release()
                    return camera_id
            else:
                print(f"   ❌ Cannot capture frames")
            
            cap.release()
        else:
            print(f"   ❌ Camera {camera_id} not available")
    
    print(f"\n❌ No working cameras found!")
    print(f"\n💡 Troubleshooting tips:")
    print(f"   • Check camera permissions in System Preferences")
    print(f"   • Close other apps using the camera (Zoom, Skype, etc.)")
    print(f"   • Try connecting an external USB camera")
    print(f"   • On macOS, grant camera permission to Terminal/Python")
    
    return None

def main():
    camera_id = test_camera()
    
    if camera_id is not None:
        print(f"\n🎉 Success! Use camera {camera_id}")
        print(f"\nTo fix the scanner, edit realtime_scanner.py:")
        print(f"Change: cap = cv2.VideoCapture(0)")
        print(f"To:     cap = cv2.VideoCapture({camera_id})")
    else:
        print(f"\n🔧 Alternative: Test with sample images")
        print(f"Run: ./run_scanner.sh")

if __name__ == "__main__":
    main()