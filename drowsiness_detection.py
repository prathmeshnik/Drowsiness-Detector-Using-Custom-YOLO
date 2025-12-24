import cv2
import time
from ultralytics import YOLO
from plyer import notification
import winsound
import numpy as np
from collections import deque

class DrowsinessDetector:
    def __init__(self, model_path='open-close-eye.pt', confidence_threshold=0.5):
        self.model = YOLO(model_path)
        self.confidence_threshold = confidence_threshold
        self.eye_closure_history = deque(maxlen=15)  # Increased window
        self.last_notification_time = 0
        self.notification_cooldown = 10  # Increased cooldown
        self.drowsiness_threshold = 0.6  # 60% of frames must show closed eyes
        self.consecutive_closed_threshold = 8  # Consecutive frames for immediate alert
        self.alert_active = False  # Track if we're in alert state
        
    def detect_eyes(self, frame):
        results = self.model(frame, conf=self.confidence_threshold, iou=0.4)
        return results
    
    def check_eye_closure(self, results):
        """
        Check if eyes are closed based on detection results.
        Returns: (eyes_closed, detected) tuple
        """
        detected_open = False
        detected_closed = False
        
        for result in results:
            boxes = result.boxes
            if boxes is not None and len(boxes) > 0:
                for box in boxes:
                    cls_id = int(box.cls[0])
                    class_name = self.model.names[cls_id]
                    confidence = float(box.conf[0])
                    
                    # Require higher confidence for closed eyes to reduce false positives
                    if ('close' in class_name.lower() or 'closed' in class_name.lower()):
                        if confidence > 0.6:  # Higher threshold for closed eyes
                            detected_closed = True
                    elif 'open' in class_name.lower():
                        if confidence > 0.5:
                            detected_open = True
        
        # Priority: If open eyes detected with good confidence, eyes are open
        if detected_open:
            return False, True
        elif detected_closed:
            return True, True
        else:
            # No detection - don't assume closed (was causing false positives)
            return False, False
    
    def check_consecutive_closed_eyes(self):
        """Check for consecutive closed eye frames at the end of history."""
        if len(self.eye_closure_history) < self.consecutive_closed_threshold:
            return 0
        
        consecutive = 0
        for i in range(len(self.eye_closure_history) - 1, -1, -1):
            if self.eye_closure_history[i]:
                consecutive += 1
            else:
                break
        return consecutive
    
    def trigger_alert(self):
        current_time = time.time()
        
        # Only trigger if cooldown has passed
        if current_time - self.last_notification_time > self.notification_cooldown:
            # Send desktop notification
            notification.notify(
                title='⚠️ DROWSINESS ALERT!',
                message='User appears drowsy!',
                app_name='Drowsiness Detection',
                timeout=10
            )
            
            # Play audio alert
            try:
                winsound.PlaySound("SystemHand", winsound.SND_ALIAS)
                for _ in range(3):  # Reduced from 5 to 3 beeps
                    winsound.Beep(1000, 400)
                    time.sleep(0.15)
            except:
                print("!!! DROWSINESS ALERT - WAKE UP !!!")
            
            self.last_notification_time = current_time
            self.alert_active = True
    
    def run_detection(self):
        cap = cv2.VideoCapture(0)
        if not cap.isOpened():
            print("Error: Could not open webcam.")
            return
        
        print("Starting drowsiness detection... Press 'q' to quit.")
        print(f"Detection parameters: Window={self.eye_closure_history.maxlen}, "
              f"Threshold={self.drowsiness_threshold*100}%, "
              f"Consecutive={self.consecutive_closed_threshold}")
        
        frame_count = 0
        
        while True:
            ret, frame = cap.read()
            if not ret:
                print("Failed to grab frame. Exiting.")
                break
            
            frame_count += 1
            
            # Detect eyes in the frame
            results = self.detect_eyes(frame)
            
            # Check if eyes are closed
            eyes_closed, detected = self.check_eye_closure(results)
            
            # Only add to history if we actually detected something
            if detected:
                self.eye_closure_history.append(eyes_closed)
            else:
                # If nothing detected for multiple frames, assume open (safer default)
                self.eye_closure_history.append(False)
            
            # Calculate metrics
            if len(self.eye_closure_history) > 0:
                closed_ratio = sum(self.eye_closure_history) / len(self.eye_closure_history)
                consecutive_closed = self.check_consecutive_closed_eyes()
            else:
                closed_ratio = 0
                consecutive_closed = 0
            
            # Determine drowsiness state
            is_drowsy = (closed_ratio >= self.drowsiness_threshold or 
                        consecutive_closed >= self.consecutive_closed_threshold)
            
            # Reset alert state if eyes have been open for a while
            if closed_ratio < 0.3 and self.alert_active:
                self.alert_active = False
            
            # Trigger alert if drowsy and not in active alert state
            if is_drowsy:
                self.trigger_alert()
                cv2.putText(frame, '⚠️ DROWSINESS DETECTED!', (50, 50),
                           cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 0, 255), 3, cv2.LINE_AA)
                cv2.putText(frame, 'WAKE UP! TAKE A BREAK!', (50, 100),
                           cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2, cv2.LINE_AA)
            else:
                # Show status
                status = 'EYES OPEN - ALERT' if detected and not eyes_closed else \
                        'EYES CLOSING...' if detected and eyes_closed else 'DETECTING...'
                color = (0, 255, 0) if not eyes_closed else (0, 165, 255)
                cv2.putText(frame, status, (50, 50),
                           cv2.FONT_HERSHEY_SIMPLEX, 1, color, 2, cv2.LINE_AA)
            
            # Display metrics
            cv2.putText(frame, f'Closed: {closed_ratio*100:.1f}% | Consecutive: {consecutive_closed}', 
                       (50, 150), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2, cv2.LINE_AA)
            
            # Display the annotated frame
            annotated_frame = results[0].plot()
            cv2.imshow('Drowsiness Detection System', annotated_frame)
            
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
        
        cap.release()
        cv2.destroyAllWindows()
        print("Drowsiness detection stopped.")

def main():
    detector = DrowsinessDetector(
        model_path='models/open-close-eye(m).pt',
        confidence_threshold=0.5
    )
    detector.run_detection()

if __name__ == "__main__":
    main()
