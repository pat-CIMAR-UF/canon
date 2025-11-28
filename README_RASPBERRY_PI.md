# Canon Lens Monitor - Raspberry Pi Setup Guide

Complete guide to run the Canon lens inventory monitor on a Raspberry Pi.

## 📋 Requirements

- **Raspberry Pi** (Model 3B+ or newer recommended)
- **Raspberry Pi OS** (Bookworm/Bullseye or newer)
- **At least 1GB RAM** (2GB+ recommended)
- **Internet connection**
- **Python 3.7+** (comes pre-installed on Raspberry Pi OS)

## 🚀 Quick Start

### 1. Transfer Files to Your Raspberry Pi

Copy all files to your Pi (e.g., to `/home/yiqun/workspace/canon/`):
- `canon_monitor_pi.py`
- `requirements.txt`
- `setup_raspberry_pi.sh`
- `start_monitor.sh`
- `canon-monitor.service`

```bash
# On your Pi, create the directory
mkdir -p ~/workspace/canon
cd ~/workspace/canon

# Transfer files using scp from your computer:
# scp * user@raspberrypi.local:~/workspace/canon/
# Or clone from git if you're using version control
```

### 2. Run the Automated Setup Script

```bash
cd ~/workspace/canon
chmod +x setup_raspberry_pi.sh
./setup_raspberry_pi.sh
```

This automated script will:
- ✅ Update system packages
- ✅ Install Xvfb (virtual display for headless operation)
- ✅ Install Python virtual environment support
- ✅ Create a Python virtual environment (`venv/`)
- ✅ Install all Python dependencies (requests, beautifulsoup4, playwright, etc.)
- ✅ Install Playwright Chromium browser
- ✅ Install Chromium system dependencies

**Note**: The setup may take 10-15 minutes on Raspberry Pi due to package installations.

### 3. Test the Monitor

The easiest way to run the monitor:

```bash
./start_monitor.sh
```

This script automatically handles:
- Activating the virtual environment
- Running with Xvfb (virtual display)
- Starting the monitor

You should see log messages indicating the monitor is checking for inventory. Press `Ctrl+C` to stop.

## 🔄 Running the Monitor

### Option 1: Run Manually (Recommended for Testing)

**Easiest method** - Use the convenient launcher script:

```bash
./start_monitor.sh
```

Or manually activate the virtual environment:

```bash
source venv/bin/activate
xvfb-run -a python3 canon_monitor_pi.py
```

Press `Ctrl+C` to stop.

### Option 2: Run as a Background Service (Recommended for Production)

This will make the monitor run automatically on boot and restart if it crashes.

#### Step 1: Install the Service

The service file is already configured to use `start_monitor.sh`. Simply install it:

```bash
# Copy service file to systemd
sudo cp canon-monitor.service /etc/systemd/system/

# Reload systemd to recognize the new service
sudo systemctl daemon-reload

# Enable service (auto-start on boot)
sudo systemctl enable canon-monitor.service

# Start the service immediately
sudo systemctl start canon-monitor.service
```

#### Step 2: Verify It's Running

```bash
# Check service status
sudo systemctl status canon-monitor.service

# View live logs from systemd
sudo journalctl -u canon-monitor.service -f

# Or view the log file
tail -f ~/workspace/canon/monitor.log
```

#### Managing the Service

```bash
# Stop the service
sudo systemctl stop canon-monitor.service

# Restart the service (after making changes)
sudo systemctl restart canon-monitor.service

# Disable auto-start on boot
sudo systemctl disable canon-monitor.service

# View recent logs (last 50 lines)
sudo journalctl -u canon-monitor.service -n 50

# View logs with timestamps
sudo journalctl -u canon-monitor.service --since "1 hour ago"
```

## 🔧 Configuration

### Virtual Environment

The setup creates a Python virtual environment at `venv/` in your project directory. This isolates dependencies and is the recommended approach for modern Python on Debian/Raspberry Pi OS.

