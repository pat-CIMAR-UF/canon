#!/bin/bash
# Simple launcher script for Canon Lens Monitor on Raspberry Pi

# Check if Xvfb is installed
if ! command -v Xvfb &> /dev/null; then
    echo "Error: Xvfb is not installed. Please run setup_raspberry_pi.sh first."
    exit 1
fi

# Check if playwright is installed
if ! python3 -c "import playwright" 2>/dev/null; then
    echo "Error: Playwright is not installed. Please run setup_raspberry_pi.sh first."
    exit 1
fi

# Run the monitor with virtual display
echo "Starting Canon Lens Monitor with virtual display..."
echo "Press Ctrl+C to stop"
echo ""

xvfb-run -a python3 canon_monitor_pi.py

