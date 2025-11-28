# Canon Lens Monitor - Deployment Options

Choose the best option for running your Canon lens inventory monitor.

## 🪟 Option 1: Windows Desktop (Current Setup)

**File to use**: `canon_monitor_playwright.py`

### ✅ Pros
- Easy to set up and test
- Better for debugging (visible browser window)
- No additional hardware needed
- Works reliably with Canon's bot detection

### ❌ Cons
- Requires your PC to be on 24/7
- Uses more power
- Visible browser window (can be minimized)
- Takes up desktop resources

### 💡 Best For
- Testing and development
- Short-term monitoring (days/weeks)
- When you already keep your PC running

### Quick Start
```bash
# Already set up! Just run:
python canon_monitor_playwright.py
```

---

## 🥧 Option 2: Raspberry Pi (Headless Server) ⭐ RECOMMENDED

**File to use**: `canon_monitor_pi.py`

### ✅ Pros
- Very low power consumption (~3W)
- Can run 24/7 cheaply (pennies per month)
- Silent operation
- Runs as a background service with systemd
- Auto-starts on boot
- Auto-restarts on crash
- More reliable for long-term monitoring
- Modern virtual environment setup (PEP 668 compliant)
- One-command launcher (`start_monitor.sh`)
- Fully automated setup script

### ❌ Cons
- Requires a Raspberry Pi (~$35-75)
- Initial setup takes 10-15 minutes
- Limited resources compared to desktop (but sufficient)

### 💡 Best For
- Long-term monitoring (months/years)
- Set-it-and-forget-it operation
- Energy-efficient 24/7 operation
- When you don't want to keep your PC on
- Remote monitoring via SSH

### Quick Start
1. Transfer files to Pi
2. Run `./setup_raspberry_pi.sh` (automated setup)
3. Run `./start_monitor.sh` to test
4. Set up as service: `sudo systemctl enable --now canon-monitor.service`

**See `README_RASPBERRY_PI.md` for detailed instructions**

### ✨ Recent Improvements
- Virtual environment support (no more system package conflicts)
- One-command launcher script
- Simplified service configuration
- Better error handling and logging
- **Tested and verified on Raspberry Pi OS Bookworm** ✅

---

## 📊 Comparison Table

| Feature | Windows Desktop | Raspberry Pi |
|---------|----------------|--------------|
| **Setup Difficulty** | Easy ⭐ | Easy ⭐⭐ (automated script) |
| **Setup Time** | 5 minutes | 10-15 minutes |
| **Power Consumption** | 100-300W | ~3W |
| **Monthly Power Cost** | $10-30 | $0.30 |
| **Initial Cost** | $0 (existing PC) | $35-75 (Pi hardware) |
| **Reliability** | High | Very High |
| **Performance** | Excellent | Good (sufficient) |
| **Bot Detection Bypass** | Excellent (visible browser) | Excellent (Xvfb virtual display) |
| **Maintenance** | Low | Very Low |
| **Auto-start on boot** | Manual setup needed | Yes (systemd service) |
| **Auto-restart on crash** | No (unless configured) | Yes (systemd service) |
| **Remote Access** | Medium | Easy (SSH) |
| **Virtual Environment** | Optional | Yes (modern standard) |
| **One-command launcher** | No | Yes (`start_monitor.sh`) |

---

## 🔄 Hybrid Approach

You can use both!

1. **Start on Windows** for initial testing
2. **Deploy to Pi** for long-term monitoring
3. **Keep Windows version** for occasional manual checks

---

## 💰 Cost Analysis (6 months)

### Windows PC (24/7)
- Power: 150W average
- Cost: ~$120 (@ $0.12/kWh)
- Hardware: $0 (existing)
- **Total: $120**

### Raspberry Pi 4 (24/7)
- Power: 3W average
- Cost: ~$2 (@ $0.12/kWh)
- Hardware: $55 (Pi 4 2GB + case + SD card)
- **Total: $57**

**Savings over 6 months: $63** ✨

---

## 🎯 My Recommendation

### For You Right Now
**Start with Windows** since it's already working perfectly! Run it for a few days/weeks to ensure you're happy with the monitoring.

