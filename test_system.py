#!/usr/bin/env python3
"""
Test script to verify Raspberry Pi setup
Run this after setup to check if everything is working
"""

import sys

def check_imports():
    """Check if all required packages can be imported"""
    print("Checking Python packages...")
    errors = []
    
    try:
        import cv2
        print(f"✓ OpenCV: {cv2.__version__}")
    except ImportError as e:
        errors.append(f"✗ OpenCV: {e}")
    
    try:
        import numpy as np
        print(f"✓ NumPy: {np.__version__}")
    except ImportError as e:
        errors.append(f"✗ NumPy: {e}")
    
    try:
        from ultralytics import YOLO
        print(f"✓ Ultralytics YOLO imported successfully")
    except ImportError as e:
        errors.append(f"✗ Ultralytics: {e}")
    
    try:
        from PIL import Image
        print(f"✓ Pillow imported successfully")
    except ImportError as e:
        errors.append(f"✗ Pillow: {e}")
    
    return errors

def check_model():
    """Check if model file exists"""
    import os
    print("\nChecking model file...")
    
    if os.path.exists('best.pt'):
        size = os.path.getsize('best.pt') / (1024 * 1024)
        print(f"✓ Model file found: best.pt ({size:.2f} MB)")
        return True
    else:
        print("✗ Model file not found: best.pt")
        print("  Please copy your trained model to this directory")
        return False

def check_camera():
    """Check if camera is accessible"""
    print("\nChecking camera...")
    try:
        import cv2
        cap = cv2.VideoCapture(0)
        if cap.isOpened():
            ret, frame = cap.read()
            if ret:
                print(f"✓ Camera working: {frame.shape[1]}x{frame.shape[0]}")
                cap.release()
                return True
            else:
                print("✗ Camera opened but can't read frames")
                cap.release()
                return False
        else:
            print("✗ Can't open camera (ID: 0)")
            print("  Tips:")
            print("  - Check camera connection")
            print("  - Enable Pi Camera: sudo raspi-config")
            print("  - Check permissions: ls -l /dev/video*")
            return False
    except Exception as e:
        print(f"✗ Camera check failed: {e}")
        return False

def test_model_loading():
    """Test if model can be loaded"""
    print("\nTesting model loading...")
    
    if not check_model():
        return False
    
    try:
        from ultralytics import YOLO
        model = YOLO('best.pt')
        print("✓ Model loaded successfully")
        print(f"  Model classes: {len(model.names)}")
        return True
    except Exception as e:
        print(f"✗ Failed to load model: {e}")
        return False

def main():
    print("=" * 60)
    print("Traffic Sign Detection - System Check")
    print("=" * 60)
    print()
    
    # Check imports
    errors = check_imports()
    
    # Check model
    model_ok = check_model()
    
    # Check camera
    camera_ok = check_camera()
    
    # Test model loading
    if model_ok:
        model_load_ok = test_model_loading()
    else:
        model_load_ok = False
    
    print("\n" + "=" * 60)
    print("SUMMARY")
    print("=" * 60)
    
    if not errors and model_ok and camera_ok and model_load_ok:
        print("✓ All checks passed! System is ready.")
        print("\nYou can now run:")
        print("  python detect_rpi.py")
        return 0
    else:
        print("✗ Some checks failed. Please fix the issues above.")
        if errors:
            print("\nPackage errors:")
            for error in errors:
                print(f"  {error}")
        if not model_ok:
            print("\n⚠ Model file missing - copy best.pt to this directory")
        if not camera_ok:
            print("\n⚠ Camera not working - check connection and permissions")
        return 1

if __name__ == '__main__':
    sys.exit(main())
