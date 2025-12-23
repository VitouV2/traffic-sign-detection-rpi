#!/usr/bin/env python3
"""
Simple example: Load model and detect on a single image
Perfect for testing if everything works!

Usage:
    python simple_test.py image.jpg
"""

import sys
from ultralytics import YOLO
from pathlib import Path

def main():
    # Check arguments
    if len(sys.argv) < 2:
        print("Usage: python simple_test.py <image_path>")
        print("Example: python simple_test.py test_image.jpg")
        return
    
    image_path = sys.argv[1]
    
    # Check if image exists
    if not Path(image_path).exists():
        print(f"Error: Image not found: {image_path}")
        return
    
    # Check if model exists
    if not Path('best.pt').exists():
        print("Error: Model file 'best.pt' not found!")
        print("Please copy your trained model to this directory.")
        return
    
    print("Loading model...")
    model = YOLO('best.pt')
    
    print(f"Running detection on: {image_path}")
    results = model(image_path, conf=0.25)
    
    # Print results
    print(f"\nFound {len(results[0].boxes)} traffic signs:")
    for box in results[0].boxes:
        class_id = int(box.cls[0])
        confidence = float(box.conf[0])
        class_name = model.names[class_id]
        print(f"  - {class_name}: {confidence:.2%}")
    
    # Save result
    output_path = f"detection_{Path(image_path).stem}.jpg"
    results[0].save(output_path)
    print(f"\nResult saved to: {output_path}")

if __name__ == '__main__':
    main()
