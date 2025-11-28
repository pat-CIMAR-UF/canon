# Canon Lens Monitor - Raspberry Pi Setup Guide

Complete guide to run the Canon lens inventory monitor on a Raspberry Pi.

## 📋 Requirements

- **Raspberry Pi** (Model 3B+ or newer recommended)
- **Raspberry Pi OS** (Bullseye or newer)
- **At least 1GB RAM** (2GB+ recommended)
- **Internet connection**
- **Python 3.7+** (comes pre-installed on Raspberry Pi OS)

## 🚀 Quick Start

### 1. Transfer Files to Your Raspberry Pi

Copy these files to your Pi (e.g., to `/home/pi/Canon/`):
- `canon_monitor_pi.py`
- `requirements.txt`
- `setup_raspberry_pi.sh`
- `canon-monitor.service`

```bash
# On your Pi, create the directory
mkdir -p ~/Canon
cd ~/Canon

# Transfer files using scp from your computer:
# scp canon_monitor_pi.py pi@raspberrypi.local:~/Canon/
# (repeat for other files)
```

### 2. Run the Setup Script

```bash
cd ~/Canon
chmod +x setup_raspberry_pi.sh
./setup_raspberry_pi.sh
```

This will:
- Update system packages
- Install Xvfb (virtual display)
- Install Python dependencies
- Install Playwright and Chromium browser

**Note**: The setup may take 10-15 minutes on Raspberry Pi due to package installations.

### 3. Test the Monitor

Run a single test check to make sure everything works:

```bash
xvfb-run -a python3 -c "import asyncio; from canon_monitor_pi import CanonLensMonitor; asyncio.run(CanonLensMonitor(headless=False).monitor_once())"
```

You should see log messages and receive a Telegram notification if any lens is in stock.

## 🔄 Running the Monitor

### Option 1: Run Manually with Xvfb

To run the monitor in the foreground (good for testing):

```bash
xvfb-run -a python3 canon_monitor_pi.py
```

Press `Ctrl+C` to stop.

### Option 2: Run as a Background Service (Recommended)

This will make the monitor run automatically on boot and restart if it crashes.

#### Step 1: Update Service File Paths

Edit `canon-monitor.service` and update paths if your files are not in `/home/pi/Canon/`:

```bash
nano canon-monitor.service
```

#### Step 2: Install the Service

```bash
# Copy service file
sudo cp canon-monitor.service /etc/systemd/system/

# Reload systemd
sudo systemctl daemon-reload

# Enable service (start on boot)
sudo systemctl enable canon-monitor.service

# Start the service now
sudo systemctl start canon-monitor.service
```

#### Step 3: Check Status

```bash
# Check if service is running
sudo systemctl status canon-monitor.service

# View live logs
tail -f ~/Canon/monitor.log

# Or view systemd logs
sudo journalctl -u canon-monitor.service -f
```

#### Managing the Service

```bash
# Stop the service
sudo systemctl stop canon-monitor.service

# Restart the service
sudo systemctl restart canon-monitor.service

# Disable auto-start on boot
sudo systemctl disable canon-monitor.service

# View recent logs
sudo journalctl -u canon-monitor.service -n 50
```

## 🔧 Configuration

### Change Check Interval

Edit `canon_monitor_pi.py` and modify the `check_interval` parameter (in seconds):

```python
monitor = CanonLensMonitor(check_interval=120)  # Check every 2 minutes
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
- **Wrong paths** in service file - update `WorkingDirectory` and `ExecStart`
- **Missing dependencies** - re-run `setup_raspberry_pi.sh`
- **Permission issues** - ensure files are readable by the `pi` user

### Playwright Installation Fails

If Playwright fails to install on ARM:

```bash
# Install system dependencies manually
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
ssh pi@raspberrypi.local "tail -f ~/Canon/monitor.log"
```

## ✅ Verification

To verify everything is working:

1. Service is running: `sudo systemctl status canon-monitor.service` should show "active (running)"
2. Logs show activity: `tail ~/Canon/monitor.log` should show recent check attempts
3. No errors in logs
4. Telegram bot is responsive (test by checking an in-stock item)

## 💾 Backup

Periodically backup your configuration:

```bash
cd ~
tar -czf canon-monitor-backup.tar.gz Canon/
```

## 📞 Support

If you encounter issues:
1. Check the logs first
2. Verify network connectivity
3. Test Playwright manually: `python3 -m playwright open https://www.usa.canon.com/`
4. Ensure Telegram bot token is correct

---

**Happy monitoring! 🎯📸**

The script will notify you via Telegram as soon as your desired lenses come back in stock!