### For Long Term
**Switch to Raspberry Pi** for 24/7 monitoring because:
1. ✅ Save money on electricity
2. ✅ Set-it-and-forget-it operation
3. ✅ Auto-starts on boot/crash
4. ✅ Frees up your PC
5. ✅ Silent operation

### Best Practice
1. **Week 1**: Test on Windows, make sure Telegram notifications work
2. **Week 2**: If satisfied, order a Raspberry Pi
3. **Week 3**: Set up Pi following `README_RASPBERRY_PI.md`
4. **Week 4+**: Let Pi run 24/7, check logs occasionally

---

## 🛠️ Files for Each Platform

### Windows/Mac/Linux Desktop
- `canon_monitor_playwright.py` ⭐ Main script
- `requirements.txt` - Dependencies
- `README.md` - Documentation

### Raspberry Pi
- `canon_monitor_pi.py` ⭐ Main script (Pi-optimized with Xvfb)
- `requirements.txt` - Dependencies
- `setup_raspberry_pi.sh` - Automated setup (creates venv, installs everything)
- `start_monitor.sh` - One-command launcher (activates venv + runs monitor)
- `canon-monitor.service` - Systemd service for auto-start
- `README_RASPBERRY_PI.md` - Complete setup and troubleshooting guide

---

## ❓ FAQ

**Q: Can I run headless on Windows too?**
A: Technically yes, but the visible browser works better with Canon's bot detection. On Windows, the visible window isn't a big issue.

**Q: Will the Pi version work as reliably?**
A: Yes! With Xvfb (virtual display), it mimics a visible browser and works excellently. **Tested and verified on Raspberry Pi OS Bookworm.** ✅

**Q: What if I want to monitor from work/vacation?**
A: The Raspberry Pi is perfect for this! Access it via SSH from anywhere, check logs with `sudo journalctl -u canon-monitor.service -f`, and receive Telegram notifications on your phone.

**Q: Can I use both simultaneously?**
A: Yes, but be careful not to overload Canon's servers with too many requests from the same IP. Increase the check interval if running multiple instances.

**Q: Is the Pi powerful enough?**
A: Yes! Pi 3B+ or newer handles this fine. Pi 4 with 2GB+ RAM is ideal. Pi Zero might struggle. The setup script handles everything automatically.

**Q: What's this virtual environment (venv) thing?**
A: Modern Python best practice! It isolates dependencies to avoid conflicts with system packages. The `setup_raspberry_pi.sh` script creates it automatically, and `start_monitor.sh` activates it automatically. You don't need to worry about it!

**Q: Do I need to manually activate the virtual environment?**
A: No! Just run `./start_monitor.sh` and it handles everything. For systemd service, it's all automatic.

---

## 🚦 Quick Decision Guide

**Choose Windows if**:
- You want to test first
- Your PC is always on anyway
- You want easy debugging
- Setup speed is priority

**Choose Raspberry Pi if**:
- You want 24/7 monitoring
- Energy efficiency matters
- You want it to run independently
- You're comfortable with Linux

**Choose Both if**:
- You want ultimate flexibility! 🚀

---

## 🆕 Recent Improvements (Tested & Verified)

### Virtual Environment Support
- ✅ Complies with modern Python packaging standards (PEP 668)
- ✅ No more `externally-managed-environment` errors
- ✅ Isolated dependencies prevent system conflicts
- ✅ Automatic setup via `setup_raspberry_pi.sh`

### Simplified Execution
- ✅ `start_monitor.sh` - One command does everything
- ✅ No need to remember complex xvfb or venv commands
- ✅ Perfect for systemd services

### Better Service Management
- ✅ Updated `canon-monitor.service` uses the new launcher
- ✅ Proper error handling and logging
- ✅ Easy to view logs: `sudo journalctl -u canon-monitor.service -f`

### Tested Platform
- ✅ **Raspberry Pi OS Bookworm (Debian 12)**
- ✅ Fully functional and verified working
- ✅ All dependencies install correctly
- ✅ Service runs reliably 24/7

---

**Happy monitoring! May your lenses always be in stock! 📸✨**

