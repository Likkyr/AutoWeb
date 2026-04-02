"""
Daily scheduler for ENCAR scraper.
Run this process to keep data updated once per 24 h.

Usage:
    python scheduler.py              # runs forever
    python scheduler.py --once       # run once and exit

Alternatively, add to system cron:
    0 3 * * * /usr/bin/python3 /path/to/backend/scraper.py
"""

import time
import logging
import sys
from datetime import datetime

import scraper

log = logging.getLogger(__name__)


def run_forever(interval_seconds: int = 3600):
    """Check every hour; scraper itself decides if update is needed."""
    log.info("Scheduler started. Checking every %ds.", interval_seconds)
    while True:
        log.info("── Scheduler tick at %s ──", datetime.utcnow().isoformat())
        try:
            scraper.run()
        except Exception as exc:
            log.error("Scraper error: %s", exc)
        time.sleep(interval_seconds)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
    if "--once" in sys.argv:
        scraper.run()
    else:
        run_forever(interval_seconds=3600)   
