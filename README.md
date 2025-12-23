# 🚦 Khmer Traffic Sign Detection for Raspberry Pi 4

**Ready-to-deploy YOLOv8 traffic sign detection system optimized for Raspberry Pi 4**

![Raspberry Pi](https://img.shields.io/badge/Raspberry%20Pi-4-red?logo=raspberry-pi)
![Python](https://img.shields.io/badge/Python-3.9+-blue?logo=python)
![YOLOv8](https://img.shields.io/badge/YOLOv8-Ultralytics-00FFFF)

---

## 🎯 What This Is

A **complete, plug-and-play** traffic sign detection system for Raspberry Pi 4 that:
- ✅ Detects 15 Khmer traffic signs in real-time
- ✅ Works with USB cameras or Pi Camera modules
- ✅ Optimized for low-power devices
- ✅ Easy 3-step setup process
- ✅ Includes batch processing tools

---

## 📦 What's Included

```
traffic-sign-detection/
├── 📄 README.md              ← You are here
├── 📄 QUICKSTART.txt         ← Quick reference guide
├── 📄 INSTALLATION.txt       ← Detailed setup guide
├── 📄 MODEL_REQUIRED.txt     ← Important: About model file
├── 📄 README_RPI.md          ← Complete documentation
│
├── 🔧 setup_rpi.sh           ← One-command setup script
├── 🐍 detect_rpi.py          ← Main detection script
├── 🐍 simple_test.py         ← Test with single image
├── 🐍 batch_detect.py        ← Process multiple images
├── 🐍 test_system.py         ← Verify installation
│
├── 📋 requirements_rpi.txt   ← Python dependencies
├── 📋 data.yaml              ← Dataset configuration
├── 🔍 gitignore              ← Git ignore rules
└── 🤖 yolov8n.pt             ← Base YOLOv8 model

⚠️  NOT INCLUDED: best.pt (your trained model)
```

---

## 🚀 Quick Start (3 Steps!)

### 1️⃣ Copy to Raspberry Pi
```bash
# Option A: Using USB drive
cp -r traffic-sign-detection ~/

# Option B: Using SCP from computer
scp -r traffic-sign-detection pi@raspberrypi.local:~/
```

### 2️⃣ Add Your Model & Run Setup
```bash
cd traffic-sign-detection

# Copy your trained model
cp /path/to/your/best.pt ./

# Run automated setup (10-15 minutes)
bash setup_rpi.sh
```

### 3️⃣ Start Detecting!
```bash
source venv/bin/activate
python detect_rpi.py
```

**That's it!** Press `q` to quit, `s` to save frames.

---

## 📚 Documentation

| File | Purpose |
|------|---------|
| `QUICKSTART.txt` | Quick reference - commands & tips |
| `INSTALLATION.txt` | Step-by-step installation guide |
| `README_RPI.md` | Complete documentation |
| `MODEL_REQUIRED.txt` | Important info about model file |

**Start here:** `INSTALLATION.txt` for detailed setup instructions.

---

## 🎮 Usage Examples

### Basic Webcam Detection
```bash
python detect_rpi.py
```

### Custom Settings
```bash
# Lower CPU usage
python detect_rpi.py --fps 10 --resolution 320x240

# Higher accuracy
python detect_rpi.py --conf 0.5 --resolution 640x480

# Optimal for RPi 4
python detect_rpi.py --fps 15 --resolution 640x480 --conf 0.3
```

### Image Detection
```bash
# Single image
python simple_test.py image.jpg

# Batch processing
python batch_detect.py input_folder/ output_folder/
```

### Video Detection
```bash
python detect_rpi.py --mode video --source input.mp4 --output result.mp4
```

---

## 🎯 Detected Traffic Signs (15 Classes)

| ID | Sign Name | ID | Sign Name |
|----|-----------|----|-----------| 
| 0 | Cross Road | 8 | No U Turn |
| 1 | Keep Right | 9 | Pedestrian Crossing |
| 2 | Left Road | 10 | Road Junction Left |
| 3 | Max Speed 40 | 11 | Road Junction Right |
| 4 | No Entry | 12 | Slow Down |
| 5 | No Parking | 13 | Stop |
| 6 | No Turn Left | 14 | Traffic Lights |
| 7 | No Turn Right | | |

---

## ⚙️ System Requirements

### Minimum
- Raspberry Pi 4 (2GB RAM)
- Raspberry Pi OS (32-bit or 64-bit)
- USB camera or Pi Camera Module
- 8GB microSD card
- Internet connection (for setup)

### Recommended
- Raspberry Pi 4 (4GB or 8GB RAM)
- Raspberry Pi OS 64-bit
- Heatsinks or cooling fan
- 16GB+ microSD card (Class 10)
- Powered USB hub (for USB cameras)

---

## 📊 Expected Performance

| Resolution | FPS | CPU Usage | RAM Usage | Best For |
|------------|-----|-----------|-----------|----------|
| 320x240 | 15-20 | ~60% | ~400MB | Battery powered |
| 640x480 | 10-15 | ~80% | ~500MB | Balanced (recommended) |
| 1280x720 | 5-8 | ~95% | ~600MB | Maximum quality |

*Tested on Raspberry Pi 4 (4GB) with proper cooling*

---

## 🔧 Troubleshooting

### Camera Not Working
```bash
# Check if detected
ls /dev/video*

# Enable Pi Camera
sudo raspi-config
# → Interface Options → Camera → Enable

# Test
libcamera-hello
```

### Slow Performance
```bash
# Use lower resolution & FPS
python detect_rpi.py --fps 10 --resolution 320x240 --conf 0.4
```

### Import Errors
```bash
# Always activate virtual environment first
source venv/bin/activate

# Reinstall if needed
pip install -r requirements_rpi.txt
```

### Model Not Found
```bash
# Check if best.pt exists
ls -lh best.pt

# If not, copy your trained model here
```

**More help:** See `INSTALLATION.txt` troubleshooting section

---

## 🛠️ Advanced Features

### Run on Boot
See `README_RPI.md` for systemd service setup

### Remote Viewing
```bash
ssh -X pi@raspberrypi.local
cd traffic-sign-detection
source venv/bin/activate
python detect_rpi.py
```

### Custom Model Path
```bash
python detect_rpi.py --model path/to/your/model.pt
```

### Save All Detections
Modify `detect_rpi.py` to auto-save frames with detections

---

## 📝 Files Explained

### Core Scripts
- **detect_rpi.py** - Main detection with webcam/video/image modes
- **simple_test.py** - Quick test with single image
- **batch_detect.py** - Process multiple images at once
- **test_system.py** - Verify installation

### Setup Files
- **setup_rpi.sh** - Automated installation script
- **requirements_rpi.txt** - Python package list
- **data.yaml** - Model configuration

### Documentation
- **README.md** - This file
- **README_RPI.md** - Complete docs
- **QUICKSTART.txt** - Quick reference
- **INSTALLATION.txt** - Setup guide

### Models
- **yolov8n.pt** - Base YOLOv8 nano model (included)
- **best.pt** - Your trained model (NOT included - you must add)

---

## ⚠️ Important Notes

1. **Model File Required**: You MUST copy your trained `best.pt` file. The detection won't work without it. See `MODEL_REQUIRED.txt`.

2. **Virtual Environment**: Always activate before running:
   ```bash
   source venv/bin/activate
   ```

3. **Camera Permissions**: Ensure camera is enabled and accessible

4. **First Run**: Initial model loading may take 10-20 seconds

5. **Cooling**: Use heatsinks/fan for extended use

---

## 🔄 Updating

```bash
cd traffic-sign-detection
source venv/bin/activate
pip install --upgrade ultralytics
```

---

## 🤝 Support & Contributing

**Issues?**
1. Check `INSTALLATION.txt` troubleshooting section
2. Run `python test_system.py` to diagnose
3. Verify all files are present
4. Ensure `best.pt` model exists

**Contributing:**
- Fork the repository
- Make improvements
- Submit pull request

---

## 📄 License

Open source - free to use and modify

---

## 🎓 Credits

- **YOLOv8**: [Ultralytics](https://github.com/ultralytics/ultralytics)
- **Dataset**: Custom Khmer Traffic Sign Dataset
- **Optimization**: Configured for Raspberry Pi 4

---

## 📞 Quick Links

- 📖 [Full Documentation](README_RPI.md)
- 🚀 [Quick Start](QUICKSTART.txt)
- 🔧 [Installation Guide](INSTALLATION.txt)
- ⚠️ [Model Info](MODEL_REQUIRED.txt)

---

## ✅ Checklist Before Running

- [ ] Copied all files to Raspberry Pi
- [ ] Added `best.pt` trained model
- [ ] Ran `setup_rpi.sh` successfully
- [ ] Camera is connected and working
- [ ] Ran `test_system.py` - all checks passed
- [ ] Activated virtual environment

**Ready?** Run `python detect_rpi.py` and start detecting! 🎉

---

<div align="center">

**Made with ❤️ for Raspberry Pi 4**

*Optimized • Easy to Use • Production Ready*

</div>
