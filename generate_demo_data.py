"""Generate realistic demo data that mirrors real ENCAR API output."""
import json
import random
from datetime import datetime
from pathlib import Path

DATA_DIR = Path(__file__).parent.parent / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)

CARS_RAW = [
 
    ("Hyundai", "Tucson", "NX4", (2021, 2024), (2500, 3800), (5000, 85000)),
    ("Hyundai", "Palisade", "LX2", (2021, 2024), (3800, 5500), (8000, 70000)),
    ("Hyundai", "Sonata", "DN8", (2020, 2024), (2000, 3200), (10000, 90000)),
    ("Hyundai", "IONIQ 5", "NE", (2022, 2024), (4200, 5800), (3000, 50000)),
    ("Hyundai", "IONIQ 6", "CE", (2023, 2024), (4500, 5500), (2000, 30000)),
    ("Hyundai", "Grandeur", "GN7", (2022, 2024), (3800, 5500), (5000, 60000)),
    ("Kia", "Sportage", "NQ5", (2022, 2024), (2800, 4200), (4000, 75000)),
    ("Kia", "Sorento", "MQ4", (2021, 2024), (3200, 5200), (8000, 80000)),
    ("Kia", "K5", "DL3", (2020, 2024), (2200, 3500), (10000, 95000)),
    ("Kia", "EV6", "CV", (2022, 2024), (4500, 6200), (3000, 45000)),
    ("Kia", "Carnival", "KA4", (2021, 2024), (3500, 5500), (5000, 70000)),
    ("Kia", "Stinger", "CK", (2020, 2023), (2800, 4500), (15000, 80000)),
    ("Genesis", "G80", "RG3", (2021, 2024), (5500, 8500), (5000, 60000)),
    ("Genesis", "GV80", "JX1", (2021, 2024), (6500, 9500), (5000, 55000)),
    ("Genesis", "GV70", "JK1", (2022, 2024), (5200, 7500), (3000, 50000)),
    ("Genesis", "G70", "IK", (2020, 2023), (3500, 5500), (15000, 80000)),
    ("BMW", "5 Series", "G30", (2020, 2023), (4500, 7500), (15000, 90000)),
    ("BMW", "3 Series", "G20", (2020, 2024), (3800, 6500), (8000, 85000)),
    ("BMW", "X5", "G05", (2020, 2023), (6500, 10000), (15000, 90000)),
    ("Mercedes-Benz", "E-Class", "W213", (2020, 2023), (5000, 8500), (10000, 90000)),
    ("Mercedes-Benz", "C-Class", "W206", (2022, 2024), (5500, 8000), (5000, 50000)),
    ("Mercedes-Benz", "GLE", "V167", (2020, 2023), (7500, 11000), (10000, 85000)),
    ("Audi", "A6", "C8", (2020, 2023), (4500, 7500), (15000, 90000)),
    ("Audi", "Q5", "FY", (2021, 2023), (4800, 7200), (10000, 75000)),
    ("Volkswagen", "Tiguan", "AD1", (2020, 2023), (2800, 4500), (20000, 95000)),
    ("Tesla", "Model 3", "Highland", (2021, 2024), (4500, 6500), (8000, 60000)),
    ("Tesla", "Model Y", "MY", (2022, 2024), (5500, 7500), (5000, 45000)),
    ("Porsche", "Cayenne", "E3", (2020, 2023), (8000, 14000), (10000, 70000)),
    ("Lexus", "RX", "AL20", (2020, 2023), (4500, 7000), (15000, 85000)),
    ("Toyota", "RAV4", "XA50", (2020, 2023), (2800, 4200), (20000, 90000)),
]


