"""Monitor Canon refurbished lens inventory and notify via Telegram when in stock.
Optimized for Raspberry Pi with virtual display support.
"""

import asyncio
import logging
import os
from typing import Dict

import requests
from playwright.async_api import async_playwright


# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S',
)
logger = logging.getLogger(__name__)


class CanonLensMonitor:
    def __init__(self, check_interval: int = 300, headless: bool = False):
        self.check_interval = check_interval
        self.headless = headless  # Set to False when running with Xvfb
        self.product_urls: Dict[str, str] = {
            "Canon RF100-400mm F5.6-8 IS USM (Refurbished)": "https://www.usa.canon.com/shop/p/refurbished-rf100-400mm-f5-6-8-is-usm",
            "Canon RF35mm F1.4 L VCM (Refurbished)": "https://www.usa.canon.com/shop/p/refurbished-rf35mm-f1-4-l-vcm",
            #"Canon Test Dummy": "https://www.usa.canon.com/shop/p/refurbished-rf200-800mm-f6-3-9-is-usm"
        }
        self.telegram_config = {
            "bot_token": "7731051173:AAFLO13pQk32eWQFB_Jl25UtMRbUmdJ-xQs",
            "chat_ids": ["6923313930"],
        }

    def send_telegram_message(self, message: str) -> None:
        """Send notification to Telegram chats."""
        url = f"https://api.telegram.org/bot{self.telegram_config['bot_token']}/sendMessage"

        for chat_id in self.telegram_config["chat_ids"]:
            data = {"chat_id": chat_id, "text": message}
            try:
                response = requests.post(url, data=data, timeout=10)
                if response.status_code == 200:
                    logger.info("Telegram notification sent successfully to %s", chat_id)
                else:
                    logger.error(
                        "Failed to send Telegram notification to %s: %s",
                        chat_id,
                        response.text,
                    )
            except Exception as exc:
                logger.error("Error sending Telegram notification: %s", exc)

    async def check_stock_canon(self, page, url: str) -> bool:
        """Check Canon store availability using Playwright."""
        try:
            # Navigate to the page
            await page.goto(url, wait_until="domcontentloaded", timeout=30000)
            
            # Wait a bit for dynamic content to load
            await asyncio.sleep(10)
            
            # Check if we got an access denied page
            page_title = await page.title()
            if "Access Denied" in page_title or "access denied" in page_title.lower():
                logger.error("Access denied when checking %s", url)
                return False
            
            # Get the page content
            content = await page.content()
            content_upper = content.upper()
            
            # Check for "Add to Cart" button and ensure it's not out of stock
            has_add_to_cart = "ADD TO CART" in content_upper
            is_out_of_stock = "OUT OF STOCK" in content_upper
            
            # Also check for "In Stock" indicator
            is_in_stock = "IN STOCK" in content_upper
            
            return has_add_to_cart and not is_out_of_stock and is_in_stock
        except Exception as exc:
            logger.error("Error checking Canon stock for %s: %s", url, exc)
            return False

    async def monitor_once(self) -> None:
        """Check all products once."""
        async with async_playwright() as p:
            # Launch browser with stealth settings optimized for Pi
            browser = await p.chromium.launch(
                headless=self.headless,
                args=[
                    '--disable-blink-features=AutomationControlled',
                    '--no-sandbox',
                    '--disable-setuid-sandbox',
                    '--disable-dev-shm-usage',  # Overcome limited resource problems
                    '--disable-gpu',  # Applicable for Raspberry Pi
                    '--disable-web-security',
                    '--disable-features=IsolateOrigins,site-per-process',
                    '--single-process',  # Use less memory on Pi
                    '--no-zygote',  # Disable zygote process (saves memory)
                ]
            )
            
            context = await browser.new_context(
                viewport={'width': 1920, 'height': 1080},
                user_agent='Mozilla/5.0 (X11; Linux armv7l) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36',
                locale='en-US',
                timezone_id='America/New_York',
            )
            
            page = await context.new_page()
            
            # Add custom scripts to mask automation
            await page.add_init_script("""
                Object.defineProperty(navigator, 'webdriver', {
                    get: () => undefined
                });
                window.navigator.chrome = {
                    runtime: {},
                };
                Object.defineProperty(navigator, 'plugins', {
                    get: () => [1, 2, 3, 4, 5],
                });
                Object.defineProperty(navigator, 'languages', {
                    get: () => ['en-US', 'en'],
                });
            """)
            
            # Visit main page first to establish cookies
            try:
                await page.goto("https://www.usa.canon.com/", wait_until="domcontentloaded", timeout=30000)
                await asyncio.sleep(3)
                logger.info("Visited Canon main page to establish session")
            except Exception as exc:
                logger.warning("Could not visit main Canon page: %s", exc)
            
            in_stock_items = []
            
            for product_name, url in self.product_urls.items():
                if await self.check_stock_canon(page, url):
                    logger.info("%s is in stock!", product_name)
                    in_stock_items.append(f"{product_name} is in stock!\n{url}")
                else:
                    logger.info("%s still out of stock.", product_name)
                
                # Wait between requests to be polite
                await asyncio.sleep(4)
            
            await browser.close()
            
            if in_stock_items:
                for item in in_stock_items:
                    self.send_telegram_message(item)
            else:
                logger.info("All tracked Canon products still out of stock.")

    async def monitor(self) -> None:
        """Continuously monitor Canon refurbished lens availability."""
        logger.info("Starting Canon refurbished lens inventory monitor...")
        logger.info("Running in %s mode", "headless" if self.headless else "visible browser")
        
        while True:
            try:
                await self.monitor_once()
            except Exception as exc:
                logger.error("Error in monitor cycle: %s", exc)
            
            logger.info("Waiting %d seconds before next check...", self.check_interval)
            await asyncio.sleep(self.check_interval)


async def main():
    # Check if we're running with Xvfb (virtual display)
    # If DISPLAY is set, we can run in non-headless mode
    headless = not bool(os.environ.get('DISPLAY'))
    
    if not headless:
        logger.info("Display detected - running in visible browser mode")
    else:
        logger.info("No display detected - running in headless mode (may have issues with bot detection)")
    
    monitor = CanonLensMonitor(headless=headless)
    await monitor.monitor()


if __name__ == "__main__":
    asyncio.run(main())

