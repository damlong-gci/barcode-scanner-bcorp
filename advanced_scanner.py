#!/usr/bin/env python3
"""
Enhanced Real-time Camera Barcode Scanner with Desktop Notifications
Includes both camera overlay pop-ups and system notifications
"""

import cv2
import numpy as np
from pyzbar import pyzbar
from PIL import Image
from barcode_scanner import ClothingStoreIdentifier
import time
import sys
import os


class AdvancedBarcodeScanner:
    """Advanced barcode scanner with multiple notification methods."""
    
    def __init__(self):
        self.identifier = ClothingStoreIdentifier()
        self.last_scan_time = 0
        self.scan_cooldown = 2.0
        self.last_barcode = None
        self.popup_data = None
        self.popup_start_time = 0
        self.popup_duration = 4.0
        self.notification_enabled = self._check_notification_support()
    
    def _check_notification_support(self):
        """Check if system notifications are supported."""
        try:
            if sys.platform == "darwin":  # macOS
                return True
            elif sys.platform.startswith("linux"):
                # Check for notify-send
                return os.system("which notify-send > /dev/null 2>&1") == 0
            elif sys.platform == "win32":
                try:
                    import win10toast
                    return True
                except ImportError:
                    return False
            return False
        except:
            return False
    
    def send_desktop_notification(self, store_info, barcode_data):
        """Send a desktop notification about the detected store."""
        if not self.notification_enabled:
            return
        
        store_name = store_info['store']
        score = store_info.get('score', 0)
        quality = store_info.get('quality_rating', 'Unknown')
        bcorp_certified = "✅" if store_info.get('bcorp_certified', False) else "⚠️"
        
        title = f"{bcorp_certified} {store_name} Detected!"
        message = f"Score: {score}/10.0 ({quality})\nBarcode: {barcode_data[:15]}..."
        
        try:
            if sys.platform == "darwin":  # macOS
                script = f'''
                display notification "{message}" with title "{title}" sound name "Glass"
                '''
                os.system(f"osascript -e '{script}'")
            
            elif sys.platform.startswith("linux"):
                os.system(f'notify-send "{title}" "{message}" -i information -t 3000')
            
            elif sys.platform == "win32":
                try:
                    from win10toast import ToastNotifier
                    toaster = ToastNotifier()
                    toaster.show_toast(title, message, duration=3)
                except ImportError:
                    pass
        except Exception as e:
            print(f"Notification error: {e}")
    
    def draw_enhanced_popup(self, frame, store_info, barcode_data):
        """Draw an enhanced popup with animations and better styling."""
        height, width = frame.shape[:2]
        current_time = time.time()
        elapsed = current_time - self.popup_start_time
        
        # Animation progress (fade in/out)
        if elapsed < 0.3:  # Fade in
            alpha_progress = elapsed / 0.3
        elif elapsed > self.popup_duration - 0.5:  # Fade out
            alpha_progress = (self.popup_duration - elapsed) / 0.5
        else:  # Fully visible
            alpha_progress = 1.0
        
        alpha_progress = max(0.0, min(1.0, alpha_progress))
        
        # Popup dimensions
        popup_width = min(700, width - 40)
        popup_height = min(350, height - 40)
        popup_x = (width - popup_width) // 2
        popup_y = (height - popup_height) // 2
        
        # Create overlay
        overlay = frame.copy()
        
        # Score-based styling
        score = store_info.get('score', 0)
        bcorp_certified = store_info.get('bcorp_certified', False)
        
        if score >= 8.0:
            primary_color = (0, 200, 0)    # Green
            secondary_color = (0, 255, 0)
            accent_color = (100, 255, 100)
        elif score >= 6.0:
            primary_color = (0, 165, 255)  # Orange
            secondary_color = (0, 200, 255)
            accent_color = (100, 200, 255)
        elif score >= 4.0:
            primary_color = (0, 100, 255)  # Red-orange
            secondary_color = (0, 150, 255)
            accent_color = (100, 150, 255)
        else:
            primary_color = (0, 0, 200)    # Red
            secondary_color = (0, 0, 255)
            accent_color = (100, 100, 255)
        
        # Draw main popup with shadow
        # Shadow
        shadow_offset = 5
        cv2.rectangle(overlay, 
                     (popup_x + shadow_offset, popup_y + shadow_offset), 
                     (popup_x + popup_width + shadow_offset, popup_y + popup_height + shadow_offset), 
                     (30, 30, 30), -1)
        
        # Main background
        cv2.rectangle(overlay, (popup_x, popup_y), 
                     (popup_x + popup_width, popup_y + popup_height), (50, 50, 50), -1)
        
        # Header bar
        header_height = 60
        cv2.rectangle(overlay, (popup_x, popup_y), 
                     (popup_x + popup_width, popup_y + header_height), primary_color, -1)
        
        # Border
        cv2.rectangle(overlay, (popup_x, popup_y), 
                     (popup_x + popup_width, popup_y + popup_height), secondary_color, 3)
        
        # Apply alpha blending
        final_alpha = 0.9 * alpha_progress
        cv2.addWeighted(overlay, final_alpha, frame, 1 - final_alpha, 0, frame)
        
        # Text content (only if sufficiently visible)
        if alpha_progress > 0.3:
            font = cv2.FONT_HERSHEY_SIMPLEX
            text_color = (255, 255, 255)
            
            # Store name in header
            store_name = store_info['store']
            bcorp_text = " ✓" if bcorp_certified else " ⚠"
            header_text = store_name + bcorp_text
            header_scale = 1.0
            header_thickness = 2
            header_size = cv2.getTextSize(header_text, font, header_scale, header_thickness)[0]
            header_x = popup_x + (popup_width - header_size[0]) // 2
            header_y = popup_y + 40
            cv2.putText(frame, header_text, (header_x, header_y), 
                       font, header_scale, text_color, header_thickness)
            
            # Score with visual bar
            score_y = popup_y + 110
            score_text = f"Quality Score: {score}/10.0"
            cv2.putText(frame, score_text, (popup_x + 30, score_y), 
                       font, 0.7, text_color, 2)
            
            # Score bar
            bar_width = popup_width - 60
            bar_height = 20
            bar_x = popup_x + 30
            bar_y = score_y + 10
            
            # Background bar
            cv2.rectangle(frame, (bar_x, bar_y), 
                         (bar_x + bar_width, bar_y + bar_height), (100, 100, 100), -1)
            
            # Score fill
            fill_width = int((score / 10.0) * bar_width)
            cv2.rectangle(frame, (bar_x, bar_y), 
                         (bar_x + fill_width, bar_y + bar_height), accent_color, -1)
            
            # Quality rating
            quality = store_info.get('quality_rating', 'Unknown')
            quality_text = f"Rating: {quality}"
            cv2.putText(frame, quality_text, (popup_x + 30, popup_y + 170), 
                       font, 0.6, text_color, 1)
            
            # Description
            description = store_info['description']
            if len(description) > 60:
                description = description[:57] + "..."
            cv2.putText(frame, description, (popup_x + 30, popup_y + 200), 
                       font, 0.5, text_color, 1)
            
            # Barcode info
            barcode_short = barcode_data[:25] + ("..." if len(barcode_data) > 25 else "")
            barcode_text = f"Barcode: {barcode_short}"
            cv2.putText(frame, barcode_text, (popup_x + 30, popup_y + 230), 
                       font, 0.5, text_color, 1)
            
            # Match info
            match_text = f"Matched: {store_info['matched_pattern']} ({store_info['match_type']})"
            cv2.putText(frame, match_text, (popup_x + 30, popup_y + 260), 
                       font, 0.5, text_color, 1)
            
            # Timer bar at bottom
            timer_width = popup_width - 20
            timer_height = 6
            timer_x = popup_x + 10
            timer_y = popup_y + popup_height - 20
            
            # Background
            cv2.rectangle(frame, (timer_x, timer_y), 
                         (timer_x + timer_width, timer_y + timer_height), (100, 100, 100), -1)
            
            # Progress
            progress = min(1.0, elapsed / self.popup_duration)
            progress_width = int(timer_width * (1 - progress))  # Countdown
            cv2.rectangle(frame, (timer_x, timer_y), 
                         (timer_x + progress_width, timer_y + timer_height), accent_color, -1)
        
        return frame
    
    def scan_camera_with_popups(self):
        """Main scanning function with enhanced pop-ups and notifications."""
        cap = cv2.VideoCapture(0)
        
        if not cap.isOpened():
            print("Error: Could not open camera")
            print("Make sure your camera is connected and not being used by another application")
            return
        
        # Set camera properties with error handling
        try:
            cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
            cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)
            cap.set(cv2.CAP_PROP_FPS, 30)
            cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)
        except Exception as e:
            print(f"Warning: Could not set camera properties: {e}")
        
        # Warm up camera
        print("🔧 Warming up camera...")
        for i in range(10):
            ret, frame = cap.read()
            if ret:
                break
            time.sleep(0.1)
        
        if not ret:
            print("Error: Camera failed to initialize properly")
            cap.release()
            return
        
        print("🎥 Advanced Barcode Scanner Started!")
        print("📋 Features:")
        print("   • Visual pop-up overlays")
        if self.notification_enabled:
            print("   • Desktop notifications")
        print("   • Automatic barcode detection")
        print("\n🎮 Controls:")
        print("   • 'q' - Quit")
        print("   • 'c' - Clear last result")  
        print("   • 's' - Skip current popup")
        print("   • 'n' - Toggle notifications")
        print("-" * 50)
        
        failed_frame_count = 0
        max_failed_frames = 10
        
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
                
                display_frame = frame.copy()
                current_time = time.time()
                
                # Detect barcodes
                pil_image = Image.fromarray(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
                barcodes = pyzbar.decode(pil_image)
                
                # Process barcodes
                for barcode in barcodes:
                    barcode_data = barcode.data.decode('utf-8')
                    
                    # Draw detection outline
                    points = barcode.polygon
                    if len(points) == 4:
                        pts = np.array([[point.x, point.y] for point in points], np.int32)
                        cv2.polylines(display_frame, [pts], True, (0, 255, 0), 3)
                    
                    # Process new barcode
                    if (current_time - self.last_scan_time > self.scan_cooldown and 
                        barcode_data != self.last_barcode):
                        
                        store_info = self.identifier.identify_store(barcode_data)
                        
                        if store_info:
                            # Set popup
                            self.popup_data = store_info
                            self.popup_start_time = current_time
                            
                            # Send notification
                            self.send_desktop_notification(store_info, barcode_data)
                            
                            # Console output
                            score = store_info.get('score', 0)
                            print(f"\n🎯 STORE DETECTED: {store_info['store']}")
                            print(f"   Score: {score}/10.0 ({store_info.get('quality_rating', 'Unknown')})")
                            print(f"   B-Corp Certified: {'Yes' if store_info.get('bcorp_certified') else 'No'}")
                        
                        self.last_scan_time = current_time
                        self.last_barcode = barcode_data
                
                # Draw popup if active
                if (self.popup_data and 
                    current_time - self.popup_start_time < self.popup_duration):
                    display_frame = self.draw_enhanced_popup(display_frame, self.popup_data, self.last_barcode)
                elif self.popup_data and current_time - self.popup_start_time >= self.popup_duration:
                    self.popup_data = None
                
                # Status overlay
                status_text = "Advanced Barcode Scanner - Press 'q' to quit"
                cv2.putText(display_frame, status_text, (10, 30), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
                
                if self.notification_enabled:
                    notif_status = "Notifications: ON"
                    cv2.putText(display_frame, notif_status, (10, 60), 
                               cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1)
                
                cv2.imshow('Advanced Barcode Scanner with Pop-ups', display_frame)
                
                # Handle keys
                key = cv2.waitKey(1) & 0xFF
                if key == ord('q'):
                    break
                elif key == ord('c'):
                    self.last_barcode = None
                    self.last_scan_time = 0
                    self.popup_data = None
                    print("\n🗑️  Cleared scan history")
                elif key == ord('s'):
                    self.popup_data = None
                    print("\n⏭️  Skipped popup")
                elif key == ord('n'):
                    self.notification_enabled = not self.notification_enabled
                    status = "ON" if self.notification_enabled else "OFF"
                    print(f"\n🔔 Notifications: {status}")
        
        except KeyboardInterrupt:
            print("\n👋 Scanner stopped")
        
        finally:
            cap.release()
            cv2.destroyAllWindows()
            print("📹 Camera released. Goodbye!")


def main():
    scanner = AdvancedBarcodeScanner()
    scanner.scan_camera_with_popups()


if __name__ == "__main__":
    main()