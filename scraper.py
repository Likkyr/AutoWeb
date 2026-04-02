"""
ENCAR.com scraper
Collects: make, model, year, mileage, price, photo
Saves to JSON. Supports daily auto-update via cron or scheduler.
"""

import json
import time
import logging
import os
import re
from datetime import datetime, timedelta
from pathlib import Path

import requests


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler("encar_scraper.log"),
        logging.StreamHandler(),
    ],
)
log = logging.getLogger(__name__)


DATA_DIR = Path(__file__).parent.parent / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)

CARS_JSON     = DATA_DIR / "cars.json"
META_JSON     = DATA_DIR / "meta.json"
UPDATE_INTERVAL_HOURS = 24


ENCAR_API = "https://api.encar.com/search/car/list/general"
PHOTO_BASE = "https://ci.encar.com/carpicture"

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/124.0.0.0 Safari/537.36"
    ),
    "Referer": "https://www.encar.com/",
    "Accept": "application/json, text/plain, */*",
    "Accept-Language": "ko-KR,ko;q=0.9,en-US;q=0.8,en;q=0.7",
}



def load_meta() -> dict:
    if META_JSON.exists():
        try:
            return json.loads(META_JSON.read_text(encoding="utf-8"))
        except Exception:
            pass
    return {}


def save_meta(meta: dict):
    META_JSON.write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")


def needs_update() -> bool:
    meta = load_meta()
    last = meta.get("last_update")
    if not last:
        return True
    last_dt = datetime.fromisoformat(last)
    return datetime.utcnow() - last_dt > timedelta(hours=UPDATE_INTERVAL_HOURS)


def build_photo_url(car_id: str, photo_path: str | None) -> str | None:
    """Build full photo URL from encar photo path."""
    if not photo_path:
        return None
   
    return f"{PHOTO_BASE}/{photo_path}"


def parse_listing(item: dict) -> dict | None:
    """Extract fields from a single search-result item."""
    try:
        car_id   = str(item.get("Id", ""))
        year     = item.get("Year", "")
        mileage  = item.get("Mileage", 0)
        price    = item.get("Price", 0)         

       
        category = item.get("Category", {})
        make     = category.get("Manufacturer", "")
        model    = category.get("ModelGroup", "") or category.get("Model", "")
        badge    = category.get("Badge", "")
        grade    = category.get("BadgeDetail", "")

       
        photos   = item.get("Photos", [])
        photo_url = None
        if photos:
            first = photos[0]
            photo_url = build_photo_url(car_id, first.get("RealSizeUrl") or first.get("OriginalUrl"))

        if not car_id or not make:
            return None

        return {
            "id":        car_id,
            "make":      make,
            "model":     model,
            "badge":     badge,
            "grade":     grade,
            "year":      year,
            "mileage":   mileage,           
            "price_krw": price * 10_000,    
            "price_man": price,             
            "photo":     photo_url,
            "url":       f"https://www.encar.com/dc/dc_cardetailview.do?carid={car_id}",
            "scraped_at": datetime.utcnow().isoformat(),
        }
    except Exception as exc:
        log.warning("Failed to parse listing %s: %s", item.get("Id"), exc)
        return None




def fetch_page(offset: int = 0, count: int = 20) -> dict:
    """Fetch one page from ENCAR search API."""
    params = {
        "count": "true",
        "q":     "(And.Hidden.N._.SellType.일반.)",
        "sr":    f"|ModifiedDate|{offset}|{count}",
    }
    resp = requests.get(ENCAR_API, params=params, headers=HEADERS, timeout=30)
    resp.raise_for_status()
    return resp.json()


def scrape(max_items: int = 200) -> list[dict]:
    """
    Scrape up to max_items listings from ENCAR.
    ENCAR free API returns ~5000 items max; we default to 200 to stay polite.
    """
    cars   = []
    offset = 0
    batch  = 20

    log.info("Starting ENCAR scrape (max %d items)…", max_items)

    while len(cars) < max_items:
        try:
            data  = fetch_page(offset=offset, count=batch)
            items = data.get("SearchResults", [])
            if not items:
                log.info("No more results at offset %d.", offset)
                break

            for item in items:
                parsed = parse_listing(item)
                if parsed:
                    cars.append(parsed)
                if len(cars) >= max_items:
                    break

            total = data.get("Count", {}).get("Total", "?")
            log.info("Fetched %d/%s cars (offset=%d)", len(cars), total, offset)

            offset += batch
            time.sleep(1.0)   

        except requests.HTTPError as exc:
            log.error("HTTP error: %s – stopping.", exc)
            break
        except Exception as exc:
            log.error("Unexpected error: %s – stopping.", exc)
            break

    log.info("Scrape complete. Collected %d cars.", len(cars))
    return cars


def run():
    if not needs_update():
        meta = load_meta()
        log.info("Data is fresh (last update: %s). Skipping.", meta.get("last_update"))
        return

    cars = scrape(max_items=200)

    if cars:
        CARS_JSON.write_text(
            json.dumps(cars, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )
        save_meta({
            "last_update":  datetime.utcnow().isoformat(),
            "total_cars":   len(cars),
            "source":       "encar.com",
        })
        log.info("Saved %d cars → %s", len(cars), CARS_JSON)
    else:
        log.warning("No cars scraped — keeping existing data.")




if __name__ == "__main__":
    import sys
    force = "--force" in sys.argv
    if force:
      
        if META_JSON.exists():
            META_JSON.unlink()
    run()
