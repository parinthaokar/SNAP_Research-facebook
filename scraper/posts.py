import re
import time
from playwright.sync_api import Page

def clean_text(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()

def find_keyword_matches(text: str, keywords: list) -> list:
    t = text.lower()
    found = []
    for kw in keywords:
        pattern = r"(?<!\w)" + re.escape(kw.strip().lower()) + r"(?!\w)"
        if re.search(pattern, t):
            found.append(kw)
    return found

def scrape_posts(page: Page, profile_url: str, keywords: list,
                 scroll_rounds: int = 10, scroll_delay: float = 2.5,
                 on_match=None) -> list:
    posts_url = profile_url.rstrip("/") + "/posts"
    print(f"\n[*] Navigating to: {posts_url}")
    page.goto(posts_url, wait_until="domcontentloaded")
    time.sleep(3)

    matched = []
    seen = set()

    def collect():
        elements = page.query_selector_all('[data-ad-comet-preview="message"]')
        if not elements:
            elements = page.query_selector_all('[dir="auto"]')

        for el in elements:
            try:
                text = clean_text(el.inner_text())
            except Exception:
                continue
            if not text or text in seen:
                continue
            seen.add(text)
            found = find_keyword_matches(text, keywords)
            if found:
                match = {
                    "profile_url": profile_url,
                    "matched_keywords": ", ".join(found),
                    "post_text": text,
                }
                matched.append(match)
                print(f"  [+] Match — keywords: {found}")
                if on_match:
                    on_match(match)

    collect()
    for i in range(scroll_rounds):
        page.keyboard.press("End")
        time.sleep(scroll_delay)
        collect()
        print(f"    Scroll {i + 1}/{scroll_rounds}", end="\r")
    print()

    print(f"  [=] {len(matched)} match(es) found on {profile_url}")
    return matched