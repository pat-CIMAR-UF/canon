#!/bin/bash
# Start Canon Lens Monitor with virtual environment
# This script activates the venv and runs the monitor

# Get the directory where this script is located
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Change to the script directory
cd "$SCRIPT_DIR"

# Activate virtual environment
source venv/bin/activate

# Run the monitor with Xvfb (virtual display)
exec xvfb-run -a python3 canon_monitor_pi.py

