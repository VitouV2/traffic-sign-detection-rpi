#!/bin/bash
# Raspberry Pi 4 Traffic Sign Detection - Easy Setup Script
# Run this script with: bash setup_rpi.sh

set -e  # Exit on error

echo "================================================"
echo "Traffic Sign Detection - Raspberry Pi Setup"
echo "================================================"
echo ""

# Colors for output
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

# Check if running on Raspberry Pi
echo -e "${YELLOW}[1/8] Checking system...${NC}"
if ! grep -q "Raspberry Pi" /proc/cpuinfo 2>/dev/null; then
    echo -e "${YELLOW}Warning: This doesn't appear to be a Raspberry Pi${NC}"
    echo "Continue anyway? (y/n)"
    read -r response
    if [[ ! "$response" =~ ^[Yy]$ ]]; then
        exit 1
    fi
fi
echo -e "${GREEN}✓ System check complete${NC}"
echo ""

# Update system
echo -e "${YELLOW}[2/8] Updating system packages...${NC}"
sudo apt-get update
echo -e "${GREEN}✓ System updated${NC}"
echo ""

# Install system dependencies
echo -e "${YELLOW}[3/8] Installing system dependencies...${NC}"
sudo apt-get install -y \
    python3-pip \
    python3-venv \
    libopencv-dev \
    python3-opencv \
    libatlas-base-dev \
    libhdf5-dev \
    libhdf5-serial-dev \
    libharfbuzz0b \
    libwebp7 \
    libjasper-dev \
    libilmbase25 \
    libopenexr25 \
    libgstreamer1.0-0 \
    libavcodec58 \
    libavformat58 \
    libswscale5
echo -e "${GREEN}✓ System dependencies installed${NC}"
echo ""

# Create virtual environment
echo -e "${YELLOW}[4/8] Creating Python virtual environment...${NC}"
if [ ! -d "venv" ]; then
    python3 -m venv venv
    echo -e "${GREEN}✓ Virtual environment created${NC}"
else
    echo -e "${GREEN}✓ Virtual environment already exists${NC}"
fi
echo ""

# Activate virtual environment
echo -e "${YELLOW}[5/8] Activating virtual environment...${NC}"
source venv/bin/activate
echo -e "${GREEN}✓ Virtual environment activated${NC}"
echo ""

# Upgrade pip
echo -e "${YELLOW}[6/8] Upgrading pip...${NC}"
pip install --upgrade pip
echo -e "${GREEN}✓ Pip upgraded${NC}"
echo ""

# Install Python packages
echo -e "${YELLOW}[7/8] Installing Python packages...${NC}"
echo "This may take 10-15 minutes on Raspberry Pi..."
pip install -r requirements_rpi.txt
echo -e "${GREEN}✓ Python packages installed${NC}"
echo ""

# Check for model file
echo -e "${YELLOW}[8/8] Checking for model file...${NC}"
if [ ! -f "best.pt" ]; then
    echo -e "${RED}⚠ Model file 'best.pt' not found!${NC}"
    echo "Please copy your trained model file (best.pt) to this directory."
    echo ""
    echo "You can download it from your training runs or copy it using:"
    echo "  scp best.pt pi@raspberrypi.local:~/traffic-sign-detection/"
else
    echo -e "${GREEN}✓ Model file found${NC}"
fi
echo ""

# Create directories
mkdir -p detections
echo -e "${GREEN}✓ Created 'detections' directory for saved frames${NC}"
echo ""

echo "================================================"
echo -e "${GREEN}Setup Complete!${NC}"
echo "================================================"
echo ""
echo "Quick Start Commands:"
echo ""
echo "1. Activate environment (in future sessions):"
echo "   source venv/bin/activate"
echo ""
echo "2. Run webcam detection:"
echo "   python detect_rpi.py"
echo ""
echo "3. Run with custom settings:"
echo "   python detect_rpi.py --conf 0.5 --fps 10"
echo ""
echo "4. Detect on image:"
echo "   python detect_rpi.py --mode image --source image.jpg"
echo ""
echo "5. Detect on video:"
echo "   python detect_rpi.py --mode video --source video.mp4 --output result.mp4"
echo ""
echo "For help: python detect_rpi.py --help"
echo ""
echo -e "${YELLOW}Note: Make sure your camera is connected and enabled!${NC}"
echo "Enable Pi Camera: sudo raspi-config -> Interface Options -> Camera"
echo ""
