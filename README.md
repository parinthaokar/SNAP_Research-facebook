# SNAP Research — Facebook Scraper

A Playwright-based scraper that monitors members of Congress's public Facebook pages for posts mentioning SNAP / food assistance related keywords, and logs matches to CSV for research purposes.

## What it does

1. Reads a list of Facebook profile URLs (`TARGET_ACCOUNTS` in `config.py`) and a list of keywords (`KEYWORDS`).
2. Logs into Facebook with a dedicated scraper account, using a persistent Chrome profile so you only have to log in / clear 2FA once.
3. Visits each target's `/posts` page, scrolls to load posts, and scans post text for keyword matches.
4. Appends every match to `data/matched_posts.csv` with a timestamp, the source profile, matched keyword(s), and the post text.

## Requirements

- Python 3.11+
- Google Chrome installed (the scraper drives your real Chrome via Playwright's `channel="chrome"`, not the bundled Chromium)
- A Facebook account to log the scraper in with — **use a dedicated/throwaway account, not your personal one**. Automated browsing can trigger checkpoints or bans.

## Setup

```bash
cd fb_scraper_project
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
playwright install chrome
```

Create your own `.env` file from the template and fill in your scraper account's credentials:

```bash
cp .env.example .env
# then edit .env with your own FB_EMAIL / FB_PASSWORD
```

`.env` is gitignored — your credentials never leave your machine.

## Running

```bash
python3 main.py
```

A real Chrome window will open. On the first run:
- If not already logged in, the script pauses and asks you to log in manually in that window (complete any 2FA/checkpoint prompts), then press Enter in the terminal to continue.
- On later runs, the saved session in `chrome_profile/` (gitignored, created locally) usually skips the login step entirely.

The scraper then visits every URL in `TARGET_ACCOUNTS`, scrolling `SCROLL_ROUNDS` times per profile, and appends any keyword matches to `data/matched_posts.csv` as it finds them.

## Configuration

All settings live in `config.py`:

| Setting | Purpose |
|---|---|
| `KEYWORDS` | Substrings to match against post text (case-insensitive, whole-word) |
| `TARGET_ACCOUNTS` | Facebook profile URLs to scrape |
| `SCROLL_ROUNDS` / `SCROLL_DELAY` | How many times to scroll each profile, and the delay between scrolls |
| `OUTPUT_CSV` | Where matches are written |
| `HEADLESS` | Whether Chrome runs visibly (recommended `False` — headless is more likely to get flagged by Facebook) |

### Regenerating the target account list

`TARGET_ACCOUNTS` was built from an official House member roster:

1. `House_Members-checkpoint.csv` — a roster export containing each member's name and Facebook handle.
2. `house_members_only.ipynb` — cleans that roster and writes the Facebook profile URLs to `output_members.csv`.
3. Those URLs were pasted into `config.py`'s `TARGET_ACCOUNTS` list.

To rebuild the list from an updated roster, drop a new CSV in as `House_Members-checkpoint.csv` and re-run the notebook.

## Sample data

`data/matched_posts.csv` in this repo is a real sample output from a prior run, included so you can see the expected format before running the scraper yourself. Running `main.py` again will append new rows to the same file.

## Known limitations

See [ERROR_ANALYSIS.md](ERROR_ANALYSIS.md) for a log of issues encountered during development (selector breakage, anti-bot detection, etc.) and how they were addressed. In short:

- Facebook's DOM and anti-bot measures change over time; selectors in `scraper/posts.py` and `scraper/auth.py` may need updating.
- Aggressive scraping can trigger Facebook checkpoints or temporary blocks — keep delays realistic and avoid running many accounts back-to-back too frequently.
- This tool is intended for academic research use. Automated scraping may be subject to Facebook's Terms of Service — review them before use.

## Project structure

```
fb_scraper_project/
├── main.py                    # entry point
├── config.py                  # keywords, targets, credentials (via .env)
├── scraper/
│   ├── auth.py                 # login flow
│   ├── posts.py                # scrolling + keyword matching
│   └── storage.py              # CSV output
├── house_members_only.ipynb   # builds TARGET_ACCOUNTS from a House roster
├── House_Members-checkpoint.csv
├── output_members.csv
├── data/matched_posts.csv     # scraper output (sample included)
└── ERROR_ANALYSIS.md          # development notes / troubleshooting log
```
