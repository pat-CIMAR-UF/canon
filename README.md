# Canon Lens Inventory Monitor

Monitors Canon refurbished lens availability and sends Telegram notifications when items come in stock.

## Monitored Products

- **Canon RF100-400mm F5.6-8 IS USM (Refurbished)** - https://www.usa.canon.com/shop/p/refurbished-rf100-400mm-f5-6-8-is-usm
- **Canon RF35mm F1.4 L VCM (Refurbished)** - https://www.usa.canon.com/shop/p/refurbished-rf35mm-f1-4-l-vcm

## 🚀 Quick Start

### Windows/Mac/Linux Desktop

1. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Install Playwright browsers:**
   ```bash
   python -m playwright install chromium
   ```

3. **Run the monitor:**
   ```bash
   python canon_monitor_playwright.py
   ```

### Raspberry Pi (24/7 Headless Operation)

For long-term monitoring on a Raspberry Pi:

1. **Run the automated setup:**
   ```bash
   ./setup_raspberry_pi.sh
   ```

2. **Start the monitor:**
   ```bash
   ./start_monitor.sh
   ```

3. **Or set up as a service:**
   ```bash
   sudo cp canon-monitor.service /etc/systemd/system/
   sudo systemctl enable --now canon-monitor.service
   ```

📖 See **[README_RASPBERRY_PI.md](README_RASPBERRY_PI.md)** for detailed Raspberry Pi instructions.

## Usage

### Run Continuous Monitoring

The script will check every 60 seconds (configurable) and send Telegram notifications when lenses are in stock:

```bash
# On Desktop
python canon_monitor_playwright.py

# On Raspberry Pi
./start_monitor.sh
```

### Run Single Check (Test Mode)

To test the script and run just one check:

```bash
# On Desktop
python -c "import asyncio; from canon_monitor_playwright import CanonLensMonitor; asyncio.run(CanonLensMonitor().monitor_once())"

# On Raspberry Pi
source venv/bin/activate
python -c "import asyncio; from canon_monitor_pi import CanonLensMonitor; asyncio.run(CanonLensMonitor().monitor_once())"
```

## Features

- **Stealth Browser Automation**: Uses Playwright with custom stealth techniques to bypass Canon's bot detection
- **Telegram Notifications**: Instant alerts when products come in stock
- **Visible Browser Mode**: Runs with a visible browser window (headless=False) to reliably bypass anti-bot protection
- **Rate Limiting**: Polite delays between requests to avoid overwhelming the server
- **Session Management**: Visits the main Canon page first to establish cookies before checking products

## Configuration

Edit `canon_monitor_playwright.py` to customize:

- **Check Interval**: Change `check_interval` parameter (default: 60 seconds)
- **Products**: Add/remove URLs in the `product_urls` dictionary
- **Telegram Bot**: Already configured with your bot token and chat ID

## 📁 Project Files

| File | Purpose |
|------|---------|
| `canon_monitor_playwright.py` | Main script for Windows/Mac/Linux with GUI |
| `canon_monitor_pi.py` | Optimized script for Raspberry Pi headless operation |
| `start_monitor.sh` | One-command launcher (activates venv, runs monitor) |
| `setup_raspberry_pi.sh` | Automated Raspberry Pi setup script |
| `canon-monitor.service` | Systemd service for auto-start on boot |
| `requirements.txt` | Python dependencies |
| `README_RASPBERRY_PI.md` | Complete Raspberry Pi deployment guide |
| `DEPLOYMENT_OPTIONS.md` | Comparison of deployment options |

## 🎯 Deployment Options

- **Windows/Mac/Linux Desktop**: Best for testing and short-term monitoring
- **Raspberry Pi**: Best for 24/7 monitoring with low power consumption (~3W)
- **Cloud Server**: Possible but may face bot detection challenges

See **[DEPLOYMENT_OPTIONS.md](DEPLOYMENT_OPTIONS.md)** for detailed comparison.

## Notes

- **Desktop version** uses a **visible browser window** (not headless) which helps bypass Canon's bot protection
- **Raspberry Pi version** uses **Xvfb** (virtual display) for headless operation
- You can minimize the browser window, but do not close it on desktop
- The script will send one Telegram message per in-stock item each time it detects availability
- Telegram notifications are already configured and working
- **Virtual environment** is used on Raspberry Pi for modern Python dependency management

## Troubleshooting

### Desktop Version

If you get "Access Denied" errors:
- Make sure you're running with `headless=False` (visible browser)
- Try increasing delays between checks
- Canon may temporarily block your IP if too many requests are made

If the browser doesn't open:
- Make sure Playwright browsers are installed: `python -m playwright install chromium`
- Check that you're not running in a headless environment (like a remote server without display)

### Raspberry Pi Version

If you encounter issues:
- **Check logs**: `sudo journalctl -u canon-monitor.service -f`
- **Test manually**: `./start_monitor.sh`
- **Virtual environment issues**: Re-run `./setup_raspberry_pi.sh`
- See **[README_RASPBERRY_PI.md](README_RASPBERRY_PI.md)** for detailed troubleshooting

