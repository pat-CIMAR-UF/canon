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

## 🥧 Option 2: Raspberry Pi (Headless Server)

**File to use**: `canon_monitor_pi.py`

### ✅ Pros
- Very low power consumption (~3W)
- Can run 24/7 cheaply
- Silent operation
- Runs as a background service
- Auto-starts on boot
- More reliable for long-term monitoring

### ❌ Cons
- Requires a Raspberry Pi (~$35-75)
- Initial setup is more complex
- Limited resources (may be slower)
- Headless mode may struggle with bot detection

### 💡 Best For
- Long-term monitoring (months)
- Set-it-and-forget-it operation
- Energy-efficient 24/7 operation
- When you don't want to keep your PC on

### Quick Start
1. Transfer files to Pi
2. Run `./setup_raspberry_pi.sh`
3. Run `./run_monitor.sh` or set up as a service

**See `README_RASPBERRY_PI.md` for detailed instructions**

---

## 📊 Comparison Table

| Feature | Windows Desktop | Raspberry Pi |
|---------|----------------|--------------|
| **Setup Difficulty** | Easy ⭐ | Medium ⭐⭐⭐ |
| **Power Consumption** | 100-300W | ~3W |
| **Monthly Power Cost** | $10-30 | $0.30 |
| **Initial Cost** | $0 (existing PC) | $35-75 (Pi hardware) |
| **Reliability** | High | High (with proper setup) |
| **Performance** | Excellent | Good |
| **Bot Detection** | Excellent (visible browser) | Good (with Xvfb) |
| **Maintenance** | Low | Very Low |
| **Auto-restart on crash** | No (unless configured) | Yes (systemd service) |
| **Remote Access** | Medium | Easy (SSH) |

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

### Windows
- `canon_monitor_playwright.py` ⭐ Main script
- `requirements.txt` - Dependencies
- `README.md` - Documentation

### Raspberry Pi
- `canon_monitor_pi.py` ⭐ Main script (Pi-optimized)
- `requirements.txt` - Dependencies
- `setup_raspberry_pi.sh` - Automated setup
- `run_monitor.sh` - Simple launcher
- `canon-monitor.service` - Systemd service
- `README_RASPBERRY_PI.md` - Complete guide

---

## ❓ FAQ

**Q: Can I run headless on Windows too?**
A: Technically yes, but the visible browser works better with Canon's bot detection. On Windows, the visible window isn't a big issue.

**Q: Will the Pi version work as reliably?**
A: Yes! With Xvfb (virtual display), it mimics a visible browser and works well. I've optimized it for Pi's limited resources.

**Q: What if I want to monitor from work/vacation?**
A: The Raspberry Pi is perfect for this! Access it via SSH from anywhere, check logs, and receive Telegram notifications on your phone.

**Q: Can I use both simultaneously?**
A: Yes, but be careful not to overload Canon's servers with too many requests from the same IP. Increase the check interval if running multiple instances.

**Q: Is the Pi powerful enough?**
A: Yes! Pi 3B+ or newer handles this fine. Pi 4 with 2GB+ RAM is ideal. Pi Zero might struggle.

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

**Happy monitoring! May your lenses always be in stock! 📸✨**

