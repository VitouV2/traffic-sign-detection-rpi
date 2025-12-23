# 🚦 Traffic Sign Detection for Raspberry Pi 4

## 📋 Overview
This is a **Raspberry Pi 4 optimized** YOLOv8 traffic sign detection system for Khmer traffic signs. The project is designed for easy deployment with minimal setup.

### Features
- ✅ Real-time webcam detection (USB or Pi Camera)
- ✅ Video file processing
- ✅ Image detection
- ✅ Optimized for Raspberry Pi 4 (low CPU usage)
- ✅ 15 Khmer traffic sign classes
- ✅ Easy one-command setup

### Detected Traffic Signs
1. Cross Road
2. Keep Right
3. Left Road
4. Max Speed 40
5. No Entry
6. No Parking
7. No Turn Left
8. No Turn Right
9. No U Turn
10. Pedestrian Crossing
11. Road Junction on The Left
12. Road Junction on The Right
13. Slow Down
14. Stop
15. Traffic Lights

---

## 🚀 Quick Start (3 Steps!)

### Step 1: Copy Files to Raspberry Pi

**Option A: Using USB Drive**
1. Copy the entire project folder to a USB drive
2. Plug USB into Raspberry Pi
3. Copy to home directory:
   ```bash
   cp -r /media/pi/YOUR_USB/traffic-sign-detection ~/
   cd ~/traffic-sign-detection
   ```

**Option B: Using SCP (from your computer)**
```bash
scp -r traffic-sign-detection pi@raspberrypi.local:~/
```

**Option C: Download from GitHub**
```bash
git clone https://github.com/YOUR_USERNAME/traffic-sign-detection-rpi.git
cd traffic-sign-detection-rpi
```

### Step 2: Run Setup Script
```bash
chmod +x setup_rpi.sh
bash setup_rpi.sh
```
⏱️ This takes 10-15 minutes. Grab a coffee! ☕

### Step 3: Run Detection
```bash
source venv/bin/activate
python detect_rpi.py
```

**That's it!** Your camera should now show traffic sign detection! 🎉

---

## 📂 Project Structure
```
traffic-sign-detection/
├── best.pt                    # Your trained model (you need to provide this)
├── detect_rpi.py              # Main detection script
├── data.yaml                  # Dataset configuration
├── requirements_rpi.txt       # Python dependencies
├── setup_rpi.sh              # Automated setup script
├── README_RPI.md             # This file
└── detections/               # Saved detection frames (auto-created)
```

---

## 🎮 Usage Examples

### Basic Webcam Detection
```bash
python detect_rpi.py
```
- Press `q` to quit
- Press `s` to save current frame

### Custom Confidence Threshold
```bash
python detect_rpi.py --conf 0.5
```
Higher confidence = fewer false positives (default: 0.25)

### Lower FPS for Better Performance
```bash
python detect_rpi.py --fps 10
```
Lower FPS = less CPU usage (default: 15)

### Custom Resolution
```bash
python detect_rpi.py --resolution 320x240
```
Lower resolution = faster processing

### Detect on Image
```bash
python detect_rpi.py --mode image --source photo.jpg --output result.jpg
```

### Detect on Video
```bash
python detect_rpi.py --mode video --source input.mp4 --output output.mp4
```

### Use Pi Camera (if enabled)
```bash
python detect_rpi.py --source /dev/video0
```

### Combine Multiple Options
```bash
python detect_rpi.py --conf 0.4 --fps 12 --resolution 640x480
```

---

## ⚙️ Configuration

### Camera Setup

**USB Camera:**
- Plug in and it should work automatically
- Usually detected as camera ID `0`

**Pi Camera:**
1. Enable camera in raspi-config:
   ```bash
   sudo raspi-config
   ```
2. Go to: Interface Options → Camera → Enable
3. Reboot: `sudo reboot`
4. Test: `libcamera-hello`

### Performance Tuning

**For Better FPS (but more CPU usage):**
```bash
python detect_rpi.py --fps 20 --resolution 640x480
```

**For Lower CPU Usage (but lower FPS):**
```bash
python detect_rpi.py --fps 8 --resolution 320x240
```

**Optimal Balance for RPi 4:**
```bash
python detect_rpi.py --fps 15 --resolution 640x480 --conf 0.3
```

