import cv2
import numpy as np
from ultralytics import YOLO

def main():
    model = YOLO('yolov8n.pt') 
    video_source = "traffic.mp4"
    cap = cv2.VideoCapture(video_source)
    
    if not cap.isOpened():
        print("Error: Video read panna mudiyala bro!")
        return

    line_y_position = 450 
    vehicle_count = 0
    
    # SYSTEM TIMER SETTINGS (In seconds)
    default_signal_timer = 30  # Normal state timer
    current_signal_timer = default_signal_timer
    signal_color = (0, 0, 255) # Start-la RED Light (BGR format: Red=(0,0,255))
    signal_status = "RED LIGHT"
    
    # FPS setup variable to track actual seconds
    frame_counter = 0

    print("Fully Automated Traffic Controller Engine Active...")

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break
            
        frame = cv2.resize(frame, (1024, 768))
        results = model(frame)
        
        frame_counter += 1
        emergency_detected = False
        current_frame_vehicles = 0
        
        # 1. Processing Detected Objects
        for box in results[0].boxes:
            x1, y1, x2, y2 = map(int, box.xyxy[0])
            confidence = float(box.conf[0])
            class_id = int(box.cls[0])
            
            if confidence > 0.4:
                # Vehicle Filter
                if class_id in [2, 3, 5, 7]:
                    current_frame_vehicles += 1
                    cx = int((x1 + x2) / 2)
                    cy = int((y1 + y2) / 2)
                    
                    cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
                    cv2.circle(frame, (cx, cy), 5, (0, 0, 255), -1)
                    
                    if abs(cy - line_y_position) < 6:
                        vehicle_count += 1

                # Ambulance Simulation (Bus/Truck target match)
                elif class_id in [2,5, 7]:
                    emergency_detected = True
                    cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 0, 255), 4)
                    cv2.putText(frame, "🚨 AMBULANCE 🚨", (x1, y1 - 10), 
                                cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 0, 255), 3)

        # 2. DYNAMIC TIMING LOGIC AUTOMATION (Math Calculations)
        # Machine logic: Assume video running speed around 30 frames equals 1 second
        if frame_counter % 20 == 0: 
            if current_signal_timer > 0:
                current_signal_timer -= 1  # Countdown standard reductions

        # CONDITION A: EMERGENCY OVERRIDE
        if emergency_detected:
            current_signal_timer = 0  # Instant-ah timing-ah zero-vaku reduce panrom!
            signal_color = (0, 255, 0) # Instant GREEN LIGHT
            signal_status = "AMBULANCE OVERRIDE -> EMERGENCY GREEN!"
            
        # CONDITION B: NORMAL COUNTDOWN RUNNING
        else:
            if current_signal_timer > 0:
                # DENSITY BASED TIMING EXTENSION
                # Road-la heavy koottam iruntha timer value adhighama mathuthu
                if current_frame_vehicles > 10:
                    current_signal_timer = max(current_signal_timer, 45) # Extension up to 45s
                    signal_status = "HEAVY TRAFFIC (Timer Extended)"
                else:
                    signal_status = "NORMAL TRAFFIC (Countdown Active)"
                
                signal_color = (0, 0, 255) # Standard RED State
            else:
                # Timer 0 aana automatic-ah standard GREEN LIGHT signal maathiduvom
                signal_color = (0, 255, 0) 
                signal_status = "NORMAL GREEN ROUTINE"

        # 3. VISUAL DASHBOARD DESIGN DISPLAY
        # Top Header Bar Panel
        cv2.rectangle(frame, (0, 0), (1024, 110), (30, 30, 30), -1)
        
        # Drawing the Signal Visual Light Bulb (Vatta Vilakku)
        cv2.circle(frame, (60, 55), 35, signal_color, -1)
        
        # Text Indicators details layout
        cv2.putText(frame, f"SIGNAL TIMER: {current_signal_timer}s", (130, 45), 
                    cv2.FONT_HERSHEY_SIMPLEX, 1.1, (255, 255, 255), 3)
        cv2.putText(frame, f"LOGIC STATE: {signal_status}", (130, 90), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (200, 200, 200), 2)
        
        # Side statistical table layer data
        cv2.putText(frame, f"Live Cars: {current_frame_vehicles}", (750, 45), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 255), 2)
        cv2.putText(frame, f"Total Crossed: {vehicle_count}", (750, 90), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.9, (255, 100, 100), 2)

        # Target Reference Limit Line
        cv2.line(frame, (0, line_y_position), (1024, line_y_position), (255, 0, 0), 3)
        
        cv2.imshow("AI Real-Time Smart Signal Timing System Engine", frame)
        
        # Timer Reset System: Normal simulation loop routine format handle panra safety system
        if current_signal_timer == 0 and not emergency_detected and frame_counter % 150 == 0:
            current_signal_timer = default_signal_timer # Reset back to 30s
            
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
            
    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()