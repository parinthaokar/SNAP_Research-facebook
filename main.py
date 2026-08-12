import os
import sys
from playwright.sync_api import sync_playwright
from config import (
    FB_EMAIL, FB_PASSWORD, KEYWORDS,
    TARGET_ACCOUNTS, SCROLL_ROUNDS, SCROLL_DELAY,
    OUTPUT_CSV, HEADLESS, CHROME_PROFILE_DIR
)
from scraper import login, scrape_posts, save_to_csv

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def run():
    os.makedirs(os.path.join(BASE_DIR, "logs"), exist_ok=True)
    os.makedirs(os.path.join(BASE_DIR, "data"), exist_ok=True)

    output_csv = os.path.join(BASE_DIR, OUTPUT_CSV)
    total_matches = 0

    with sync_playwright() as p:
        # A real, dedicated Chrome profile (not the bundled Chromium Playwright
        # normally uses) — separate from every personal Chrome profile on this
        # machine, and persists its own login cookies between runs.
        context = p.chromium.launch_persistent_context(
            user_data_dir=os.path.join(BASE_DIR, CHROME_PROFILE_DIR),
            channel="chrome",
            headless=HEADLESS,
            viewport={"width": 1280, "height": 900},
            locale="en-US",
            timezone_id="America/New_York",
            args=["--disable-blink-features=AutomationControlled"],
            ignore_default_args=["--enable-automation"],
        )
        context.add_init_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
        page = context.pages[0] if context.pages else context.new_page()

        if not login(page, FB_EMAIL, FB_PASSWORD):
            context.close()
            return

        for account_url in TARGET_ACCOUNTS:
            results = scrape_posts(
                page, account_url, KEYWORDS,
                scroll_rounds=SCROLL_ROUNDS,
                scroll_delay=SCROLL_DELAY,
                on_match=lambda m: save_to_csv([m], output_csv)
            )
            total_matches += len(results)

        context.close()

    if total_matches:
        print(f"[=] {total_matches} total match(es) saved to '{output_csv}'")
    else:
        print("No matching posts found.")

if __name__ == "__main__":
    run()