---

## 🔧 Troubleshooting

### Camera Not Working
```bash
# Check if camera is detected
ls /dev/video*

# Test USB camera
v4l2-ctl --list-devices

# Test Pi Camera
libcamera-hello

# Check permissions
sudo usermod -a -G video $USER
```

### Low FPS / Lag
- Lower resolution: `--resolution 320x240`
- Lower FPS limit: `--fps 10`
- Increase confidence threshold: `--conf 0.4`
- Close other programs
- Ensure adequate cooling (RPi 4 can throttle when hot)

### Import Errors
```bash
# Reactivate virtual environment
source venv/bin/activate

# Reinstall packages
pip install -r requirements_rpi.txt
```

### Model Not Found
Make sure `best.pt` is in the same directory as `detect_rpi.py`:
```bash
ls -lh best.pt
```

### Out of Memory
```bash
# Increase swap size
sudo dphys-swapfile swapoff
sudo nano /etc/dphys-swapfile
# Change CONF_SWAPSIZE=100 to CONF_SWAPSIZE=2048
sudo dphys-swapfile setup
sudo dphys-swapfile swapon
```

---

## 📊 Expected Performance on RPi 4

| Resolution | FPS Target | CPU Usage | RAM Usage |
|------------|-----------|-----------|-----------|
| 320x240    | 15-20     | ~60%      | ~400MB    |
| 640x480    | 10-15     | ~80%      | ~500MB    |
| 1280x720   | 5-8       | ~95%      | ~600MB    |

*Note: Performance varies based on RPi 4 model (2GB/4GB/8GB) and cooling*

---

## 🔄 Updating the Project

```bash
cd ~/traffic-sign-detection
source venv/bin/activate
git pull  # If using git
pip install --upgrade ultralytics
```

---

## 🛠️ Advanced Usage

### Run on Boot (Autostart)

1. Create service file:
```bash
sudo nano /etc/systemd/system/traffic-detection.service
```

2. Add content:
```ini
[Unit]
Description=Traffic Sign Detection
After=network.target

[Service]
Type=simple
User=pi
WorkingDirectory=/home/pi/traffic-sign-detection
ExecStart=/home/pi/traffic-sign-detection/venv/bin/python detect_rpi.py
Restart=always

[Install]
WantedBy=multi-user.target
```

3. Enable and start:
```bash
sudo systemctl enable traffic-detection.service
sudo systemctl start traffic-detection.service
```

### Remote Viewing via SSH with X11
```bash
# On your computer
ssh -X pi@raspberrypi.local
cd traffic-sign-detection
source venv/bin/activate
python detect_rpi.py
```

### Headless Mode (No Display)
Modify `detect_rpi.py` to remove `cv2.imshow()` calls and just save results.

---

## 📝 Model Information

- **Base Model:** YOLOv8n (Nano - optimized for edge devices)
- **Input Size:** 640x640 (automatically resized)
- **Classes:** 15 Khmer traffic signs
- **Training Dataset:** Custom Khmer Traffic Sign Dataset

**Note:** You must provide your own `best.pt` model file. This should be the trained model from your YOLOv8 training.

---

## 🤝 Support

**Common Issues:**
1. Camera not working → Check connections and enable in raspi-config
2. Slow performance → Lower resolution or FPS
3. Model not found → Ensure best.pt is in the correct directory
4. Import errors → Reactivate virtual environment

**Need Help?**
- Check the troubleshooting section above
- Open an issue on GitHub
- Check Raspberry Pi forums

---

## 📄 License
Open source - feel free to modify and distribute

---

## 🙏 Credits
- YOLOv8: Ultralytics
- Dataset: Custom Khmer Traffic Sign Dataset
- Optimization: Configured for Raspberry Pi 4

---

## 📌 Important Notes

1. **Always activate the virtual environment** before running:
   ```bash
   source venv/bin/activate
   ```

2. **Model file is required:** Copy your `best.pt` file to the project directory

3. **Camera must be enabled:** Use `raspi-config` for Pi Camera

4. **First run may be slow:** Model needs to initialize

5. **Keep RPi cool:** Use heatsinks or fan for better performance

---

**Happy Detecting! 🚦🎯**
