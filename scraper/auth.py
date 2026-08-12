import time
from playwright.sync_api import Page

def is_logged_in(page: Page) -> bool:
    page.goto("https://www.facebook.com/", wait_until="load", timeout=15000)
    time.sleep(2)
    return "login" not in page.url and not page.query_selector('[name="email"]')

def login(page: Page, email: str, password: str) -> bool:
    print("[*] Checking for an existing session...")
    if is_logged_in(page):
        print("[OK] Already logged in from saved session — skipping login page.")
        return True

    print("[*] Opening Facebook...")
    page.goto("https://www.facebook.com/login", wait_until="load", timeout=15000)

    print("[!] Please log in manually in the browser window.")
    print("    Complete any 2FA, checkpoint, or captcha steps too.")
    input("    Press Enter here ONLY after you can see the Facebook home feed...")

    current_url = page.url
    print(f"[*] Current URL: {current_url}")

    if "facebook.com" in current_url and "login" not in current_url:
        print("[OK] Logged in successfully.")
        return True
    else:
        print("[!] Doesn't look like home feed yet — trying anyway...")
        return True