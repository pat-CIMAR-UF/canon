#!/bin/bash
# Setup script for Canon Lens Monitor on Raspberry Pi

set -e

echo "=== Canon Lens Monitor - Raspberry Pi Setup ==="
echo ""

# Update system
echo "1. Updating system packages..."
sudo apt-get update

# Install Xvfb for virtual display
echo "2. Installing Xvfb (Virtual Display)..."
sudo apt-get install -y xvfb

# Install Python dependencies
echo "3. Installing Python dependencies..."
pip3 install -r requirements.txt

# Install Playwright browsers
echo "4. Installing Playwright Chromium browser..."
python3 -m playwright install chromium

# Install Chromium dependencies
echo "5. Installing Chromium system dependencies..."
python3 -m playwright install-deps chromium

echo ""
echo "=== Setup Complete! ==="
echo ""
echo "To run the monitor with virtual display:"
echo "  xvfb-run -a python3 canon_monitor_pi.py"
echo ""
echo "To run as a background service:"
echo "  1. Copy the service file:"
echo "     sudo cp canon-monitor.service /etc/systemd/system/"
echo "  2. Update the paths in the service file if needed"
echo "  3. Enable and start the service:"
echo "     sudo systemctl enable canon-monitor.service"
echo "     sudo systemctl start canon-monitor.service"
echo "  4. Check status:"
echo "     sudo systemctl status canon-monitor.service"
echo ""

