#!/usr/bin/env python3
"""
Batch Image Processing Script
Process multiple images from a folder

Usage:
    python batch_detect.py input_folder/ output_folder/
"""

import sys
import cv2
from pathlib import Path
from ultralytics import YOLO
import time

def process_folder(input_folder, output_folder, model_path='best.pt', conf=0.25):
    """Process all images in a folder"""
    
    # Check if folders exist
    input_path = Path(input_folder)
    if not input_path.exists():
        print(f"Error: Input folder not found: {input_folder}")
        return
    
    output_path = Path(output_folder)
    output_path.mkdir(exist_ok=True, parents=True)
    
    # Load model
    print("Loading model...")
    model = YOLO(model_path)
    
    # Supported image formats
    image_extensions = ['.jpg', '.jpeg', '.png', '.bmp', '.webp']
    
    # Find all images
    images = []
    for ext in image_extensions:
        images.extend(input_path.glob(f'*{ext}'))
        images.extend(input_path.glob(f'*{ext.upper()}'))
    
    if not images:
        print(f"No images found in {input_folder}")
        return
    
    print(f"Found {len(images)} images")
    print(f"Output folder: {output_folder}")
    print("-" * 50)
    
    # Process each image
    total_detections = 0
    start_time = time.time()
    
    for i, img_path in enumerate(images, 1):
        print(f"[{i}/{len(images)}] Processing {img_path.name}...", end=' ')
        
        # Run detection
        results = model(str(img_path), conf=conf, verbose=False)
        
        # Count detections
        num_detections = len(results[0].boxes)
        total_detections += num_detections
        
        # Save result
        output_file = output_path / f"detected_{img_path.name}"
        results[0].save(str(output_file))
        
        print(f"✓ Found {num_detections} signs")
    
    # Summary
    elapsed_time = time.time() - start_time
    print("-" * 50)
    print(f"Completed!")
    print(f"  Processed: {len(images)} images")
    print(f"  Total detections: {total_detections}")
    print(f"  Time: {elapsed_time:.2f}s")
    print(f"  Average: {elapsed_time/len(images):.2f}s per image")
    print(f"  Results saved to: {output_folder}")

def main():
    if len(sys.argv) < 3:
        print("Usage: python batch_detect.py <input_folder> <output_folder> [confidence]")
        print("Example: python batch_detect.py ./images/ ./results/ 0.3")
        return
    
    input_folder = sys.argv[1]
    output_folder = sys.argv[2]
    conf = float(sys.argv[3]) if len(sys.argv) > 3 else 0.25
    
    print("=" * 50)
    print("Batch Traffic Sign Detection")
    print("=" * 50)
    print(f"Input: {input_folder}")
    print(f"Output: {output_folder}")
    print(f"Confidence: {conf}")
    print("=" * 50)
    
    process_folder(input_folder, output_folder, conf=conf)

if __name__ == '__main__':
    main()
