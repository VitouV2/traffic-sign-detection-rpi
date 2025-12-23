#!/usr/bin/env python3
"""
Raspberry Pi 4 Optimized Traffic Sign Detection
Supports: USB Camera, Pi Camera, Video Files, Images
"""

import cv2
import argparse
from ultralytics import YOLO
import time
from pathlib import Path

class TrafficSignDetector:
    def __init__(self, model_path='best.pt', conf_threshold=0.25):
        """Initialize the detector with model and confidence threshold"""
        self.model = YOLO(model_path)
        self.conf_threshold = conf_threshold
        print(f"[INFO] Model loaded: {model_path}")
        print(f"[INFO] Confidence threshold: {conf_threshold}")
    
    def detect_webcam(self, camera_id=0, resolution=(640, 480), fps_limit=15):
        """
        Run detection on webcam/Pi Camera
        Args:
            camera_id: 0 for USB camera, use /dev/video0 for Pi Camera
            resolution: (width, height) tuple
            fps_limit: Limit FPS to reduce CPU usage on RPi
        """
        cap = cv2.VideoCapture(camera_id)
        cap.set(cv2.CAP_PROP_FRAME_WIDTH, resolution[0])
        cap.set(cv2.CAP_PROP_FRAME_HEIGHT, resolution[1])
        
        if not cap.isOpened():
            print("[ERROR] Cannot open camera")
            return
        
        print(f"[INFO] Camera opened at {resolution[0]}x{resolution[1]}")
        print("[INFO] Press 'q' to quit, 's' to save frame")
        
        frame_time = 1.0 / fps_limit
        last_time = time.time()
        frame_count = 0
        
        try:
            while True:
                ret, frame = cap.read()
                if not ret:
                    print("[ERROR] Failed to grab frame")
                    break
                
                # FPS limiting
                current_time = time.time()
                if current_time - last_time < frame_time:
                    time.sleep(frame_time - (current_time - last_time))
                
                # Run detection
                results = self.model(frame, conf=self.conf_threshold, verbose=False)
                
                # Draw results
                annotated_frame = results[0].plot()
                
                # Calculate and display FPS
                fps = 1.0 / (time.time() - last_time)
                last_time = time.time()
                cv2.putText(annotated_frame, f"FPS: {fps:.1f}", (10, 30),
                           cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
                
                # Display detections count
                detections = len(results[0].boxes)
                cv2.putText(annotated_frame, f"Signs: {detections}", (10, 70),
                           cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
                
                cv2.imshow('Traffic Sign Detection', annotated_frame)
                
                key = cv2.waitKey(1) & 0xFF
                if key == ord('q'):
                    break
                elif key == ord('s'):
                    filename = f"detection_{frame_count}.jpg"
                    cv2.imwrite(filename, annotated_frame)
                    print(f"[INFO] Saved: {filename}")
                    frame_count += 1
                    
        finally:
            cap.release()
            cv2.destroyAllWindows()
            print("[INFO] Camera released")
    
    def detect_video(self, video_path, output_path=None):
        """Run detection on video file"""
        cap = cv2.VideoCapture(video_path)
        
        if not cap.isOpened():
            print(f"[ERROR] Cannot open video: {video_path}")
            return
        
        # Get video properties
        fps = int(cap.get(cv2.CAP_PROP_FPS))
        width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        
        print(f"[INFO] Video: {width}x{height} @ {fps}fps, {total_frames} frames")
        
        # Setup video writer if output specified
        writer = None
        if output_path:
            fourcc = cv2.VideoWriter_fourcc(*'mp4v')
            writer = cv2.VideoWriter(output_path, fourcc, fps, (width, height))
            print(f"[INFO] Saving to: {output_path}")
        
        frame_count = 0
        try:
            while True:
                ret, frame = cap.read()
                if not ret:
                    break
                
                # Run detection
                results = self.model(frame, conf=self.conf_threshold, verbose=False)
                annotated_frame = results[0].plot()
                
                # Write frame if output specified
                if writer:
                    writer.write(annotated_frame)
                
                # Display progress
                frame_count += 1
                if frame_count % 30 == 0:
                    print(f"[INFO] Processed {frame_count}/{total_frames} frames")
                
                # Show frame
                cv2.imshow('Video Detection', annotated_frame)
                if cv2.waitKey(1) & 0xFF == ord('q'):
                    break
                    
        finally:
            cap.release()
            if writer:
                writer.release()
            cv2.destroyAllWindows()
            print(f"[INFO] Processed {frame_count} frames")
    
    def detect_image(self, image_path, save_path=None):
        """Run detection on a single image"""
        results = self.model(image_path, conf=self.conf_threshold)
        annotated_img = results[0].plot()
        
        # Save if path specified
        if save_path:
            cv2.imwrite(save_path, annotated_img)
            print(f"[INFO] Saved to: {save_path}")
        
        # Display
        cv2.imshow('Image Detection', annotated_img)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
        
        # Print detections
        print(f"\n[RESULTS] Found {len(results[0].boxes)} traffic signs:")
        for box in results[0].boxes:
            class_id = int(box.cls[0])
            confidence = float(box.conf[0])
            class_name = self.model.names[class_id]
            print(f"  - {class_name}: {confidence:.2%}")

def main():
    parser = argparse.ArgumentParser(description='Traffic Sign Detection for Raspberry Pi')
    parser.add_argument('--model', type=str, default='best.pt',
                       help='Path to model weights (default: best.pt)')
    parser.add_argument('--conf', type=float, default=0.25,
                       help='Confidence threshold (default: 0.25)')
    parser.add_argument('--source', type=str, default='0',
                       help='Source: camera ID, video path, or image path (default: 0)')
    parser.add_argument('--mode', type=str, default='webcam',
                       choices=['webcam', 'video', 'image'],
                       help='Detection mode (default: webcam)')
    parser.add_argument('--output', type=str, default=None,
                       help='Output path for video/image (optional)')
    parser.add_argument('--resolution', type=str, default='640x480',
                       help='Camera resolution WxH (default: 640x480)')
    parser.add_argument('--fps', type=int, default=15,
                       help='FPS limit for webcam (default: 15)')
    
    args = parser.parse_args()
    
    # Initialize detector
    detector = TrafficSignDetector(args.model, args.conf)
    
    # Parse resolution
    width, height = map(int, args.resolution.split('x'))
    
    # Run appropriate detection mode
    if args.mode == 'webcam':
        camera_id = int(args.source) if args.source.isdigit() else args.source
        detector.detect_webcam(camera_id, (width, height), args.fps)
    elif args.mode == 'video':
        detector.detect_video(args.source, args.output)
    elif args.mode == 'image':
        detector.detect_image(args.source, args.output)

if __name__ == '__main__':
    main()
