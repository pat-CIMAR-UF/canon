"""Monitor Canon refurbished lens inventory and notify via Telegram when in stock."""

import time
import logging
from typing import Dict

import requests
from bs4 import BeautifulSoup


# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S',
)
logger = logging.getLogger(__name__)


class CanonLensMonitor:
    def __init__(self, check_interval: int = 300):
        self.check_interval = check_interval
        # Canon blocks barebones scrapers, so spoof a browser request as closely as possible.
        self.headers = {
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/131.0.0.0 Safari/537.36"
            ),
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
            "Accept-Language": "en-US,en;q=0.9",
            "Accept-Encoding": "gzip, deflate, br, zstd",
            "Cache-Control": "max-age=0",
            "Sec-Ch-Ua": '"Google Chrome";v="131", "Chromium";v="131", "Not_A Brand";v="24"',
            "Sec-Ch-Ua-Mobile": "?0",
            "Sec-Ch-Ua-Platform": '"Windows"',
            "Sec-Fetch-Dest": "document",
            "Sec-Fetch-Mode": "navigate",
            "Sec-Fetch-Site": "none",
            "Sec-Fetch-User": "?1",
            "Upgrade-Insecure-Requests": "1",
            "Connection": "keep-alive",
            "DNT": "1",
        }
        self.session = requests.Session()
        self.session.headers.update(self.headers)
        # Visit the main page first to get cookies
        try:
            self.session.get("https://www.usa.canon.com/", timeout=10)
            time.sleep(2)  # Wait a bit after initial visit
        except Exception as exc:
            logger.warning("Could not visit main Canon page: %s", exc)
        self.product_urls: Dict[str, str] = {
            "Canon RF100-400mm F5.6-8 IS USM (Refurbished)": "https://www.usa.canon.com/shop/p/refurbished-rf100-400mm-f5-6-8-is-usm",
            "Canon RF35mm F1.4 L VCM (Refurbished)": "https://www.usa.canon.com/shop/p/refurbished-rf35mm-f1-4-l-vcm",
            "Canon Test Dummy": "https://www.usa.canon.com/shop/p/refurbished-rf200-800mm-f6-3-9-is-usm"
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

    def check_stock_canon(self, url: str) -> bool:
        """Check Canon store availability by looking for an active Add to Cart button."""
        try:
            # Add a small delay to simulate human browsing
            time.sleep(2)
            
            response = self.session.get(
                url,
                headers={
                    "Referer": "https://www.usa.canon.com/shop/refurbished-products",
                    "Sec-Fetch-Site": "same-origin",
                },
                timeout=20,
            )
            response.raise_for_status()
            soup = BeautifulSoup(response.text, "html.parser")

            def has_add_to_cart(tag):
                if tag.name not in {"button", "a", "div", "span"}:
                    return False
                text = tag.get_text(strip=True).upper()
                return "ADD TO CART" in text and "OUT OF STOCK" not in text

            button = soup.find(has_add_to_cart)
            if button:
                return True

            page_text = soup.get_text(" ", strip=True).upper()
            return "ADD TO CART" in page_text and "OUT OF STOCK" not in page_text
        except Exception as exc:
            logger.error("Error checking Canon stock for %s: %s", url, exc)
            return False

    def monitor(self, test_mode: bool = False) -> None:
        """Continuously monitor Canon refurbished lens availability."""
        logger.info("Starting Canon refurbished lens inventory monitor...")

        while True:
            in_stock_items = []

            for product_name, url in self.product_urls.items():
                if self.check_stock_canon(url):
                    logger.info("%s is in stock!", product_name)
                    in_stock_items.append(f"{product_name} is in stock!\n{url}")
                else:
                    logger.info("%s still out of stock.", product_name)

            if in_stock_items:
                for item in in_stock_items:
                    self.send_telegram_message(item)
            else:
                logger.info("All tracked Canon products still out of stock.")

            if test_mode:
                logger.info("Test mode: Exiting after one check cycle.")
                break

            time.sleep(self.check_interval)


if __name__ == "__main__":
    CanonLensMonitor().monitor()