PHOTO_SEEDS = {
    "Hyundai": [101, 102, 103, 104, 105],
    "Kia": [201, 202, 203, 204, 205],
    "Genesis": [301, 302, 303, 304],
    "BMW": [401, 402, 403, 404],
    "Mercedes-Benz": [501, 502, 503],
    "Audi": [601, 602, 603],
    "Volkswagen": [701, 702],
    "Tesla": [801, 802],
    "Porsche": [901, 902],
    "Lexus": [1001, 1002],
    "Toyota": [1101, 1102],
}


CAR_IMAGES = [
    "https://images.unsplash.com/photo-1609521263047-f8f205293f24?w=640&q=80",  
    "https://images.unsplash.com/photo-1610647752706-3bb12232b3ab?w=640&q=80",
    "https://images.unsplash.com/photo-1549317661-bd32c8ce0db2?w=640&q=80",
    "https://images.unsplash.com/photo-1553440569-bcc63803a83d?w=640&q=80",  
    "https://images.unsplash.com/photo-1544636331-e26879cd4d9b?w=640&q=80",  
    "https://images.unsplash.com/photo-1519641471654-76ce0107ad1b?w=640&q=80",
    "https://images.unsplash.com/photo-1503376780353-7e6692767b70?w=640&q=80",  
    "https://images.unsplash.com/photo-1555215695-3004980ad54e?w=640&q=80",
    "https://images.unsplash.com/photo-1494976388531-d1058494cdd8?w=640&q=80",
    "https://images.unsplash.com/photo-1502877338535-766e1452684a?w=640&q=80",
    "https://images.unsplash.com/photo-1580274455191-1c62238fa333?w=640&q=80",
    "https://images.unsplash.com/photo-1617788138017-80ad40651399?w=640&q=80",
    "https://images.unsplash.com/photo-1558618666-fcd25c85cd64?w=640&q=80",
    "https://images.unsplash.com/photo-1511919884226-fd3cad34687c?w=640&q=80",
    "https://images.unsplash.com/photo-1605559424843-9e4c228bf1c2?w=640&q=80",
    "https://images.unsplash.com/photo-1621007947382-bb3c3994e3fb?w=640&q=80",
    "https://images.unsplash.com/photo-1596128870561-c7e1eef8c3bc?w=640&q=80",
    "https://images.unsplash.com/photo-1522932467653-e48f79727abf?w=640&q=80",
    "https://images.unsplash.com/photo-1546614042-7df3c24c9e5d?w=640&q=80",
    "https://images.unsplash.com/photo-1563720223185-11003d516935?w=640&q=80",
]

random.seed(42)
cars = []
img_idx = 0

for i, (make, model, badge, (yr_min, yr_max), (pr_min, pr_max), (mi_min, mi_max)) in enumerate(CARS_RAW):
    count = random.randint(4, 8)
    for j in range(count):
        car_id = str(40000000 + i * 100 + j)
        year   = random.randint(yr_min, yr_max)
        price  = random.randint(pr_min, pr_max) * 10_000  # KRW
        mile   = random.randint(mi_min // 1000, mi_max // 1000) * 1000

        photo  = CAR_IMAGES[img_idx % len(CAR_IMAGES)]
        img_idx += 1

        cars.append({
            "id":        car_id,
            "make":      make,
            "model":     model,
            "badge":     badge,
            "grade":     "",
            "year":      year,
            "mileage":   mile,
            "price_krw": price,
            "price_man": price // 10_000,
            "photo":     photo,
            "url":       f"https://www.encar.com/dc/dc_cardetailview.do?carid={car_id}",
            "scraped_at": datetime.utcnow().isoformat(),
        })

random.shuffle(cars)

(DATA_DIR / "cars.json").write_text(
    json.dumps(cars, ensure_ascii=False, indent=2), encoding="utf-8"
)
(DATA_DIR / "meta.json").write_text(json.dumps({
    "last_update": datetime.utcnow().isoformat(),
    "total_cars": len(cars),
    "source": "encar.com (demo data)",
}, ensure_ascii=False, indent=2), encoding="utf-8")

print(f"Generated {len(cars)} demo cars → data/cars.json")
