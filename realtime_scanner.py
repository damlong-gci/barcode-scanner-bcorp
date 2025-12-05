#!/usr/bin/env python3
"""
Real-time Camera Barcode Scanner
Automatically detects and identifies barcodes from camera feed
"""

import cv2
import numpy as np
from pyzbar import pyzbar
from PIL import Image
from barcode_scanner import ClothingStoreIdentifier
import time


class RealTimeBarcodeScanner:
    """Real-time barcode scanner with automatic detection and pop-up displays."""
    
    def __init__(self):
        self.identifier = ClothingStoreIdentifier()
        self.last_scan_time = 0
        self.scan_cooldown = 2.0  # Minimum seconds between scans
        self.last_barcode = None
        self.popup_data = None
        self.popup_start_time = 0
        self.popup_duration = 5.0  # Popup display duration in seconds
    
    def draw_popup_overlay(self, frame, store_info, barcode_data):
        """Draw a popup overlay with store information and score."""
        height, width = frame.shape[:2]
        
        # Create semi-transparent overlay
        overlay = frame.copy()
        
        # Popup dimensions and position
        popup_width = min(600, width - 40)
        popup_height = min(300, height - 40)
        popup_x = (width - popup_width) // 2
        popup_y = (height - popup_height) // 2
        
        # Score-based colors
        score = store_info.get('score', 0)
        if score >= 8.0:
            bg_color = (0, 200, 0)  # Green
            border_color = (0, 255, 0)
        elif score >= 6.0:
            bg_color = (0, 165, 255)  # Orange
            border_color = (0, 200, 255)
        elif score >= 4.0:
            bg_color = (0, 140, 255)  # Dark orange
            border_color = (0, 165, 255)
        else:
            bg_color = (0, 0, 200)  # Red
            border_color = (0, 0, 255)
        
        # Draw popup background with rounded corners effect
        cv2.rectangle(overlay, (popup_x, popup_y), 
                     (popup_x + popup_width, popup_y + popup_height), bg_color, -1)
        cv2.rectangle(overlay, (popup_x, popup_y), 
                     (popup_x + popup_width, popup_y + popup_height), border_color, 4)
        
        # Blend overlay with original frame
        alpha = 0.85
        cv2.addWeighted(overlay, alpha, frame, 1 - alpha, 0, frame)
        
        # Text properties
        font = cv2.FONT_HERSHEY_SIMPLEX
        text_color = (255, 255, 255)  # White text
        
        # Store name (large text)
        store_name = store_info['store']
        name_scale = 1.2
        name_thickness = 3
        name_size = cv2.getTextSize(store_name, font, name_scale, name_thickness)[0]
        name_x = popup_x + (popup_width - name_size[0]) // 2
        name_y = popup_y + 60
        cv2.putText(frame, store_name, (name_x, name_y), font, name_scale, text_color, name_thickness)
        
        # Score display with stars
        score = store_info.get('score', 0)
        quality = store_info.get('quality_rating', 'Unknown')
        bcorp_certified = store_info.get('bcorp_certified', False)
        
        score_text = f"Score: {score}/10.0 ({quality})"
        score_scale = 0.8
        score_thickness = 2
        score_size = cv2.getTextSize(score_text, font, score_scale, score_thickness)[0]
        score_x = popup_x + (popup_width - score_size[0]) // 2
        score_y = popup_y + 110
        cv2.putText(frame, score_text, (score_x, score_y), font, score_scale, text_color, score_thickness)
        
        # B-Corp certification status
        verify_text = "✓ B-CORP CERTIFIED" if bcorp_certified else "⚠ NOT B-CORP CERTIFIED"
        verify_color = (0, 255, 0) if bcorp_certified else (0, 165, 255)
        verify_scale = 0.6
        verify_thickness = 2
        verify_size = cv2.getTextSize(verify_text, font, verify_scale, verify_thickness)[0]
        verify_x = popup_x + (popup_width - verify_size[0]) // 2
        verify_y = popup_y + 140
        cv2.putText(frame, verify_text, (verify_x, verify_y), font, verify_scale, verify_color, verify_thickness)
        
        # Description
        description = store_info['description']
        if len(description) > 50:
            description = description[:47] + "..."
        desc_scale = 0.6
        desc_thickness = 1
        desc_size = cv2.getTextSize(description, font, desc_scale, desc_thickness)[0]
        desc_x = popup_x + (popup_width - desc_size[0]) // 2
        desc_y = popup_y + 170
        cv2.putText(frame, description, (desc_x, desc_y), font, desc_scale, text_color, desc_thickness)
        
        # Barcode info
        barcode_text = f"Barcode: {barcode_data[:20]}..."
        barcode_scale = 0.5
        barcode_thickness = 1
        barcode_size = cv2.getTextSize(barcode_text, font, barcode_scale, barcode_thickness)[0]
        barcode_x = popup_x + (popup_width - barcode_size[0]) // 2
        barcode_y = popup_y + 200
        cv2.putText(frame, barcode_text, (barcode_x, barcode_y), font, barcode_scale, text_color, barcode_thickness)
        
        # Match type and pattern
        match_text = f"Match: {store_info['matched_pattern']} ({store_info['match_type']})"
        match_scale = 0.5
        match_thickness = 1
        match_size = cv2.getTextSize(match_text, font, match_scale, match_thickness)[0]
        match_x = popup_x + (popup_width - match_size[0]) // 2
        match_y = popup_y + 225
        cv2.putText(frame, match_text, (match_x, match_y), font, match_scale, text_color, match_thickness)
        
        # Progress bar for popup timer
        progress_width = popup_width - 40
        progress_height = 8
        progress_x = popup_x + 20
        progress_y = popup_y + popup_height - 30
        
        # Background bar
        cv2.rectangle(frame, (progress_x, progress_y), 
                     (progress_x + progress_width, progress_y + progress_height), (100, 100, 100), -1)
        
        # Progress fill
        elapsed = time.time() - self.popup_start_time
        progress = min(1.0, elapsed / self.popup_duration)
        fill_width = int(progress_width * progress)
        cv2.rectangle(frame, (progress_x, progress_y), 
                     (progress_x + fill_width, progress_y + progress_height), (255, 255, 255), -1)
        
        return frame
    def scan_camera_realtime(self):
        """
        Scan barcodes from camera feed with automatic detection and pop-up overlays.
        """
        # Initialize camera with error handling
        cap = cv2.VideoCapture(0)
        
        if not cap.isOpened():
            print("Error: Could not open camera")
            print("Make sure your camera is connected and not being used by another application")
            return
        
        # Set camera properties for better barcode detection (with error handling)
        try:
            cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
            cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)
            cap.set(cv2.CAP_PROP_FPS, 30)
            cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)  # Reduce buffer to prevent lag
        except Exception as e:
            print(f"Warning: Could not set camera properties: {e}")
        
        # Warm up camera and clear buffer
        print("🔧 Warming up camera...")
        for i in range(10):  # Read and discard first 10 frames
            ret, frame = cap.read()
            if ret:
                break
            time.sleep(0.1)  # Wait a bit for camera to stabilize
        
        if not ret:
            print("Error: Camera failed to initialize properly")
            cap.release()
            return
        
        print("🎥 Real-time Barcode Scanner Started!")
        print("📋 Instructions:")
        print("   • Point camera at barcode")
        print("   • Barcodes are detected automatically")
        print("   • Press 'q' to quit")
        print("   • Press 'c' to clear last result")
        print("   • Press 's' to skip current popup")
        print("-" * 50)
        
        frame_count = 0
        failed_frame_count = 0
        max_failed_frames = 10  # Allow some failed frames before giving up
        
        try:
            while True:
                ret, frame = cap.read()
                frame_count += 1
                
                if not ret:
                    failed_frame_count += 1
                    print(f"Warning: Failed to grab frame {frame_count} (failed: {failed_frame_count}/{max_failed_frames})")
                    
                    if failed_frame_count >= max_failed_frames:
                        print("Error: Too many failed frame captures. Camera may be disconnected.")
                        break
                    
                    # Try to continue with next frame
                    time.sleep(0.1)
                    continue
                
                # Reset failed frame counter on successful read
                failed_frame_count = 0
                
                # Create a copy for drawing
                display_frame = frame.copy()
                current_time = time.time()
                
                # Convert to PIL Image for pyzbar
                pil_image = Image.fromarray(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
                barcodes = pyzbar.decode(pil_image)
                
                # Process detected barcodes
                for barcode in barcodes:
                    # Extract barcode data
                    barcode_data = barcode.data.decode('utf-8')
                    
                    # Draw barcode outline
                    points = barcode.polygon
                    if len(points) == 4:
                        pts = np.array([[point.x, point.y] for point in points], np.int32)
                        cv2.polylines(display_frame, [pts], True, (0, 255, 0), 3)
                    
                    # Draw barcode rectangle
                    x, y, w, h = barcode.rect
                    cv2.rectangle(display_frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
                    
                    # Only process if enough time has passed and it's a new barcode
                    if (current_time - self.last_scan_time > self.scan_cooldown and 
                        barcode_data != self.last_barcode):
                        
                        store_info = self.identifier.identify_store(barcode_data)
                        
                        if store_info:
                            # Set popup data
                            self.popup_data = store_info
                            self.popup_start_time = current_time
                            
                            score = store_info.get('score', 0)
                            quality = store_info.get('quality_rating', 'Unknown')
                            bcorp_certified = store_info.get('bcorp_certified', False)
                            confidence = store_info.get('confidence', 'unknown')
                            
                            # Score emoji
                            if score >= 8.0:
                                score_emoji = "🟢"
                            elif score >= 6.0:
                                score_emoji = "🟡"
                            elif score >= 4.0:
                                score_emoji = "🟠"
                            else:
                                score_emoji = "🔴"
                            
                            bcorp_emoji = "✅" if bcorp_certified else "⚠️"
                            
                            print(f"\n🔍 BARCODE DETECTED:")
                            print(f"   Data: {barcode_data}")
                            print(f"   Type: {barcode.type}")
                            print(f"   🏪 Store: {store_info['store']} {bcorp_emoji}")
                            print(f"   📝 Description: {store_info['description']}")
                            print(f"   🎯 Match: {store_info['matched_pattern']} ({store_info['match_type']})")
                            print(f"   {score_emoji} Score: {score}/10.0 ({quality})")
                            print(f"   📊 Confidence: {confidence.title()}")
                            print("-" * 50)
                        else:
                            print(f"\n🔍 BARCODE DETECTED:")
                            print(f"   Data: {barcode_data}")
                            print(f"   Type: {barcode.type}")
                            print(f"   ❓ Store: Unknown (not in database)")
                            print(f"   💡 Consider adding this barcode pattern")
                            print("-" * 50)
                        
                        self.last_scan_time = current_time
                        self.last_barcode = barcode_data
                    
                    # Draw barcode data on frame (small text)
                    cv2.putText(display_frame, barcode_data[-8:], (x, y - 10), 
                               cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1)
                
                # Draw popup overlay if we have data and it's still active
                if (self.popup_data and 
                    current_time - self.popup_start_time < self.popup_duration):
                    display_frame = self.draw_popup_overlay(display_frame, self.popup_data, self.last_barcode)
                elif self.popup_data and current_time - self.popup_start_time >= self.popup_duration:
                    # Clear popup data when expired
                    self.popup_data = None
                
                # Add status text to frame
                status_text = "Real-time Barcode Scanner - Press 'q' to quit, 'c' to clear, 's' to skip popup"
                cv2.putText(display_frame, status_text, (10, 30), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
                
                if barcodes:
                    cv2.putText(display_frame, f"Detected: {len(barcodes)} barcode(s)", 
                               (10, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
                else:
                    cv2.putText(display_frame, "No barcodes detected", 
                               (10, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 255), 2)
                
                # Display frame
                cv2.imshow('Real-time Barcode Scanner with Pop-ups', display_frame)
                
                key = cv2.waitKey(1) & 0xFF
                
                if key == ord('q'):
                    break
                elif key == ord('c'):
                    self.last_barcode = None
                    self.last_scan_time = 0
                    self.popup_data = None
                    print("\n🗑️  Cleared last scan - ready for new detection")
                    print("-" * 50)
                elif key == ord('s'):
                    self.popup_data = None
                    print("\n⏭️  Skipped current popup")
        
        except KeyboardInterrupt:
            print("\n\n👋 Scanner stopped by user")
        
        finally:
            cap.release()
            cv2.destroyAllWindows()
            print("📹 Camera released. Goodbye!")


def main():
    """Main function to run the real-time barcode scanner."""
    scanner = RealTimeBarcodeScanner()
    scanner.scan_camera_realtime()


if __name__ == "__main__":
    main()