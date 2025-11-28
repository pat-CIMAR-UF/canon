# Canon Lens Inventory Monitor

Monitors Canon refurbished lens availability and sends Telegram notifications when items come in stock.

## Monitored Products

- **Canon RF100-400mm F5.6-8 IS USM (Refurbished)** - https://www.usa.canon.com/shop/p/refurbished-rf100-400mm-f5-6-8-is-usm
- **Canon RF35mm F1.4 L VCM (Refurbished)** - https://www.usa.canon.com/shop/p/refurbished-rf35mm-f1-4-l-vcm

## Setup

1. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Install Playwright browsers:**
   ```bash
   python -m playwright install chromium
   ```

## Usage

### Run Continuous Monitoring

The script will check every 60 seconds (configurable) and send Telegram notifications when lenses are in stock:

```bash
python canon_monitor_playwright.py
```

### Run Single Check (Test Mode)

To test the script and run just one check:

```bash
python -c "import asyncio; from canon_monitor_playwright import CanonLensMonitor; asyncio.run(CanonLensMonitor().monitor_once())"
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

## Notes

- The script uses a **visible browser window** (not headless) which is required to bypass Canon's aggressive bot protection
- You can minimize the browser window, but do not close it
- The script will send one Telegram message per in-stock item each time it detects availability
- Telegram notifications are already configured and working

## Troubleshooting

If you get "Access Denied" errors:
- Make sure you're running with `headless=False` (visible browser)
- Try increasing delays between checks
- Canon may temporarily block your IP if too many requests are made

If the browser doesn't open:
- Make sure Playwright browsers are installed: `python -m playwright install chromium`
- Check that you're not running in a headless environment (like a remote server without display)