**Key files:**
- `venv/` - Virtual environment directory (don't commit to git)
- `start_monitor.sh` - Convenient launcher that activates venv automatically
- `requirements.txt` - Python package dependencies

### Change Check Interval

Edit `canon_monitor_pi.py` and modify the `check_interval` parameter (in seconds):

```python
monitor = CanonLensMonitor(check_interval=120)  # Check every 2 minutes
```

After editing, restart the service:
```bash
sudo systemctl restart canon-monitor.service
```

### Add More Products

Edit the `product_urls` dictionary in `canon_monitor_pi.py`:

```python
self.product_urls: Dict[str, str] = {
    "Canon RF100-400mm F5.6-8 IS USM (Refurbished)": "https://www.usa.canon.com/shop/p/refurbished-rf100-400mm-f5-6-8-is-usm",
    "Canon RF35mm F1.4 L VCM (Refurbished)": "https://www.usa.canon.com/shop/p/refurbished-rf35mm-f1-4-l-vcm",
    # Add more products here
}
```

## 🐛 Troubleshooting

### Python Package Installation Errors

If you see `externally-managed-environment` errors:

- **Solution**: The setup script now creates a virtual environment automatically
- This is the modern, recommended approach for Python on Raspberry Pi OS Bookworm
- Always use `./start_monitor.sh` or activate the venv: `source venv/bin/activate`

### "Access Denied" Errors

If you're getting access denied errors even with Xvfb:

1. **Try increasing delays** between checks in the script
2. **Use a longer check interval** (e.g., 300 seconds / 5 minutes)
3. **Check your IP** - Canon may temporarily block excessive requests

### High Memory Usage

If Chromium uses too much memory on your Pi:

1. **Close other applications** to free up RAM
2. **Increase swap space**:
   ```bash
   sudo nano /etc/dphys-swapfile
   # Change CONF_SWAPSIZE=100 to CONF_SWAPSIZE=1024
   sudo systemctl restart dphys-swapfile
   ```
3. **Use a Pi with more RAM** (Pi 4 with 2GB+ recommended)

### Service Won't Start

Check the logs for errors:

```bash
sudo journalctl -u canon-monitor.service -n 100
```

Common issues:
- **Wrong paths** in service file - ensure paths match your setup
- **Missing dependencies** - re-run `./setup_raspberry_pi.sh`
- **Permission issues** - ensure `start_monitor.sh` is executable: `chmod +x start_monitor.sh`
- **Virtual environment issues** - recreate it: `rm -rf venv && python3 -m venv venv && source venv/bin/activate && pip install -r requirements.txt`

### Playwright Installation Fails

If Playwright fails to install on ARM:

```bash
# The setup script handles this automatically, but if needed:
python3 -m playwright install-deps chromium
```

Or install system dependencies manually:

```bash
sudo apt-get install -y \
    libnss3 \
    libnspr4 \
    libatk1.0-0 \
    libatk-bridge2.0-0 \
    libcups2 \
    libdrm2 \
    libxkbcommon0 \
    libxcomposite1 \
    libxdamage1 \
    libxfixes3 \
    libxrandr2 \
    libgbm1 \
    libasound2
```

## 📊 Performance Tips

1. **Longer Check Intervals**: Use 120-300 seconds instead of 60 to reduce load
2. **Run During Off-Peak Hours**: Schedule checks during nighttime if possible
3. **Monitor Temperature**: Use `vcgencmd measure_temp` to check Pi temperature
4. **Adequate Power Supply**: Use official Pi power supply (especially for Pi 4)

## 🔐 Security Notes

- Your Telegram bot token is in the script - keep the file secure
- Consider using environment variables for sensitive data:
  ```bash
  export TELEGRAM_BOT_TOKEN="your_token_here"
  export TELEGRAM_CHAT_ID="your_chat_id"
  ```

## 📱 Accessing Logs Remotely

To check logs from another device on your network:

```bash
# Via systemd logs
ssh user@raspberrypi.local "sudo journalctl -u canon-monitor.service -f"

# Or via log file
ssh user@raspberrypi.local "tail -f ~/workspace/canon/monitor.log"
```

## ✅ Verification

To verify everything is working:

1. **Service is running**: `sudo systemctl status canon-monitor.service` should show "active (running)"
2. **Logs show activity**: `sudo journalctl -u canon-monitor.service -n 20` should show recent check attempts
3. **No errors in logs**: Check for any error messages
4. **Telegram bot is responsive**: You should receive notifications when items are in stock
5. **Virtual environment is activated**: The service uses `start_monitor.sh` which handles this automatically

## 💾 Backup

Periodically backup your configuration:

```bash
cd ~/workspace
tar -czf canon-monitor-backup.tar.gz canon/ --exclude='canon/venv'
```

To restore:
```bash
cd ~/workspace
tar -xzf canon-monitor-backup.tar.gz
cd canon
./setup_raspberry_pi.sh  # Reinstall dependencies
```

## 🆕 What's New in This Setup

### Modern Python Environment Management
- Uses **virtual environments** (`venv`) instead of system-wide packages
- Complies with PEP 668 and modern Debian/Raspberry Pi OS standards
- Isolates dependencies, preventing conflicts with system packages

### Simplified Execution
- **`start_monitor.sh`** - One-command launcher that handles everything
- No need to manually activate venv or remember xvfb commands
- Perfect for systemd services

### Automated Setup
- **`setup_raspberry_pi.sh`** - Fully automated installation
- Handles all dependencies including Playwright browsers
- Creates and configures virtual environment automatically

## 📞 Support

If you encounter issues:
1. **Check the logs first**: `sudo journalctl -u canon-monitor.service -n 50`
2. **Verify network connectivity**: `ping usa.canon.com`
3. **Test the script manually**: `./start_monitor.sh` (Ctrl+C to stop)
4. **Test Playwright**: `source venv/bin/activate && python3 -m playwright open https://www.usa.canon.com/`
5. **Ensure Telegram bot token is correct** in `canon_monitor_pi.py`
6. **Check virtual environment**: `ls venv/` should show bin/, lib/, etc.

### Quick Diagnostics

```bash
# Check if virtual environment exists
ls -la venv/

# Check if dependencies are installed
source venv/bin/activate && pip list

# Test the monitor for 10 seconds
timeout 10 ./start_monitor.sh

# View full systemd service logs
sudo journalctl -u canon-monitor.service --no-pager
```

---

**Happy monitoring! 🎯📸**

The script will notify you via Telegram as soon as your desired lenses come back in stock!

**Tested and verified working on Raspberry Pi OS Bookworm (Debian 12)** ✅

