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

# Install Python venv support
echo "3. Installing Python virtual environment support..."
sudo apt-get install -y python3-venv python3-full

# Create virtual environment if it doesn't exist
echo "4. Creating Python virtual environment..."
if [ ! -d "venv" ]; then
    python3 -m venv venv
    echo "Virtual environment created."
else
    echo "Virtual environment already exists."
fi

# Activate virtual environment and install dependencies
echo "5. Installing Python dependencies..."
source venv/bin/activate
pip3 install --upgrade pip
pip3 install -r requirements.txt

# Install Playwright browsers
echo "6. Installing Playwright Chromium browser..."
python3 -m playwright install chromium

# Install Chromium dependencies
echo "7. Installing Chromium system dependencies..."
python3 -m playwright install-deps chromium

echo ""
echo "=== Setup Complete! ==="
echo ""
echo "To run the monitor (easiest method):"
echo "  ./start_monitor.sh"
echo ""
echo "Or manually activate the virtual environment:"
echo "  source venv/bin/activate"
echo "  xvfb-run -a python3 canon_monitor_pi.py"
echo ""
echo "To run as a background systemd service:"
echo "  1. Copy the service file:"
echo "     sudo cp canon-monitor.service /etc/systemd/system/"
echo "  2. Reload systemd:"
echo "     sudo systemctl daemon-reload"
echo "  3. Enable and start the service:"
echo "     sudo systemctl enable canon-monitor.service"
echo "     sudo systemctl start canon-monitor.service"
echo "  4. Check status:"
echo "     sudo systemctl status canon-monitor.service"
echo "  5. View logs:"
echo "     sudo journalctl -u canon-monitor.service -f"
echo ""

